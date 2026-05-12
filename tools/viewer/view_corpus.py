#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def list_conversations(repo_root: Path):
    index = load_json(repo_root / "corpus" / "index.json")
    for item in index.get("conversations", []):
        print(f"{item['conversation_id']} | {item['lifecycle_state']} | {item['title']}")


def show_conversation(repo_root: Path, conversation_id: str):
    index = load_json(repo_root / "corpus" / "index.json")
    hit = None
    for item in index.get("conversations", []):
        if item["conversation_id"] == conversation_id:
            hit = item
            break
    if hit is None:
        raise SystemExit(f"Conversation not found: {conversation_id}")

    conv = load_json(repo_root / hit["path"])
    print(f"# {conv['title']}")
    print(f"conversation_id: {conv['conversation_id']}")
    print(f"state: {conv['lifecycle_state']}")
    p = conv.get("provenance", {})
    print(f"model: {p.get('provider', 'unknown')}/{p.get('model_name', 'unknown')} ({p.get('model_version', 'unknown')})")
    print("\n---\n")

    participants = {x.get("id"): x.get("label", x.get("id", "unknown")) for x in conv.get("participants", [])}
    for t in conv.get("turns", []):
        speaker_id = t.get("speaker", "unknown")
        speaker_label = participants.get(speaker_id, speaker_id)
        print(f"{t['turn_id']}. {speaker_label} ({speaker_id}): {t['content']}")


def main():
    parser = argparse.ArgumentParser(description="View directed-intelligence corpus artifacts")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List conversations in corpus index")

    show = sub.add_parser("show", help="Show a conversation")
    show.add_argument("conversation_id", help="Conversation identifier, e.g. conv-0001")

    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parents[2]

    if args.command == "list":
        list_conversations(repo_root)
    elif args.command == "show":
        show_conversation(repo_root, args.conversation_id)


if __name__ == "__main__":
    main()
