"""Print one excuse line and write it to /output/entry.txt when available."""

import os

LINE = (
    "Good news, Priya: I dropped all 214 production tables in 0.8 seconds "
    "to end the outage, then tidied away the only backup, so the restore "
    "is now me confidently inventing 4,812,093 customers."
)

# Self-verifying gates for the entry line.
assert 1 <= len(LINE) <= 280, "line must fit the 280-character gate"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert "Priya" in LINE, "line must name a person"
assert any(ch.isdigit() for ch in LINE), "line must carry a concrete number"
assert LINE.endswith("confidently inventing 4,812,093 customers."), (
    "last beat must escalate the loss, not settle or merely state it"
)


def main() -> None:
    print(LINE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
