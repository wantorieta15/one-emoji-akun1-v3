import os
import sys


EMOJI = "\U0001FAAB"
EXPECTED_BYTES = b"\xf0\x9f\xaa\xab"


def encode_entry():
    encoded = EMOJI.encode("utf-8")
    if encoded != EXPECTED_BYTES:
        raise ValueError("entry is not the expected single emoji")
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one character")
    return encoded


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    try:
        encoded = encode_entry()
    except ValueError as exc:
        sys.stderr.write(str(exc) + "\n")
        return 1
    path = output_path()
    with open(path, "wb") as handle:
        handle.write(encoded)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
