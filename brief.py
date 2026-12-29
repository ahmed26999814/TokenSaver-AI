"""Keep short output intact and prioritize failures in long command logs."""
import collections
import re
import subprocess
import sys

if len(sys.argv) < 2:
    sys.exit("Usage: brief.py COMMAND [ARGS]")
error = re.compile(r"error|fail|exception|not ok|fatal|assert|panic|traceback", re.I)
warning = re.compile(r"warn|deprecated|skipped", re.I)
ansi = re.compile(r"\x1b\[[0-9;]*m")
tail = collections.deque(maxlen=5)
groups = [{}, {}]
small = []
count = chars = matches = 0
with subprocess.Popen(sys.argv[1:], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                      text=True, errors="replace") as proc:
    for count, line in enumerate(proc.stdout, 1):
        chars += len(line)
        if chars <= 800:
            small.append(line)
        text = ansi.sub("", line).strip()
        match = error.search(text)
        group = groups[0] if match else groups[1]
        match = match or warning.search(text)
        left = max(0, match.start() - 80) if match and len(text) > 200 else 0
        short = ("..." if left else "") + text[left:left+200]
        if len(text) > left+200:
            short += "..."
        if match:
            matches += 1
            if short in group:
                group[short][1] += 1
            else:
                # Retain first root causes and a rolling selection of late diagnostics.
                if len(group) >= 8:
                    del group[list(group)[4]]
                group[short] = [count, 1]
        tail.append((count, short))
    code = proc.wait()
if chars <= 800:
    sys.stdout.write("".join(small))
else:
    seen = set()
    shown = {}
    for group in groups:
        for value, (n, repeats) in group.items():
            if len(shown) >= 10:
                break
            shown[n] = value + (f" [x{repeats}]" if repeats > 1 else "")
            seen.add(value)
    if code:
        for n, value in tail:
            if value and value not in seen:
                shown[n] = value
                seen.add(value)
    for n, value in sorted(shown.items()):
        print(f"{n} {value}")
    print(f"exit={code} lines={count} diagnostic_lines={matches} shown={len(shown)}")
sys.exit(code if code >= 0 else 128 - code)
