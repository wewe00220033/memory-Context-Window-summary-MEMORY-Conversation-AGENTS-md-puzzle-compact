# سجل المراجعة

## دفعة 2026-12-10 · تحويل العقد إلى عام بالكامل

### ما تم فحصه

حالة Git (`main`، HEAD `24a1cd7`)، الملفات المتتبعة (20)، تاريخ الـ commits (11)، `memory_cli.py`، الاختبارات، `.github/workflows/verify.yml`، `.gitignore`، `check_safety.ps1`، وملفات التوثيق.

### نتائج قبل التعديل

- `BACKLOG.md:3`: وصف «المراجعة الهجومية».
- `BACKLOG.md:69` و`:84`: مدة ثابتة 7 أيام.
- `BACKLOG.md:82-84`: أسئلة محسومة بالعلنية وقاعدة لا ثوابت.
- `private` في `GLOSSARY.md:12` و`MEMORY.md:28` و`_TEMPLATE_DELTA.md:9` و`memory_cli.py:166`.
- `sources/raw-transcript-2026-12-09.md` فيه كلام قديم عن Private؛ تُرك كأرشيف.

### ما تم تغييره

- إضافة `docs/project-operating-instructions.md` و`docs/owner-instructions-2026-12-10.md` ومجلد `updates/`.
- تحديث `README.md` و`AGENTS.md` و`BACKLOG.md` و`GLOSSARY.md` و`_TEMPLATE_DELTA.md` و`memory_cli.py` والاختبارات، وإعادة بناء `MEMORY.md`.

### ما لم يُحذف

أي commit أو تعليق تاريخي أو ملف أرشيف.

### خلل أثناء العمل

أول محاولة رجعت تلقائيًا لأن أمر التحقق المركّب لم تقبله أداة التطبيق. لم يتأثر أي ملف، وأُعيد التطبيق بأمر تحقق مفرد.

## متابعة 2026-12-10 · تحقق GitHub وتقوية الحارس

- تأكد أن المستودع `Public` وأن `main` عند `9b764bd` ومتزامن محليًا قبل التعديل.
- تأكد نجاح آخر ثلاث تشغيلات مرصودة لـ GitHub Actions.
- فُحصت الفروع: `backup/pre-rewrite-bfb1d01` محلي فقط؛ GitHub ينشر `main` فقط.
- فُحص الـ commit غير المرتبط `5b8a4a8` بفحص أنماط محدود ولم يظهر تطابق حساس.
- تطابقات البريد في تاريخ Git تخص قيم `example.com` الوهمية داخل الاختبارات.
- أضيف كشف IPv4 وأرقام البطاقات المحتملة إلى الحارس مع اختبارين آليين.
- لم يُحذف Commit أو تعليق أو ملف أرشيف، ولم يُعد كتابة التاريخ.

## متابعة 2026-12-10 · سد فجوة حقول Delta النصية

