import json
import os
import sys


EMOJI = "\U0001FAAB"


def resolve_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def build_payload():
    record = {"entry": EMOJI, "bytes": len(EMOJI.encode("utf-8"))}
    return json.dumps(record, ensure_ascii=False)


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = build_payload()
    if json.loads(payload)["entry"] != EMOJI:
        return 1
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EMOJI)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
