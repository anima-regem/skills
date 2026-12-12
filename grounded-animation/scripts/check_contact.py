"""Check one expected contact interval in a frame,error_cm CSV trace."""

import argparse
import csv
import math
from pathlib import Path


def check(trace, start, end, limit):
    if end < start or not math.isfinite(limit) or limit < 0:
        raise ValueError("Expected an ordered interval and a finite nonnegative tolerance")

    rows = csv.reader(trace, strict=True)
    if next(rows, None) != ["frame", "error_cm"]:
        raise ValueError("Expected a frame,error_cm header")

    expected = start
    previous = None
    peak = 0.0
    peak_frame = start
    for frame_text, distance_text in rows:
        frame = int(frame_text)
        distance = float(distance_text)
        if previous is not None and frame <= previous:
            raise ValueError(f"Duplicate or out-of-order frame {frame}")
        previous = frame
        if not math.isfinite(distance) or distance < 0:
            raise ValueError(f"Invalid distance at frame {frame}")
        if start <= frame <= end:
            if frame != expected:
                raise ValueError(f"Missing frame {expected}")
            expected += 1
            if distance > peak:
                peak = distance
                peak_frame = frame

    if expected <= end:
        raise ValueError(f"Missing frame {expected}")
    result = f"Peak error {peak} cm at frame {peak_frame}"
    if peak > limit:
        raise ValueError(f"{result} exceeds {limit} cm")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--hold", type=int, nargs=2, required=True, metavar=("START", "END"))
    parser.add_argument("--max-cm", type=float, required=True)
    args = parser.parse_args()
    try:
        with args.trace.open(encoding="utf-8-sig", newline="") as trace:
            print(check(trace, *args.hold, args.max_cm))
    except (ValueError, OSError, csv.Error) as error:
        parser.exit(1, f"{error}\n")
