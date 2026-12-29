"""Reproducible text-size benchmark. No model calls or quality score."""
import json
from lossless import choose
import tiktoken
from pathlib import Path
enc=tiktoken.get_encoding('o200k_base')
count=lambda s:len(enc.encode_ordinary(s))
overhead=count(Path(__file__).with_name("SKILL.md").read_text())
for name,fixtures in [
 ("short",["اكتب تقريرًا في 3 نقاط "+str(i) for i in range(40)]),
 ("logs",[(f"INFO request finished status=200 route=/api/{i}\n"*200)+"ERROR request 503\n" for i in range(40)]),
 ("json",[json.dumps([{"environment":"production","deployment_region":"eu-central","build_status":"success","id":j,"note":i} for j in range(200)]) for i in range(40)])]:
    a=sum(map(count,fixtures));b=sum(count(choose(s,count,overhead=overhead)) for s in fixtures)
    applied=sum(choose(s,count,overhead=overhead)!=s for s in fixtures)
    b+=overhead*applied
    print(json.dumps(dict(group=name,cases=len(fixtures),before=a,after=b,saving=round(100*(a-b)/a,2),applied=applied,overhead=overhead)))
