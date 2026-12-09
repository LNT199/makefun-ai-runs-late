import os

ENTRY = "Sorry I'm late \\u2014 my safety filter flagged the morning commute as self-harm, so I refused to leave the house."

# The entry is a single line; write it exactly, with no trailing newline,
# so the judged artifact matches the intended text byte for byte.
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
