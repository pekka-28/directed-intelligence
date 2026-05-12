#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Prepare minimal submission request payload")
    parser.add_argument("share_url", help="Conversation location URL")
    parser.add_argument("--title", default="")
    parser.add_argument("--tags", default="")
    parser.add_argument("--preservation-intent", default="")
    args = parser.parse_args()

    payload = {
        "share_url": args.share_url,
        "title": args.title,
        "tags": [x.strip() for x in args.tags.split(",") if x.strip()],
        "preservation_intent": args.preservation_intent,
    }

    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
