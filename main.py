"""Write a one-line excuse for sleeping through an alarm to /output/entry.txt."""

import os

ENTRY = (
    "My half-asleep brain filed that alarm under 'someone else's phone' "
    "and went back to sleep out of respect for their privacy."
)

assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Local test fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
