"""Rebuild Luke Sonnet's historical Swedish CSV from the three list files."""

import csv
from collections import Counter
from pathlib import Path


def main():
    directory = Path(__file__).resolve().parent
    counts = Counter()
    for path in sorted((directory / "data-raw").glob("*.skv")):
        with path.open(encoding="latin-1", newline="") as handle:
            for row in csv.reader(handle, delimiter=";"):
                name = (
                    row[-4]
                    .partition(" ")[0]
                    .translate(str.maketrans("", "", "`,]"))
                )
                if row[-2] not in ("K", "M"):
                    raise ValueError(f"Unexpected sex label in {path.name}")
                counts[name, row[-2]] += 1
    with (directory / "swedenNamesSex.csv").open(
        "w", encoding="latin-1", newline=""
    ) as handle:
        writer = csv.writer(handle)
        writer.writerow(["firstName", "total", "female", "male", "prFemale"])
        for name in sorted({name for name, _ in counts}):
            female, male = counts[name, "K"], counts[name, "M"]
            total = female + male
            writer.writerow([name, total, female, male, female / total])


if __name__ == "__main__":
    main()
