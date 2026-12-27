"""Future Me Has Resigned: one excuse, written to /output/entry.txt."""

from os import makedirs

PARTS = [
    "Sorry, I read it at 2 a.m. and trusted future me",
    "to reply brilliantly;",
    "future me has since resigned",
    "and left no forwarding address.",
]


def main() -> None:
    excuse = " ".join(PARTS)
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(excuse)


if __name__ == "__main__":
    main()
