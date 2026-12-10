# Memory Delta

- id: `delta-20261210-delta-metadata-guard`
- area: `project-governance`
- operation: `update`
- status: `confirmed`
- exposure: `public`
- source: `local audit after owner GO`

## ما تغيّر

أُثبت خلل في `memory_cli.py add-delta`: الفحص كان يراجع `content` فقط، بينما حقول مثل `agent` أو `source` أو `evidence` كان يمكن أن تحتوي بريدًا أو سرًا وتُكتب داخل ملف Delta. تم توسيع الفحص ليشمل حقول الدلتا النصية كلها قبل الكتابة.

## الدليل

قبل الإصلاح: تجربة محلية أنشأت Delta عند وضع بريد داخل `agent` مع محتوى عادي، وظهرت النتيجة `DELTA_NON_CONTENT_SECRET_ACCEPTED=True`. بعد الإصلاح يغطي الاختبار `test_add_delta_rejects_prohibited_metadata_fields` هذا المسار.

## ما بقي مفتوحًا

راجع `updates/open-issues.md`، خصوصًا فحص تاريخ Git بأداة أسرار متخصصة لأن `gh` غير متاح محليًا.
