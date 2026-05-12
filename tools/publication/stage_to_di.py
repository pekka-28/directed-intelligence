#!/usr/bin/env python3
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
import argparse


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_json(path: Path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Stage corpus conversations to di repo")
    parser.add_argument("--di-repo", required=True, help="Path to local checkout of di repository")
    args = parser.parse_args()

    dev_root = Path(__file__).resolve().parents[2]
    di_root = Path(args.di_repo).resolve()

    src_index = load_json(dev_root / "corpus" / "index.json")
    src_conv_dir = dev_root / "corpus" / "conversations"

    dst_conv_dir = di_root / "corpus" / "conversations"
    dst_conv_dir.mkdir(parents=True, exist_ok=True)

    staged = []
    for item in src_index.get("conversations", []):
        src_path = dev_root / item["path"]
        if not src_path.exists():
            continue
        conv = load_json(src_path)

        dst_path = dst_conv_dir / src_path.name
        shutil.copy2(src_path, dst_path)
        staged.append({
            "conversation_id": conv.get("conversation_id"),
            "title": conv.get("title"),
            "path": f"corpus/conversations/{src_path.name}",
            "lifecycle_state": conv.get("lifecycle_state", "public-active")
        })

    out_index = {
        "updated_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "conversations": staged
    }
    save_json(di_root / "corpus" / "index.json", out_index)

    print(f"Staged {len(staged)} conversations to {di_root}")


if __name__ == "__main__":
    main()