- تأكد محليًا أن `main` متزامن مع `origin/main` عند HEAD `3e9b37e9df27326f6d80c20070a33cc6c0307084` قبل التعديل.
- شُغّل `python memory_cli.py validate` ونجح.
- شُغّل `python -m unittest discover -s tests -v` قبل التعديل ونجح 15 اختبارًا.
- شُغّل `python memory_cli.py build` ولم ينتج فرقًا في `MEMORY.md`.
- فحص تاريخ Git المحلي المحدود على 13 commit أظهر فقط أمثلة وهمية داخل `tests/test_memory_cli.py`.
- أُثبت خلل قبل الإصلاح: `memory_cli.add_delta` كان يرفض السر داخل `content` فقط، لكنه يقبل بريدًا داخل `agent` ويكتب الملف.
- أُصلح الحارس ليشمل حقول: `agent` و`area` و`source` و`supersedes` و`content` و`evidence`.
- أضيف اختبار يثبت رفض القيم الحساسة داخل حقول التعريف النصية.
- أضيفت `.gitattributes` لتثبيت نهايات الأسطر وتقليل فروق وهمية عبر Windows/Linux.
- بعد موافقة `GO`: شُغّل `python memory_cli.py validate` ونجح، وشُغّل `python -m unittest discover -s tests -v` ونجح 16 اختبارًا، وشُغّل `python memory_cli.py build` ولم يغيّر `MEMORY.md`.
- تم إنشاء commit `85bd6776223b15f0bb9af7862d529c65a2225942` ورفعه إلى `origin/main` دون force push أو rebase.
- تم التحقق من GitHub Actions بعد الرفع: run `48487405062` للـ HEAD `85bd6776223b15f0bb9af7862d529c65a2225942` اكتمل بنجاح.
- خلل أثناء العمل: أمر التحقق المركّب رفضته أداة التطبيق مرتين في هذه المتابعة ورجع التعديل تلقائيًا دون أثر على الملفات؛ أُعيد التطبيق بأمر تحقق مفرد، وشُغّل `validate` و`build` بأوامر منفصلة.
- تصحيح لادعاء سابق في تقرير تدقيق داخل المحادثة: قيل إن الحارس يغطي Groq وHF وSlack وBearer وCVV وفحص Luhn. البحث في المستودع لم يجد أيًا منها؛ التغطية الفعلية هي `RULES` في `memory_cli.py`. الفجوة سُجّلت كـ `O-09`.
- وُثّق في العقد نطاق `validate` الفعلي: الاستثناءات، الامتدادات، تخطي ملفات UTF-8 غير القابلة للقراءة، وعدم وجود Luhn. وأُضيفت كلمات المرور والبطاقات إلى وصف الفلترة في `README.md` و`OWNER_CONTRACT` وقائمة دمج الدلتا.
- صُحّح `BACKLOG.md` في B-03 بجوار النص الأصلي: العلنية ليست `accepted-risk` يعاد فتحه للخصوصية، بل قرار تشغيل مغلق، والاستثناء الوحيد هو القيم الحساسة أو فئات `never_sync` الجديدة.
- تم إنشاء commit `54ca46bfb6e342721f51a43df50faa7bd5cee10c` ورفعه إلى `origin/main` بعد نجاح `validate` و16 اختبارًا و`build` بلا فرق في `MEMORY.md`، دون force push أو rebase.
- تم التحقق من GitHub Actions بعد الرفع: workflow `Verify memory pack` للـ HEAD `54ca46bfb6e342721f51a43df50faa7bd5cee10c` اكتمل بنجاح (`run_number=6`, `conclusion=success`).
- تم إنشاء commit `6bf16299776f3d776a950464b9dee2e5f9261e2e` (مواءمة وصف الحارس مع `RULES`) ورفعه إلى `origin/main` بعد نجاح `validate` و16 اختبارًا و`build`، دون force push أو rebase.
- تم التحقق من GitHub Actions بعد الرفع: workflow `Verify memory pack` للـ HEAD `6bf16299776f3d776a950464b9dee2e5f9261e2e` اكتمل بنجاح (`run_number=7`, `conclusion=success`).
- إغلاق الدفعة: `main` متزامن مع `origin/main`، شجرة العمل نظيفة قبل تحديث السجلات، ولا عمل معلّق في الحزمة سوى البنود المفتوحة المسجلة.

## متابعة 2026-12-10 · تطوير نظام حفظ المعرفة

- نقطة البداية: `main` متزامن مع `origin/main` عند `6b17a9bea8041b8dc213c020d2f132cc5b31f8dd` وشجرة العمل نظيفة.
- أضيف `KNOWLEDGE.md` ومجلد `knowledge/` للفئات: `trick` و`prompt` و`keyword`.
- أضيف أمر `python memory_cli.py save` مع فحص `title` و`body` و`source` و`tags` قبل الكتابة.
- أضيفت ملفات المعرفة إلى مدخلات `python memory_cli.py build`، وأُعيد بناء `MEMORY.md`.
- حُفظ التفريغ الخام والنسخة المنظمة في `sources/raw-transcript-2026-12-10-develop-knowledge-system.md`.
- أضيفت 3 اختبارات: نجاح إضافة تريكة، رفض قيمة ممنوعة، ودخول المعرفة في البناء.
- شغّل اختبار smoke أمر `save` وكتب عنصرًا تجريبيًا فقط؛ اكتُشف قبل commit وحُذف بالكامل، ثم اعتُمدت اختبارات الوحدة كدليل السلوك بدل تلويث المعرفة العامة.
- نجحت الاختبارات أثناء التطبيق: `19/19`.
- التحقق النهائي قبل الـ commit: `python memory_cli.py validate` نجح (`exit=0`)، وتشغيل `python memory_cli.py build` مرتين أعطى نفس SHA256 لـ `MEMORY.md` (بناء حتمي)، والاختبارات `19/19` ناجحة، ولا يوجد أي أثر لعنصر smoke في `MEMORY.md` أو `knowledge/tricks.md`.
- تم إنشاء commit `1141a06c96515e5b2fc9fb28cb3b180afa568383` ورفعه إلى `origin/main` بدون force push أو rebase أو squash.
- تم التحقق من GitHub Actions بعد الرفع: workflow `Verify memory pack` للـ HEAD `1141a06c96515e5b2fc9fb28cb3b180afa568383` اكتمل بنجاح (`run_number=9`, `conclusion=success`).
- خلل أثناء العمل: `git diff --check` رفض سطرًا فارغًا في نهاية `knowledge/tricks.md` نتج عن حذف عنصر الـ smoke؛ أُصلح قبل الـ commit وأُعيدت كل الفحوصات.
- لم يُحذف أو يُعد كتابة أي commit قديم، ولم يُستخدم force push أو rebase أو squash.

