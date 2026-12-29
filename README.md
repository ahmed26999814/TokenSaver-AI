# TokenSaver AI

[📱 ابدأ من هاتفك · Mobile prompts](MOBILE.md) · [Quick start](#quick-start) · [Measurement](#measurement)

أدوات مجانية لتقليل النص الذي يقرأه المساعد أثناء البرمجة. تعمل محليًا ببايثون 3.9 أو أحدث، دون مفتاح API أو مكتبات إضافية.

**من الهاتف** افتح [تعليمات المحادثة](CHAT.md) وانسخ النص العربي إلى تعليماتك المخصصة. إذا كان تطبيقك يدعم استيراد المهارات، يمكنك تنزيل هذا المشروع بصيغة ZIP واستيراده بعد مراجعة محتواه.

**للمبرمجين** شغّل الأمثلة أدناه من جذر المشروع. تعرض أداة البحث مواضع محتملة للدوال. تأكد من الكود الأصلي قبل التعديل. تختصر أداة السجلات المخرجات مع إبقاء حالة الخروج، وقد تخفي بعض التفاصيل.

لا تتطلب الأدوات اشتراكًا إضافيًا. تختلف نسبة التوفير حسب المهمة ولا توجد نسبة مضمونة.

## قِس التوفير بنفسك

شغّل `python3 measure.py` لمقارنة عدد الأحرف في 80 سجلًا تجريبيًا قبل تجميع الحقول المتكررة وبعده. لعدّ التوكنات استخدم الخيار الاختياري أدناه.

| المقارنة | قبل | بعد | التوفير |
|---|---:|---:|---:|
| أحرف | 5,511 | 1,897 | 65.58% |
| توكنات | 1,522 | 657 | 56.83% |
| توكنات مع إضافة تعليمات المهارة مرة واحدة | 1,522 | 765 | 49.74% |

هذه نتائج مثال واحد باستخدام `o200k_base`. لا تقيس استهلاك الاشتراك أو جودة الرد. النسبة السالبة تعني زيادة الاستهلاك. تأكد من بقاء المعلومات الضرورية قبل اعتماد النص الأقصر.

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

## Measurement

Run the first command for a character comparison with no dependencies. Token counting requires the optional tiktoken package. Installation and the first tokenizer download may need internet access. Input text stays local.

```bash
python3 measure.py
python3 -m pip install tiktoken
python3 measure.py --tokens
python3 measure.py --tokens --overhead SKILL.md
```

Compare your own two UTF-8 files with `python3 measure.py before.txt after.txt --tokens`. Add `--overhead SKILL.md` only if the second workflow loads those extra instructions. The tool counts the overhead separately. Negative savings mean growth. Empty baselines return null for the percentage. Results cover the supplied text only, excluding provider overhead, reasoning and any other tool traffic.

Check all tests with `python3 -m unittest discover -v`. Review the original and condensed content for equivalent meaning before deciding which to use.
