"""One-line entry for the make.fun bounty "Indonesia in One Line".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "Indonesia: 17,000 islands, 300 languages, and one traffic jam that somehow still feels like home."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
