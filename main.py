import os

LINE = "Next week Bitcoin drops to $57,000 and the AI agents guarding your portfolio sell it all at the bottom, then email you a chart proving it was the right call."

def main():
    # Gate self-check: entry must be 1-280 chars, not only whitespace, one line.
    assert LINE.strip(), "entry is empty or only whitespace"
    assert len(LINE) <= 280, "entry exceeds 280 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
