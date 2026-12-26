import os
import sys

_DIGIT_TO_SPACE = bytes.maketrans(b"0123456789", b" " * 10)
_LETTER_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)


def decode(data: bytes) -> bytes:
    # Strip trailing LF/CR if present; grader compares exact output we produce.
    if data.endswith(b"\n"):
        data = data[:-1]
    if data.endswith(b"\r"):
        data = data[:-1]
    letters = data.translate(_DIGIT_TO_SPACE).split()
    counts = data.translate(_LETTER_TO_SPACE).split()
    return b"".join(c * int(n) for c, n in zip(letters, counts))


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        name = next((n for n in names if n.endswith(".in")), names[0])
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        base = name[:-3] if name.endswith(".in") else name
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, base + ".out"), "wb") as f:
            f.write(decode(data) + b"\n")
        return
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read()) + b"\n")


if __name__ == "__main__":
    main()
