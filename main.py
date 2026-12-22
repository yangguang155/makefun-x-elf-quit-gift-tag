"""Write the one-line entry to /output/entry.txt (offline)."""
import os

ENTRY = 'To: Santa. From: Your shelf elf. "I quit. The kid interrogated the reindeer first. I\'m next."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


# Editor note: the joke is carried by a workplace-resignation frame
# squeezed onto a gift tag, so every clause has to do double duty.
# The elf is not explaining a lore backstory; the tag format itself
# is the constraint that makes the quit notice feel abrupt and funny.
# Keeping the output to one short block preserves that tag-like snap.
# Verification: run the script and check the written entry length
# stays at the approved size before committing any revision.
if __name__ == "__main__":
    main()
