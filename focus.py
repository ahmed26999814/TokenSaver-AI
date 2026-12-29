"""Local discovery views. Input via stdin. No storage or external calls."""
import json
import re
import sys

def encode(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False)

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate keys")
    return obj

def table(source):
    # Input is a JSON array. Output object means tabular form, array means unchanged.
    items = json.loads(source, object_pairs_hook=unique)
    if not isinstance(items, list):
        raise ValueError("expected a JSON array")
    if not items or not isinstance(items[0], dict) or not items[0]:
        return source
    fields = list(items[0])
    if not all(isinstance(x, dict) and list(x) == fields for x in items):
        return source
    packed = encode(dict(fields=fields, rows=[list(x.values()) for x in items]))
    return packed if len(packed) < len(source)*0.85 else source

def outline(source, term):
    # Heuristic hints only. Never reconstruct or edit source from these lines.
    rx = re.compile(r"^\s*(?:(?:export|abstract|default|async|declare|static)\s+)*(?:(?:class|interface|type|enum|function\s*\*?|def|mixin)\s+([\w$]+)|(?:const|let|var|final)\s+([\w$]+)\s*=\s*(?:async\s*)?(?:\(|function\b|[\w$]+\s*=>)|(?:Future(?:<[^>]+>)?|Widget|void|String|bool|int|double)\s+([\w$]+)\s*\()")
    found = []
    for n, line in enumerate(source.splitlines(), 1):
        match = rx.match(line)
        if match:
            name = next(x for x in match.groups() if x)
            if term.casefold() in name.casefold():
                found.append(f"{n} {name}")
    return "\n".join([f"Candidates: {len(found)}, showing up to 40", *found[:40]])

def cost(text):
    """Offline size heuristic. No model or network dependency."""
    return len(text.encode("utf-8"))

def auto(source, term):
    """Definition discovery only. Keep unresolved and ambiguous matches visible."""
    if not term:
        raise ValueError("missing symbol")
    matches = [(i, line) for i, line in enumerate(source.splitlines(), 1)
               if term.casefold() in line.casefold()]
    if not matches:
        return "No literal match. Check spelling and other files."
    candidates = outline(source, term).splitlines()[1:]
    if not candidates:
        return "\n".join([f"{len(matches)} literal hits, first 10:",
                          *(f"{n} {line[:180]}" for n,line in matches[:10])])
    exact = [row.split(" ", 1)[0] for row in candidates if row.split(" ", 1)[1] == term]
    if len(exact) == 1 and len(candidates) < 40:
        return exact[0]  # Candidate line only. Verify the source before use.
    summary = "\n".join(candidates)
    if len(candidates) == 40:
        summary += "\nPossibly truncated. Refine search."
    if len(matches) > 40:
        return summary
    literal = "\n".join(f"{i}:{line}" for i,line in matches)
    choices = [summary, literal]
    if len(source) <= len(literal):
        choices.append(source)
    return min(choices, key=cost)

if __name__ == "__main__":
    mode, *args = sys.argv[1:] or [""]
    if mode not in ("table", "outline", "auto"):
        sys.exit("focus.py table | outline [term] | auto SYMBOL < input")
    source = sys.stdin.read()
    try:
        if mode == "table":
            sys.stdout.write(table(source))
        else:
            print((auto if mode == "auto" else outline)(source, args[0] if args else ""))
    except (ValueError, RecursionError):
        sys.exit("Cannot safely summarize input. Inspect the original.")
