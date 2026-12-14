import os

# The honest excuse: meetings about the deadline ate the deadline.
ENTRY = (
    "I missed it because my calendar had six hours of meetings about "
    "this deadline and zero hours to do it, and I was too embarrassed "
    "to say that on Monday when it was still fixable."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
