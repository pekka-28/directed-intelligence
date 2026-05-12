#!/usr/bin/env python3
import base64
import json
import os
import re
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib import error, request

HOST = os.getenv("SUBMISSION_API_HOST", "127.0.0.1")
PORT = int(os.getenv("SUBMISSION_API_PORT", "8787"))
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_OWNER = os.getenv("GITHUB_OWNER", "pekka-28")
GITHUB_REPO = os.getenv("GITHUB_REPO", "di")
GITHUB_BRANCH = os.getenv("GITHUB_BRANCH", "main")
DRY_RUN = os.getenv("SUBMISSION_API_DRY_RUN", "").strip().lower() in {"1", "true", "yes", "on"}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def json_response(handler: BaseHTTPRequestHandler, code: int, body: dict):
    raw = (json.dumps(body, ensure_ascii=False) + "\n").encode("utf-8")
    handler.send_response(code)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(raw)))
    handler.send_header("Access-Control-Allow-Origin", "*")
    handler.send_header("Access-Control-Allow-Headers", "Content-Type")
    handler.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
    handler.end_headers()
    handler.wfile.write(raw)


def sanitize_slug(text: str) -> str:
    text = (text or "").strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text[:50] or "submission"


def build_submission_payload(payload: dict) -> tuple[str, dict]:
    submission_id = f"sub-{datetime.now(timezone.utc).strftime('%Y%m%d')}-{uuid.uuid4().hex[:8]}"
    title = (payload.get("title") or "").strip()
    submission = {
        "submission_id": submission_id,
        "share_url": (payload.get("share_url") or "").strip(),
        "title": title,
        "tags": payload.get("tags") if isinstance(payload.get("tags"), list) else [],
        "preservation_intent": (payload.get("preservation_intent") or "").strip(),
        "submitted_at_utc": payload.get("submitted_at_utc") or utc_now_iso(),
        "received_at_utc": utc_now_iso(),
        "status": "queued",
    }
    slug = sanitize_slug(title or submission["share_url"])
    path = f"submissions/{datetime.now(timezone.utc).strftime('%Y/%m/%d')}/{submission_id}-{slug}.json"
    return path, submission


def github_put_file(path: str, content_obj: dict):
    if DRY_RUN:
        return {"content": {"html_url": "dry-run://submission"}}

    if not GITHUB_TOKEN:
        raise RuntimeError("GITHUB_TOKEN is not configured on backend")

    content = json.dumps(content_obj, ensure_ascii=False, indent=2) + "\n"
    b64 = base64.b64encode(content.encode("utf-8")).decode("ascii")

    api_url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/contents/{path}"
    body = {
        "message": f"submission: {content_obj.get('submission_id')}",
        "content": b64,
        "branch": GITHUB_BRANCH,
    }

    req = request.Request(
        api_url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "directed-intelligence-submission-api/0.1",
        },
        method="PUT",
    )

    try:
        with request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except error.HTTPError as ex:
        detail = ex.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API error {ex.code}: {detail}")


class Handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()

    def do_POST(self):
        if self.path != "/api/submissions":
            json_response(self, 404, {"error": "not_found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length)
            payload = json.loads(raw.decode("utf-8"))
        except Exception:
            json_response(self, 400, {"error": "invalid_json"})
            return

        share_url = (payload.get("share_url") or "").strip()
        if not share_url:
            json_response(self, 400, {"error": "share_url_required"})
            return

        path, submission = build_submission_payload(payload)

        try:
            gh = github_put_file(path, submission)
        except Exception as ex:
            json_response(self, 502, {"error": str(ex)})
            return

        json_response(
            self,
            200,
            {
                "submission_id": submission["submission_id"],
                "status": "queued",
                "path": path,
                "content_url": gh.get("content", {}).get("html_url", ""),
            },
        )

    def log_message(self, format, *args):
        return


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"submission api listening on http://{HOST}:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
