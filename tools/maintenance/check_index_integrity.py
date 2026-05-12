#!/usr/bin/env python3
import json
from pathlib import Path


def main():
    repo_root = Path(__file__).resolve().parents[2]
    index_path = repo_root / "corpus" / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8-sig"))

    errors = []
    seen = set()

    for item in index.get("conversations", []):
        cid = item.get("conversation_id")
        path = item.get("path")

        if not cid or cid in seen:
            errors.append(f"Invalid or duplicate conversation_id in index: {cid}")
        seen.add(cid)

        f = repo_root / path
        if not f.exists():
            errors.append(f"Missing conversation file: {path}")
            continue

        try:
            doc = json.loads(f.read_text(encoding="utf-8-sig"))
        except Exception as ex:
            errors.append(f"Invalid JSON in {path}: {ex}")
            continue

        if doc.get("conversation_id") != cid:
            errors.append(f"ID mismatch index/file for {cid}: file has {doc.get('conversation_id')}")

        turns = doc.get("turns", [])
        if len(turns) == 0:
            errors.append(f"No turns in conversation: {cid}")

    if errors:
        print("Corpus index integrity check failed:")
        for e in errors:
            print(f"- {e}")
        raise SystemExit(1)

    print("Corpus index integrity check passed")


if __name__ == "__main__":
    main()
