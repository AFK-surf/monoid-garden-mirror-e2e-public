"""Print the sample line's stops, in travel order."""
import csv
from pathlib import Path


def timetable():
    with Path(__file__).with_name("stops.csv").open(encoding="utf-8", newline="") as f:
        for stop in csv.DictReader(f):
            yield f"{stop['time']}  {stop['station']}"


if __name__ == "__main__":
    print("\n".join(timetable()))
