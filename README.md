# TokenSaver AI

**[ابدأ من هاتفك · ChatGPT أو Claude](https://ahmed26999814.github.io/TokenSaver-AI/)**　·　[تنزيل مهارة البرمجة الكاملة](https://ahmed26999814.github.io/TokenSaver-AI/token-saver-ai.zip)　·　[English](#english)

يساعدك TokenSaver AI على اختصار الردود وتقليل الكود والسجلات التي ترسلها للمساعد. يمكنك استخدامه بطريقتين حسب حاجتك.

## من الهاتف

1. افتح [صفحة الإعداد](https://ahmed26999814.github.io/TokenSaver-AI/) واضغط **نسخ لـ ChatGPT** أو **نسخ لـ Claude**.
2. أضف النص إلى تعليمات حسابك واحفظه مرة واحدة. سيظهر مكان اللصق تحت الزرين. احتفظ بتعليماتك القديمة.

النص يوجّه أسلوب الرد. لا يثبّت برامج ولا يغيّر حدود الاشتراك. لإلغائه احذف الفقرة التي أضفتها. إذا منع المتصفح النسخ الآلي فانسخ النص المحدّد يدويًا.

## للمبرمجين

راجع [الحزمة الكاملة](token-saver-ai.zip) قبل تثبيتها. تشمل تعليمات الاستخدام وأدوات بايثون والاختبارات. لا تحتاج إلى مفتاح API.

- **Claude** افتح [الإضافات](https://claude.ai/plugins) واختر Add ثم Upload plugin وارفع ملف ZIP. [شرح Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- **ChatGPT** إن كان حسابك يدعم رفع المهارات فاختر Plugins ثم Skills ثم Add ثم Upload. [شرح OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **محليًا** نزّل [المشروع](https://github.com/ahmed26999814/TokenSaver-AI/archive/refs/heads/main.zip) وفك ضغطه وشغّل الأمثلة من مجلده باستخدام Python 3.9 أو أحدث.

## كيف تختصر ما ترسله؟

| المهمة | الأمر |
|---|---|
| إظهار التغييرات فقط مع سطرين حولها | `python3 compact.py diff old.py new.py` |
| قراءة أسطر متداخلة مرة واحدة | `python3 compact.py lines focus.py 1-8 6-12` |
| تحديد موضع دالة | `python3 focus.py auto outline < focus.py` |
| تجميع أسماء الحقول المتكررة في JSON | `python3 focus.py table < rows.json` |
| اختصار مخرجات الاختبارات مع حفظ رمز الخروج | `python3 brief.py python3 -m unittest discover` |
| مقارنة نصين واحتساب تكلفة التعليمات الإضافية | `python3 measure.py before.txt after.txt --tokens --overhead SKILL.md` |

مثلًا، إذا عدّلت سطرًا واحدًا في ملف طويل فابدأ بالفروق ثم افتح الدوال المتأثرة عند الحاجة. إن كان الملف قصيرًا فقد يكون عرضه كاملًا أوفر. تجنب إرسال الأسرار. يمكن أن يخفي الملخص بعض الأخطاء، فراجع الأصل عند الشك.

## جرّب القياس بنفسك

```bash
python3 -m unittest discover -v
python3 measure.py
python3 -m pip install tiktoken
python3 measure.py --tokens
python3 measure.py --tokens --overhead SKILL.md
```

السطران الأولان لا يحتاجان مكتبات إضافية. يختبر المثال 80 سجلًا مصطنعًا بترميز o200k_base.

| العينة | قبل | بعد | التوفير |
|---|---:|---:|---:|
| تجميع الحقول فقط | 1522 | 657 | 56.83% |
| مع تعليمات المشروع المختصرة مرة واحدة | 1522 | 789 | 48.16% |
| مع تعليمات المهارة الكاملة مرة واحدة بدل المختصرة | 1522 | 965 | 36.60% |

لتكرار السطر الأخير شغّل آخر أمر من داخل مجلد المهارة بعد فك ضغط حزمة التثبيت. هذه أعداد توكنات النصوص المحددة فقط. لا تقيس استهلاك الحساب أو جودة الإجابة. النسبة السالبة تعني أن النص الجديد أطول.

## English

[Choose ChatGPT or Claude](https://ahmed26999814.github.io/TokenSaver-AI/) for short Arabic preferences, or use the [English prompts](MOBILE.md). Paste once into your account instructions. For a compatible coding assistant, review and upload the [standalone skill ZIP](token-saver-ai.zip) separately. Skill support varies by product and account.

Use Python 3.9+ from the project root. The examples above use Bash. Replace sample input names with your UTF-8 files. The diff preview normalizes line endings and is for reading, not patching. Line ranges are one-based and inclusive. Check symbol matches against source. Run only trusted noninteractive commands with brief.py. Token counting optionally uses tiktoken, which may download its vocabulary on first use. Your input text stays local. The synthetic benchmark measures selected text, not subscription savings.
