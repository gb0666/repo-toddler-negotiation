import os

# Toddler one-line negotiation, within 120 chars.
ENTRY = "One more cookie and I go to bed like a tiny, reasonable businessman."

def main():
    assert "\n" not in ENTRY and 0 < len(ENTRY) <= 120
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
