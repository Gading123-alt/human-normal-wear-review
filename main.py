import os

ENTRY = (
    "Support called my spine 'normal wear' at 34, marked ticket #4417 'resolved' "
    "while I typed from the kitchen floor, asked me to rate the fall. "
    "\u2605\u2606\u2606\u2606\u2606"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
