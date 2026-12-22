"""One-line printer excuse for make.fun: writes the entry to /output/entry.txt."""

import os

# Printer, first person, worst moment: page 47 accordion-folded nine minutes
# before a thesis defense; punchline lands on the rear access door.
LINE = (
    "I jammed page 47 into an accordion nine minutes before your thesis "
    "defense, just to see if you'd cry or finally learn where my rear door is."
)
assert len(LINE) <= 160 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
