import os

TEXT = (
    "I survived your glitter-paper era; one crooked sheet from the "
    "floor pile and I'm the problem? This jam is self-defense."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 160, len(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
