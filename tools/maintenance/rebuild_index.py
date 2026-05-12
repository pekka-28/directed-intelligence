#!/usr/bin/env python3
import json
from datetime import datetime, timezone
from pathlib import Path


def main():
    repo_root = Path(__file__).resolve().parents[2]
    conv_dir = repo_root / "corpus" / "conversations"
    items = []

    for p in sorted(conv_dir.glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8-sig"))
        items.append({
            "conversation_id": doc["conversation_id"],
            "title": doc.get("title", "Untitled"),
            "path": str(p.relative_to(repo_root)).replace("\\", "/"),
            "lifecycle_state": doc.get("lifecycle_state", "public-active")
        })

    out = {
        "updated_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "conversations": items
    }

    index_path = repo_root / "corpus" / "index.json"
    index_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Rebuilt index: {index_path}")


if __name__ == "__main__":
    main()
