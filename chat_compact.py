"""Conservative optional prompt cleanup. Review before sending."""
import re
import sys

def concise(text):
    if not text or len(text)>50000 or re.search(r'[\r\n`"«»“”‘’{}\[\]<>]', text):
        return text
    result=re.sub(r"^(?:(?:من فضلك|لو سمحت|رجاءً|Please|S’il vous plaît|S'il vous plaît)[،, ]+)+", "", text, flags=re.I)
    for prefix, replacement in [
        ('أريد منك أن تساعدني في كتابة ', 'اكتب '),
        ('I would like you to help me write ', 'Write '),
        ('Could you please help me write ', 'Write '),
        ("Je voudrais que vous m'aidiez à rédiger ", 'Rédigez '),
    ]:
        if result.lower().startswith(prefix.lower()):
            result=replacement+result[len(prefix):]
            break
    result=re.sub(r"[ ،,]+(?:وشكرًا لك مقدمًا|وشكرا لك مقدما|وشكرًا جزيلًا|thank you in advance|thanks in advance|merci d’avance|merci d'avance)[.!؟]?$", "", result, flags=re.I)
    return result if result.strip() and len(result)<len(text) else text

if __name__=='__main__':
    text=sys.stdin.buffer.read().decode('utf-8')
    sys.stdout.buffer.write(concise(text).encode('utf-8'))
