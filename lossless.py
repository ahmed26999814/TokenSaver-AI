"""Reversible compression of repeated lines and uniform JSON objects.
JSON whitespace and object member order are not preserved in table mode.
"""
import argparse
import json
import sys
from itertools import groupby

def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)

def pack(text):
    lines = text.splitlines(keepends=True)
    runs = [[line, sum(1 for _ in group)] for line, group in groupby(lines)]
    candidates = [text, dump({"format":"TokenSaver runs v1","runs":runs})]
    try:
        rows = json.loads(text, object_pairs_hook=unique, parse_float=reject_number, parse_constant=reject_number)
        if isinstance(rows,list) and rows and all(isinstance(r,dict) and r.keys()==rows[0].keys() for r in rows):
            fields = list(rows[0])
            constants = {k:rows[0][k] for k in fields if all(dump(r[k])==dump(rows[0][k]) for r in rows)}
            fields = [k for k in fields if k not in constants]
            matrix = [[r[k] for k in fields] for r in rows]
            candidates += [dump({"format":"TokenSaver table v1","constants":constants,"fields":fields,"rows":matrix})]
    except (ValueError, TypeError, RecursionError):
        pass
    return candidates

def reject_number(value):
    raise ValueError("non-integer JSON number")

def unique(pairs):
    obj = {}
    for k,v in pairs:
        if k in obj: raise ValueError("duplicate key")
        obj[k] = v
    return obj

def unpack(text):
    obj=json.loads(text)
    if obj["format"]=="TokenSaver runs v1":
        return "".join(line*n for line,n in obj["runs"])
    if obj["format"]=="TokenSaver table v1":
        return dump([{**obj["constants"],**dict(zip(obj["fields"],row))} for row in obj["rows"]])
    raise ValueError("Unknown format")

def choose(text,count=len,overhead=0):
    candidates=pack(text)
    best=min(candidates,key=count)
    return best if count(best)+overhead<count(text) else text

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--unpack",action="store_true")
    p.add_argument("--tokens",action="store_true")
    p.add_argument("--overhead",type=int,default=0,help="additional token or character budget")
    args=p.parse_args()
    if args.overhead<0: p.error("overhead must be nonnegative")
    count=len
    if args.tokens:
        import tiktoken
        enc=tiktoken.get_encoding("o200k_base")
        count=lambda s:len(enc.encode_ordinary(s))
    # Preserve CRLF in run mode.
    text=sys.stdin.buffer.read().decode("utf-8")
    sys.stdout.buffer.write((unpack(text) if args.unpack else choose(text,count,args.overhead)).encode("utf-8"))
if __name__=="__main__": main()
