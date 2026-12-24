"""Check one XJTU-SY vibration recording before feature extraction."""

import argparse
import csv
import math
from pathlib import Path

SAMPLES = 32768


def validate(path: Path) -> int:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        header = next(rows, [])
        if len(header) != 2 or not all(
            axis in name.lower()
            for axis, name in zip(("horizontal", "vertical"), header)
        ):
            raise ValueError("Expected horizontal and vertical headers in that order")
        count = 0
        for count, row in enumerate(rows, start=1):
            try:
                valid = len(row) == 2 and all(math.isfinite(float(x)) for x in row)
            except ValueError:
                valid = False
            if not valid:
                raise ValueError(f"Invalid vibration pair at line {rows.line_num}")
        if count != SAMPLES:
            raise ValueError(f"Expected {SAMPLES} samples, found {count}")
        return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording", type=Path)
    args = parser.parse_args()
    try:
        print(f"Validated {validate(args.recording)} samples per channel")
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
