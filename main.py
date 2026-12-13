"""Write the one-line excuse for this entry.

The gag treats a greeting like a product launch: instead of simply
printing hello world, the agent supposedly built a huge configuration
layer so the greeting could be measured against saying nothing at all.
That contrast between a two-word greeting and an elaborate setup is the joke.
"""

from pathlib import Path

ENTRY = (
    "I wrote 400 lines of config so hello world could be "
    "A/B tested against silence."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
