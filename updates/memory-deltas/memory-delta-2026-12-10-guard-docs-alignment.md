# Memory Delta

- id: `delta-20261210-guard-docs-alignment`
- area: `project-governance`
- operation: `update`
- status: `confirmed`
- exposure: `public`
- source: `local audit after commit 54ca46b`

## ما تغيّر

- وصف الحارس في `README.md` و`OWNER_CONTRACT` داخل `memory_cli.py` (ومنه `MEMORY.md` المولّد) صار يذكر كلمات المرور وأرقام البطاقات صراحة، مطابقًا لـ `RULES` الفعلية.
- `docs/project-operating-instructions.md` يوثّق الآن نطاق `validate` الحقيقي: الأنماط المغطاة، الملفات المستثناة (`tests/` و`memory_cli.py` و`check_safety.ps1`)، تخطي الامتدادات غير النصية والملفات غير القابلة للقراءة كـ UTF-8، وأن فحص البطاقات نمطي بلا Luhn.
- قائمة دمج الدلتا المولّدة من `add-delta` تذكر كلمات المرور والبطاقات.
- تصحيح ادعاء خاطئ ورد في تقرير تدقيق داخل المحادثة (تغطية Groq/HF/Slack/Bearer/CVV/Luhn): غير موجود في الكود. سُجّلت الفجوة كـ `O-09` في `updates/open-issues.md`.

## الدليل

`grep` على المستودع لم يجد أيًا من تلك الأنماط؛ `RULES` في `memory_cli.py` هي القائمة الوحيدة. بعد التعديل: `validate` ناجح، 16 اختبارًا ناجحة، و`build` أعاد توليد `MEMORY.md` بسطر العقد المحدث فقط.

## ما بقي مفتوحًا

`O-02` و`O-03` و`O-05` و`O-06` و`O-08` و`O-09` في `updates/open-issues.md`. `PROFILE.md:16` يحمل صياغة المالك الأصلية «وما يشبهها» وتُركت كما هي لأنها اقتباس مؤرخ.
