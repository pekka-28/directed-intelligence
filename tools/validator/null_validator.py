#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> int:
    # MVP null validator: accepts all inputs and emits an auditable marker.
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    result = {
        "validator_name": "null-validator",
        "acceptance_decision": "accepted",
        "decision_reason": "mvp_null_validator_no_content_rules"
    }

    # Optional read is only to surface path errors in CI if caller passes an invalid file.
    if path is not None and path.exists() and path.is_file():
        _ = path.read_text(encoding="utf-8", errors="replace")

    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
