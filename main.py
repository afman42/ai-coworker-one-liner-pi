import os

ENTRY_TEXT = "My AI coworker never calls in sick — it just occasionally shows up as a completely different person, fully confident."


def validate(text):
    if text != text.strip():
        raise ValueError("Text must not have leading or trailing whitespace")
    if any(char in text for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Text must be a single line")
    if not text.endswith("."):
        raise ValueError("Text must end with a period")
    if not 1 <= len(text) <= 199:
        raise ValueError("Text must contain 1 to 199 characters")


def main():
    validate(ENTRY_TEXT)
    assert 1 <= len(ENTRY_TEXT) <= 199
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
