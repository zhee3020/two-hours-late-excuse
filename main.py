import os

ENTRY = "Boss, so sorry — I woke two hours late; my phone updated overnight and moved my alarm to a timezone I don't live in."


def validate(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert len(text.split()) < 25, "entry must be under 25 words"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
