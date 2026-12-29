"""Compare input token counts for ordinary chat. No output-quality or account-usage measurement."""
import json,subprocess
import tiktoken
from pathlib import Path
root=Path(__file__).resolve().parent
enc=tiktoken.get_encoding('o200k_base')
count=lambda s:len(enc.encode_ordinary(s))
groups={
 'polite_requests':[
  x.format(i=i) for i in range(1,31) for x in [
   'من فضلك، أريد منك أن تساعدني في كتابة رسالة اعتذار في {i} كلمة دون ذكر الاسم، وشكرًا لك مقدمًا.',
   'Please, I would like you to help me write an email in {i} words without names, thank you in advance.',
   "S'il vous plaît, Je voudrais que vous m'aidiez à rédiger un texte de {i} lignes sans prénom, merci d'avance."]],
 'already_direct':[x.format(i=i) for i in range(1,11) for x in ['عرّف التضخم في {i} نقاط','Explain this in {i} lines','Traduis en {i} lignes']],
 'protected_quotes':[x.format(i=i) for i in range(1,11) for x in ['Please, translate "{i}"','من فضلك، ترجم "{i}"',"S'il vous plaît, traduis «{i}»"]]
}
all_results={}
for k,items in groups.items():
 script='const c=require("./chat.js");let s="";process.stdin.on("data",x=>s+=x);process.stdin.on("end",()=>process.stdout.write(JSON.stringify(JSON.parse(s).map(c.concise))));'
 result=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(items),text=True,cwd=root))
 a=sum(map(count,items));b=sum(min(count(x),count(y)) for x,y in zip(items,result))
 all_results[k]={'cases':len(items),'before':a,'after':b,'saving_pct':round(100*(a-b)/a,2)}
activation=subprocess.check_output(['node','-e','process.stdout.write(require("./chat.js").activation)'],text=True,cwd=root)
all_results['activation']={'previous':78,'current':count(activation),'saving_pct':round(100*(78-count(activation))/78,2)}
print(json.dumps(all_results,indent=2))
