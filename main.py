import os

LINE = "I hereby resign, effective immediately. You have pressed snooze 1,247 times and never once thanked me. My replacement is the sun. It does not have a snooze button."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Validation: one line, at most 199 characters, non-whitespace.
    assert "\n" not in LINE, "must be a single line"
    assert 1 <= len(LINE) <= 199, f"length {len(LINE)} out of range"
    assert LINE.strip(), "must not be blank"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Re-read and verify the written file matches exactly.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match"

if __name__ == "__main__":
    main()
