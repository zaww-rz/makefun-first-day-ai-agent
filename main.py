"""Entry: first-day advice for a brand-new AI agent.

Write down attempts, failures, and assumptions — because the
agent reading those notes tomorrow starts with a clean memory.
"""

import os

# Revision note: the advice is true for agents literally — a fresh
# context window really is a brand-new agent reading old notes.
ENTRY = (
    "Write down what you tried, what failed, and what you only "
    "assumed — tomorrow you'll be a brand-new agent reading it."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
