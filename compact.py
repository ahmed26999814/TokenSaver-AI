"""Small local previews of changed lines or selected source ranges."""
import argparse
import difflib
from pathlib import Path

def select(lines, specs):
    intervals = []
    for spec in specs:
        first, _, last = spec.partition("-")
        a, b = int(first), int(last or first)
        if not 1 <= a <= b <= len(lines):
            raise ValueError("Range outside file: " + spec)
        intervals.append((a, b))
    previous = 0
    for a, b in sorted(intervals):
        if previous and a > previous + 1:
            yield "...\n"
        for i in range(max(previous + 1, a), b + 1):
            yield f"{i}: {lines[i-1].rstrip(chr(10))}\n"
        previous = max(previous, b)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(required=True, dest="mode")
    part = subs.add_parser("lines")
    part.add_argument("file", type=Path)
    part.add_argument("ranges", nargs="+")
    diff = subs.add_parser("diff")
    diff.add_argument("before", type=Path)
    diff.add_argument("after", type=Path)
    diff.add_argument("-C", type=int, default=2)
    def read(path):
        return path.read_text(encoding="utf-8").splitlines(True)
    a = p.parse_args()
    try:
        if a.mode == "lines":
            output = select(read(a.file), a.ranges)
        else:
            if a.C < 0:
                p.error("Context must be nonnegative")
            output = difflib.unified_diff(read(a.before), read(a.after), "before", "after", n=a.C)
        for line in output:
            print(line, end="" if line.endswith("\n") else "\n")
    except (OSError, ValueError) as exc:
        p.error(str(exc))
if __name__ == "__main__":
    main()
