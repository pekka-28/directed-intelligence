#!/usr/bin/env python3
import argparse
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def fetch_html(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "directed-intelligence-ingestor/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def extract_next_data(html: str):
    m = re.search(r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, flags=re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except Exception:
        return None


def walk(obj):
    if isinstance(obj, dict):
        yield obj
        for v in obj.values():
            yield from walk(v)
    elif isinstance(obj, list):
        for i in obj:
            yield from walk(i)


def extract_messages(next_data):
    candidates = []
    for node in walk(next_data):
        if isinstance(node, dict) and "author" in node and ("content" in node or "message" in node):
            candidates.append(node)

    turns = []
    turn_id = 1
    for c in candidates:
        author = c.get("author")
        role = author.get("role", "model") if isinstance(author, dict) else str(author or "model")

        text = None
        content = c.get("content")
        if isinstance(content, str):
            text = content
        elif isinstance(content, dict):
            parts = content.get("parts")
            if isinstance(parts, list):
                text = "\n".join([str(x) for x in parts if isinstance(x, (str, int, float))]).strip()
        if not text and isinstance(c.get("message"), str):
            text = c.get("message")

        if text:
            speaker = "model-a" if role in {"user", "human"} else "model-b"
            turns.append({"turn_id": turn_id, "speaker": speaker, "content": text})
            turn_id += 1

    return turns


def propose_title(turns):
    if not turns:
        return "Imported conversation"
    first = turns[0].get("content", "Imported conversation").strip().splitlines()[0]
    return first[:80] + ("…" if len(first) > 80 else "")


def propose_tags(turns):
    text = "\n".join([t.get("content", "") for t in turns]).lower()
    tags = []
    for k, t in [("persist", "persistence"), ("corpus", "corpus"), ("provenance", "provenance"), ("rank", "ranking"), ("conversation", "conversations")]:
        if k in text:
            tags.append(t)
    return tags[:5]


def next_conversation_id(corpus_dir: Path) -> str:
    nums = []
    for p in (corpus_dir / "conversations").glob("conv-*.json"):
        m = re.match(r"conv-(\d+)\.json", p.name)
        if m:
            nums.append(int(m.group(1)))
    n = max(nums) + 1 if nums else 1
    return f"conv-{n:04d}"


def write_conversation(repo_root: Path, title: str, tags, source_url: str, turns):
    corpus = repo_root / "corpus"
    conv_id = next_conversation_id(corpus)
    conv_path = corpus / "conversations" / f"{conv_id}.json"

    doc = {
        "conversation_id": conv_id,
        "title": title,
        "tags": tags,
        "created_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "participants": [
            {"id": "model-a", "type": "model", "label": "Model A"},
            {"id": "model-b", "type": "model", "label": "Model B"}
        ],
        "turns": turns,
        "provenance": {
            "provider": "chatgpt-shared-link" if source_url else "manual-submission",
            "model_name": "unknown-from-share" if source_url else "unknown-manual",
            "model_version": "unknown",
            "source_style_policy": "source-preserved",
            "source_url": source_url or ""
        },
        "lifecycle_state": "public-active"
    }

    conv_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    index_path = corpus / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8-sig"))
    index.setdefault("conversations", []).append({
        "conversation_id": conv_id,
        "title": title,
        "path": f"corpus/conversations/{conv_id}.json",
        "lifecycle_state": "public-active"
    })
    index["updated_at_utc"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return conv_id, conv_path


def parse_manual_text(text: str):
    turns = []
    turn_id = 1
    for line in [x.strip() for x in (text or "").splitlines() if x.strip()]:
        speaker = "model-a" if (turn_id % 2 == 1) else "model-b"
        turns.append({"turn_id": turn_id, "speaker": speaker, "content": line})
        turn_id += 1
    return turns


def main():
    parser = argparse.ArgumentParser(description="Import a shared conversation into corpus")
    parser.add_argument("--share-url", default="", help="ChatGPT shared conversation URL")
    parser.add_argument("--title", default="", help="Optional conversation title")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    parser.add_argument("--manual-text", default="", help="Manual fallback content, one turn per line")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[2]

    turns = []
    if args.share_url:
        html = fetch_html(args.share_url)
        next_data = extract_next_data(html)
        if not next_data:
            raise SystemExit("Unable to parse shared page payload (__NEXT_DATA__).")
        turns = extract_messages(next_data)

    if not turns and args.manual_text:
        turns = parse_manual_text(args.manual_text)

    if not turns:
        raise SystemExit("No turns available. Provide --share-url or --manual-text.")

    title = args.title.strip() if args.title.strip() else propose_title(turns)
    tags = [x.strip() for x in args.tags.split(",") if x.strip()] if args.tags else propose_tags(turns)

    conv_id, path = write_conversation(repo_root, title, tags, args.share_url, turns)
    print(f"Imported {conv_id} -> {path}")


if __name__ == "__main__":
    main()
