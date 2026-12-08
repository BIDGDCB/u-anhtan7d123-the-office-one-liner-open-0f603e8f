"""Entry for u-anhtan7d123-the-office-one-liner-open-0f603e8f: writes the judged text to /output/entry.txt."""
import os

ENTRY = "My boss said we're a family, which explains why every decision is made by two people in another room and announced at dinner—sorry, the all-hands."
LIMIT = 280

def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