## متابعة · منهجية الوكلاء (`D-08` / `O-11`)

- التفريغ الخام محفوظ في `sources/raw-transcript-agent-methodology.md`، والمنظّم بخريطته في `sources/organized-transcript-agent-methodology.md`. إعادة إرسال النص نفسه لا تستدعي إنشاء نسخة ثالثة. القرار في `updates/decisions.md`، والمحاولات ونتائجها في `updates/task-ledger.md`، والدلتا في `updates/memory-deltas/memory-delta-2026-12-10-agent-methodology.md`.
- بعد إضافة الدلتا وقبل تعديل سجل المراجعة ده: نجحت الاختبارات `19/19`، ونجح `python memory_cli.py validate`. بناء `MEMORY.md` مرتين أعطى نفس بصمة SHA256: `D03DE2B7C2871C7147A6E9911BA0DCF08C3330EB143D9013A71AE5C294F67722`.
- نجح `git diff --check` للتغييرات المتتبعة غير المفهرسة. ظهرت تنبيهات تحويل نهايات الأسطر من CRLF إلى LF، مش أخطاء اختبار. الفحص ده ما شملش الملفات الجديدة غير المتتبعة. وفحص المحتوى الحالي مش فحص لتاريخ Git كله (`O-02`).


دليل دفعة دخول الوكيل، 2026-12-13: نجح 19/19 اختبارًا محليًا، وتطابق بناءا MEMORY.md بالبصمة D03DE2B7C2871C7147A6E9911BA0DCF08C3330EB143D9013A71AE5C294F67722، ونجح فحص الأمان. نُشر ec7bf2b10694fc46025a2bc21ca9bf8775f08b64 على main؛ [تشغيل GitHub Actions رقم 12](https://github.com/wewe00220033/memory-Context-Window-summary-MEMORY-Conversation-AGENTS-md-puzzle-compact/actions/runs/49085793665) اكتمل بنجاح لنفس النسخة. هذا ليس فحص أسرار لكامل تاريخ Git ولا تجربة وكيل مستقل.

## متابعة 2026-12-14 · إصلاح إنذار البطاقة وتوحيد الحارس مع `D-10`

- نقطة البداية: `main` متزامن مع `origin/main` عند `8c03b75`، وثمانية ملفات متتبعة معدلة وملفان غير متتبعين.
- أُثبت أن إنذار `PAYMENT_CARD` في السطر الخامس من `updates/task-ledger.md` كان 17 رقمًا داخل بصمة Git بطول 40 خانة تساوي `HEAD`، أي إنذار خاطئ وليس بيانات بطاقة.
- قبل الإصلاح كان النمط `(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)` بلا تحقق Luhn، فكان يرفض أي 13–19 رقمًا حتى داخل رمز سداسي أطول.
- بعد الإصلاح: `CARD_CANDIDATE` بحدود `(?<![0-9A-Za-z])` و`(?![0-9A-Za-z])`، وطول 13–19 رقمًا، واجتياز `luhn_valid` قبل اعتبار السطر مخالفًا.
- أُزيلت قاعدة `IPV4` من `RULES` ووُحّد النص في `OWNER_CONTRACT` وقالب الدمج والعقد مع `D-10`.
- أُضيفت اختبارات: بصمة Git طويلة مسموحة، رقم طويل غير صالح Luhn مسموح، بطاقة بمسافات وبشرطات مرفوضة، IPv4 مسموح.
- نتيجة التحقق بعد الإصلاح: `python -m unittest discover -s tests -v` نجح `22/22`، و`python memory_cli.py validate` رجع `SAFETY CHECK PASSED`، وأُعيد بناء `MEMORY.md` مرتين بنفس البصمة `F19E274AFBE2CDA8B27E9A3E2CE0E9A72941303A35DF2D9E7DACCB8CFE571C89`.
- رُوجع `projects-catalog.json` قبل الإدراج: 11 مشروعًا، ووصف مبني على توثيق وقوائم ملفات فقط، ومسارات محلية مطلقة، ولا قيم سرية. أُضيف له رابط من `README.md` و`PROJECTS.md` وبقي خارج `MEMORY.md`.
- نُشر الـ commit `1ac474bd0a54917ea7d63fe3b1ad6a23f164ec55` إلى `origin/main` دون force push، وأكد `git ls-remote` نفس الـ SHA. GitHub Actions `Verify memory pack` رقم `14` (`run id=49908226123`) اكتمل بنجاح لنفس النسخة. لم يُحذف أو يُعد كتابة أي commit قديم.
