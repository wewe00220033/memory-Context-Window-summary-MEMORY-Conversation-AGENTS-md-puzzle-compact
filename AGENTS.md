# تعليمات الوكيل

1. اقرأ `README.md` ثم `MEMORY.md`؛ الثاني هو السياق الموحّد المولّد للاستخدام.
2. اقرأ `docs/project-operating-instructions.md` قبل أي تغيير في الحوكمة أو البنية.
3. عند الحاجة للدليل، ارجع إلى ملف المصدر المذكور داخل `MEMORY.md`.
4. لا تعدّل `MEMORY.md` يدويًا. عدّل المصدر المعتمد ثم شغّل `python memory_cli.py build`.
5. أضف المعلومات الجديدة كـ Delta باستخدام `python memory_cli.py add-delta` أو سجّلها في `updates/`؛ لا تكتبها مباشرة في الملفات المولّدة. التريكات والبرومبتات الناجحة والكلمات المفتاحية تُحفظ بـ `python memory_cli.py save` داخل `knowledge/`.
6. شغّل `python memory_cli.py validate` و`python -m unittest discover -s tests -v` قبل أي commit.
7. لا تخمّن عند التعارض؛ انقله إلى `conflicts/` أو `updates/open-issues.md`.
8. ممنوع حذف تاريخ Git أو أي تعليق قديم، وممنوع فرض جدول زمني ثابت.
9. اترك Memory Delta أو handoff في `updates/` قبل إنهاء دفعة العمل.
10. للمهمات متعددة الخطوات استخدم `updates/task-ledger.md`. عند التعثر اتبع قسم «حل المشكلات والتعلّم من التنفيذ» في العقد. لا تسجّل النجاح بلا دليل ولا تترك عائقًا بلا خطوة استئناف.

العقد الملزم وحدود الفلترة موجودة في `docs/project-operating-instructions.md` و`MEMORY.md` و`PROFILE.md`، وهي لا تجيز رفض الكلام البشري العادي أو تفاصيل الشغل غير السرية.
