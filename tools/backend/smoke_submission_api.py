#!/usr/bin/env python3
import json
import os
import subprocess
import time
from urllib import request

ROOT = r"c:\Users\Pekka\Source\repos\Directed intelligence\directed-intelligence"


def post_submission():
    payload = {
        "share_url": "https://chatgpt.com/share/6a01c7c2-ac6c-8326-b441-53349941e52f",
        "title": "Smoke submission",
        "tags": ["smoke", "test"],
        "preservation_intent": "Smoke-test payload"
    }
    req = request.Request(
        "http://127.0.0.1:8787/api/submissions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    with request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode("utf-8", errors="replace"))
        return resp.status, body


def main():
    env = os.environ.copy()
    env["SUBMISSION_API_DRY_RUN"] = "true"

    proc = subprocess.Popen(
        ["python", "tools/backend/submission_api.py"],
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    try:
        time.sleep(1.5)
        status, body = post_submission()
        ok = status == 200 and body.get("status") == "queued" and bool(body.get("submission_id"))
        if not ok:
            raise SystemExit(f"Smoke test failed: status={status}, body={body}")
        print(json.dumps({"status": status, "body": body}, ensure_ascii=False))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()


if __name__ == "__main__":
    main()
