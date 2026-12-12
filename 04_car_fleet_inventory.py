"""Exercise 4: read a car fleet CSV file into a list of dictionaries.

Each row of car_fleet.csv becomes one dictionary, so a vehicle's fields can be
read by name (vehicle["make"]) instead of by column position.
"""

import csv
from pathlib import Path

# Resolve the CSV relative to this script, so it runs from any directory.
CSV_PATH = Path(__file__).with_name("car_fleet.csv")


def load_inventory(path: Path = CSV_PATH) -> list[dict[str, str]]:
    """Return one dictionary per vehicle, keyed by the CSV header row.

    csv.DictReader uses the header automatically. skipinitialspace drops the
    space that follows each comma in the file.
    """
    with path.open(newline="") as csv_file:
        return list(csv.DictReader(csv_file, skipinitialspace=True))


def main() -> None:
    inventory = load_inventory()
    print(f"Column names are: {', '.join(inventory[0].keys())}")
    print(f"Processed {len(inventory)} vehicles.\n")

    for vehicle in inventory:
        for key, value in vehicle.items():
            print(f"{key} : {value}")
        print("-----")


if __name__ == "__main__":
    main()
