# TokenSaver AI

**[ابدأ من هاتفك · ChatGPT أو Claude](https://ahmed26999814.github.io/TokenSaver-AI/)**　·　[تنزيل مهارة البرمجة الكاملة](https://ahmed26999814.github.io/TokenSaver-AI/token-saver-ai.zip)　·　[English](#english)

يساعدك TokenSaver AI على اختصار الردود وتقليل الكود والسجلات التي ترسلها للمساعد. يمكنك استخدامه بطريقتين حسب حاجتك.

## من الهاتف

1. افتح [صفحة الإعداد](https://ahmed26999814.github.io/TokenSaver-AI/) واضغط **نسخ وفتح ChatGPT** أو **نسخ وفتح Claude**.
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

## TokenSaver AI — تحديث الضغط والتثبيت

- افتح الموقع، اختر ChatGPT أو Claude، واحفظ التعليمات المختصرة مرة واحدة في إعدادات الحساب. مهارة البرمجة اختيارية. لا يفعّل الموقع إعدادات حسابك من تلقاء نفسه.
- ثبّت التطبيق من قائمة المتصفح. في بعض أجهزة Android يمكن إرسال النص إليه من قائمة المشاركة بعد التثبيت. بعد الضغط استخدم زر المشاركة لإرساله إلى المساعد. النص لا يُرسل إلى خادم الأداة. يدعم محرك العد العمل دون اتصال بعد تحميله.
- سجّل المقارنات بإرادتك. يحفظ الموقع مجموع الفرق والتاريخ فقط على الجهاز، دون حفظ النص. الأعداد بترميز OpenAI o200k_base، وقد تختلف في النماذج الأخرى.
- إعدادات الواجهة الأساسية بالعربية والإنجليزية والفرنسية. تعليمات الإعداد وبعض الرسائل التفصيلية بالعربية.
- يختار lossless.py بين النص الأصلي، وتجميع الأسطر المتكررة المتتالية، وجدولة JSON المتجانس مع الحقول الثابتة. البيانات الجدولية تحافظ على القيم والأنواع؛ لا تحافظ على المسافات وترتيب مفاتيح الكائن. لتجنب فقدان الدقة لا تُجدول أرقام JSON غير الصحيحة. يمكنك استرجاع النص المضغوط باستدعاء --unpack. لا تستخدمه مع نص يحتاج تنسيقًا حرفيًا إذا كان من نوع الجدول.

```bash
python3 -m pip install tiktoken  # optional; free tokenizer
python3 lossless.py --tokens --overhead 102 < build.log > packed.txt
python3 benchmark.py
python3 -m unittest discover -v
```

| 40 عينة مصطنعة لكل مجموعة | الأصل | بعد | التوفير |
|---|---:|---:|---:|
| سجلات متكررة | 96200 | 5560 | 94.22% |
| JSON متجانس | 264040 | 21640 | 91.80% |
| محادثات قصيرة (لم تُضغط) | 400 | 400 | 0% |

قياس حجم النص فقط مع إضافة 102 توكن (حجم SKILL.md) لكل عينة مُعالجة. إذا تم تحميل المهارة في كل محادثة حتى عندما لا تستخدم، فهناك تكلفة إضافية لا يشملها صف المحادثات القصيرة. قابلية استرجاع البيانات لا تثبت أن إجابة النموذج على النص المضغوط تطابق إجابته على النص الأصلي. لا يتوفر قياس إجمالي استهلاك ChatGPT وClaude أو ضمان توفير 90% في كل مهمة.

### English — new release

Install the PWA from your browser, optionally share text to it on supported Android devices, review the suggested compression, then share the result. Skill downloads are available for compatible assistants. Fallback preferences are available for other accounts; there is no universal automatic installation link. The local lossless utility preserves repeated lines and homogeneous JSON values, choosing the original when compression does not pay off. The synthetic benchmark includes 120 samples; no API calls or paid services are required. Run the commands above.

### Research and references

- [RTK](https://github.com/rtk-ai/rtk) — command-output filtering.
- [LLMLingua](https://github.com/microsoft/LLMLingua) — learned prompt compression; not bundled, because semantic loss and device/model overhead require separate evaluation.
- [Aider repository map](https://aider.chat/docs/repomap.html) — selective context and symbol mapping.
- [OpenAI Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) — eligibility varies.
- [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) — platform-specific installation.
- [Web Share Target](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target) — device/browser compatibility varies.

## واجهة الهاتف المبسطة

صفحة البداية تعرض ChatGPT وClaude فقط. [أدوات الاختصار والقياس والمشاركة](https://ahmed26999814.github.io/TokenSaver-AI/tools.html) متاحة بصورة منفصلة.

## تحديث المحادثات اليومية

الزر الرئيسي ينسخ تعليمات من 40 توكنًا (مقابل 78 سابقًا) ويحاول فتح المساعد في تبويب جديد. إذا منع المتصفح النسخ أو فتح التبويب، يتوفر رابط وطريقة نسخ يدوية. **احفظ التعليمات مرة واحدة في إعدادات حسابك**؛ لا يمكن لموقع خارجي حفظ الإعداد تلقائيًا. تعليمات ChatGPT المخصصة متوفرة لجميع الخطط وفق [الدليل الرسمي](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions). [Claude personalization](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features) يوضح تعليمات الحساب. قد لا تُطبق في المحادثات غير المخصصة أو بعض المساحات.

وضع المحادثة يزيل عبارات مجاملة محددة عند بداية الطلب ونهايته، ويترك النصوص المقتبسة ومتعددة الأسطر والبيانات المنظمة دون تغيير. راجع الاقتراح قبل استخدامه. زر متابعة المحادثة الطويلة ينسخ طلب ملخص يحفظ الحقائق والقيود والأرقام ومراجع المصادر؛ تكلفته وفائدته الفعلية تختلفان حسب طول المحادثة ولا يجري النقل تلقائيًا.

```bash
node test_chat.js
python3 chat-benchmark.py
```

قياس المدخلات فقط (o200k_base): 150 عينة مصطنعة، 90 طلبًا مع حشو و30 طلبًا مباشرًا و30 مع اقتباسات. الأولى 2490 → 990 (60.24%)، البقية بقيت دون تغيير، وإجمالي العينات 2950 → 1450 (50.85%). تعليمات التخصيص 78 → 40 (48.72% أقل من الإصدار السابق). لا تُجمع النسب. إذا شغّلت التعليمات في كل دور فإنها تضيف تكلفة إلى السياق، ولا توجد قياسات لاستهلاك المحادثات الكامل أو لجودة الإجابات الناتجة.

أفكار بحثية استفدنا منها: [LLMLingua](https://github.com/microsoft/LLMLingua) و[Selective Context](https://github.com/liyucheng09/Selective_Context) لتقليل السياق، و[LangChain message utils](https://github.com/langchain-ai/langchain/blob/master/libs/core/langchain_core/messages/utils.py) و[slimcontext](https://github.com/agentailor/slimcontext) للميزانية والتلخيص. أُخذت أفكار الانتقاء والمحافظة على السياق المهم، دون دمج نماذج ضغط قد تحذف معنى أو تتطلب موارد إضافية.

**English:** One tap copies the compact account preference and attempts to open the assistant. You still need to save it once in the assistant's settings. The local chat mode offers conservative, editable phrase rewrites in Arabic, English and French. The handoff button copies a prompt for a reviewable conversation summary. Benchmarks measure text size, not model quality or subscription limits.
