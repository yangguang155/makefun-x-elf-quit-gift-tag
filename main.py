"""Write the one-line entry to /output/entry.txt (offline)."""
import os

ENTRY = 'To: Santa. From: Your shelf elf. "I quit. The kid interrogated the reindeer first. I\'m next."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
