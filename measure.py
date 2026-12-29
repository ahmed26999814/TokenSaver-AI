"""Compare text sizes without sending either input to a model."""
import argparse
import json
from pathlib import Path

def compare(before, after, count):
    a, b = count(before), count(after)
    return dict(before=a, after=b, saved=a-b,
                percent_saved=round(100*(a-b)/a, 2) if a else None)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="*", type=Path, help="two UTF-8 files, original then candidate")
    p.add_argument("--tokens", action="store_true", help="use optional tiktoken o200k_base")
    p.add_argument("--overhead", type=Path, help="extra instructions used only in the candidate")
    args = p.parse_args()
    if len(args.files) not in (0, 2):
        p.error("provide two files or none for a demo")
    try:
        if args.files:
            before, after = (f.read_text(encoding="utf-8") for f in args.files)
        else:
            from focus import table, encode
            before = encode([dict(workflow_name="بناء", run_number=i, passed=False, notes=None)
                             for i in range(80)])
            after = table(before)
        overhead = args.overhead.read_text(encoding="utf-8") if args.overhead else ""
    except (OSError, UnicodeError) as exc:
        p.error(str(exc))
    count, unit = len, "characters"
    if args.tokens:
        try:
            import tiktoken
            codec = tiktoken.get_encoding("o200k_base")
        except Exception:
            p.error("Install tiktoken and make o200k_base available, or omit --tokens for characters")
        count, unit = lambda s: len(codec.encode_ordinary(s)), "tokens (o200k_base)"
    out = compare(before, after, count)
    extra = count(overhead)
    out["after"] += extra
    out["saved"] -= extra
    if out["before"]:
        out["percent_saved"] = round(100*out["saved"]/out["before"], 2)
    print(json.dumps(dict(unit=unit, demo=not args.files, overhead=extra, **out)))

if __name__ == "__main__":
    main()
