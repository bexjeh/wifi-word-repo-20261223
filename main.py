import os

WORD = "Catfished"
NOTE = "Five bars in photos, buffering in person."
SEPARATOR = " — "


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "."


def main():
    text = WORD + SEPARATOR + NOTE
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
