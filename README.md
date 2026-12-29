# TokenSaver AI

أدوات مجانية لتقليل النص الذي يقرأه المساعد أثناء البرمجة. تعمل محليًا ببايثون 3.9 أو أحدث، دون مفتاح API أو مكتبات إضافية.

**من الهاتف** افتح [تعليمات المحادثة](CHAT.md) وانسخ النص العربي إلى تعليماتك المخصصة. إذا كان تطبيقك يدعم استيراد المهارات، يمكنك تنزيل هذا المشروع بصيغة ZIP واستيراده بعد مراجعة محتواه.

**للمبرمجين** شغّل الأمثلة أدناه من جذر المشروع. تعرض أداة البحث مواضع محتملة للدوال. تأكد من الكود الأصلي قبل التعديل. تختصر أداة السجلات المخرجات مع إبقاء حالة الخروج، وقد تخفي بعض التفاصيل.

لا تتطلب الأدوات اشتراكًا إضافيًا. تختلف نسبة التوفير حسب المهمة ولا توجد نسبة مضمونة.

## Quick start

Use [chat preferences](CHAT.md) for everyday replies. For compatible agents, copy this folder as `token-saver-ai` into the agent's skills directory, including SKILL.md and both Python tools. For local use, run from the project root in Bash with Python 3.9+.

```bash
python3 focus.py auto outline < focus.py
python3 focus.py outline < focus.py
python3 brief.py python3 -m unittest discover
```

- **auto** suggests a line number for a unique definition. **outline** lists up to 40 candidates. These are heuristics. Verify against the source and check all callers.
- **table** reads a JSON array on stdin. Uniform records can become a fields/rows object when smaller. Use for inspection only.
- **brief** runs the supplied command, merges stdout and stderr and samples noisy diagnostics. Only run trusted, noninteractive commands. Avoid secrets. Read full diagnostics when necessary.
- No telemetry, external model or API key. These utilities reduce selected outputs. They do not control account quotas or guarantee savings.
