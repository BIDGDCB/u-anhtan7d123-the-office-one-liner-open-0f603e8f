"""Entry for u-anhtan7d123-the-office-one-liner-open-0f603e8f.

An office one-liner written to /output/entry.txt. It takes the boss's
"we're a family" literally — decisions by two people in another room,
announced at dinner — then corrects itself with "sorry, the all-hands",
so the punchline is the narrator slipping between home and office.
The assert enforces the 280-character limit before writing.

Design note (revision): "two people" stays deliberately unnamed — every
reader fills in their own leadership pair — and the em-dash before "sorry"
marks the exact beat where the metaphor breaks, so no extra setup words
are needed for the correction to read as spoken, not written.
"""
import os

ENTRY = "My boss said we're a family, which explains why every decision is made by two people in another room and announced at dinner—sorry, the all-hands."
LIMIT = 280

def main() -> None:
    # Output is ENTRY exactly as written (UTF-8, no trailing newline) so the
    # em-dash and apostrophe survive into the judged file unchanged.
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
