#!/usr/bin/env python3
"""Build and validate the public memory pack, and add append-only deltas."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MEMORY_FILE = ROOT / "MEMORY.md"
TEXT_SUFFIXES = {"", ".md", ".txt", ".json", ".yml", ".yaml"}
EXCLUDED_PARTS = {".git", ".useai", "__pycache__", "tests"}
EXCLUDED_FILES = {"memory_cli.py", "check_safety.ps1"}

KNOWLEDGE_KINDS = {
    "trick": "tricks.md",
    "prompt": "prompts.md",
    "keyword": "keywords.md",
}

KNOWLEDGE_TITLES = {
    "trick": "التريكات والحلول",
    "prompt": "البرومبتات الناجحة",
    "keyword": "الكلمات المفتاحية",
}

CARD_CANDIDATE = re.compile(r"(?<![0-9A-Za-z])(?:\d[ -]?){12,18}\d(?![0-9A-Za-z])")

RULES = {
    "EG_PHONE": re.compile(r"(?<!\d)(?:\+?20|0)1[0125]\d{8}(?!\d)"),
    "EMAIL": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "GOOGLE_API_KEY": re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    "OPENAI_STYLE_KEY": re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    "GITHUB_TOKEN": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "JWT": re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    "COMMON_SECRET_ASSIGNMENT": re.compile(
        r"(?:api[_-]?key|token|secret|password|passwd|pwd)\s*[:=]\s*['\"]?[^'\"\s]{8,}",
        re.IGNORECASE,
    ),
}

OWNER_CONTRACT = """## عقد المالك الملزم

- المستودع عام (`Public`) بقرار نهائي من المالك، ولا توجد طبقة تشغيل خاصة أو مخفية.
- الفلترة الآلية ترفض فقط الأسرار التقنية وما يشبهها: كلمات المرور، مفاتيح الأسرار، مفاتيح API، التوكنات، الإيميلات، أرقام الموبايلات، وأرقام البطاقات التي تجتاز فحص Luhn. عنوان IP وحده ليس سببًا للرفض.
- ممنوع فلترة أو رفض أو تقييد الكلام البشري العادي أو تفاصيل الشغل أو الحوارات لمجرد وصفها بأنها «بيانات حساسة»؛ المالك اعتمد أن المحتوى الكلامي غير السري مسموح وعام.
- لا توجد دورية ثابتة للتحديث أو المراجعة؛ التحديث يحدث عند وجود شغل فعلي أو قرار أو مشكلة أو تسليم.
- ممنوع حذف تاريخ Git أو التعليقات القديمة؛ التصحيح يُضاف بجانب الأصل.
- لا يتحول الاستنتاج إلى حقيقة مؤكدة من غير اعتماد المالك.
"""


def public_files(root: Path = ROOT):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        if path.name in EXCLUDED_FILES or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        yield path


def luhn_valid(digits: str) -> bool:
    total = 0
    for position, character in enumerate(reversed(digits)):
        value = ord(character) - ord("0")
        if position % 2 == 1:
            value *= 2
            if value > 9:
                value -= 9
        total += value
    return total % 10 == 0


def has_payment_card(line: str) -> bool:
    for match in CARD_CANDIDATE.finditer(line):
        digits = re.sub(r"[ -]", "", match.group())
        if 13 <= len(digits) <= 19 and luhn_valid(digits):
            return True
    return False


def scan_text(text: str):
    hits = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for name, pattern in RULES.items():
            if pattern.search(line):
                hits.append((line_number, name))
        if has_payment_card(line):
            hits.append((line_number, "PAYMENT_CARD"))
    return hits


def validate(root: Path = ROOT) -> list[tuple[str, int, str]]:
    hits = []
    for path in public_files(root):
        try:
            text = path.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            continue
        for line_number, rule in scan_text(text):
            hits.append((path.relative_to(root).as_posix(), line_number, rule))
    return hits


def render_memory(root: Path = ROOT) -> str:
    sections = [
        "# الذاكرة المرجعية للوكيل\n",
        "> ملف مولّد آليًا بواسطة `python memory_cli.py build`. لا تعدّله يدويًا؛ عدّل ملفات المصدر ثم أعد البناء.\n",
        OWNER_CONTRACT,
    ]
    inputs = [root / "GLOSSARY.md", root / "PROFILE.md", root / "PROJECTS.md", root / "KNOWLEDGE.md"]
    inputs.extend(sorted((root / "projects").glob("*.md")))
    inputs.extend(root / "knowledge" / name for name in sorted(KNOWLEDGE_KINDS.values()))
    for path in inputs:
        if not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        sections.append(f"\n---\n\n## المصدر: `{relative}`\n\n{path.read_text(encoding='utf-8-sig').strip()}\n")
    return "\n".join(sections).rstrip() + "\n"


def build(root: Path = ROOT) -> Path:
    output = root / "MEMORY.md"
    content = render_memory(root)
    temporary = output.with_suffix(".md.tmp")
    temporary.write_text(content, encoding="utf-8", newline="\n")
    temporary.replace(output)
    return output


def slug(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")
    return cleaned or "agent"


def delta_public_text_fields(args) -> dict[str, str]:
    fields = {
        "agent": args.agent,
        "area": args.area,
        "source": args.source,
        "content": args.content,
        "evidence": args.evidence,
    }
    if args.supersedes:
        fields["supersedes"] = args.supersedes
    return fields


def add_delta(args, root: Path = ROOT) -> Path:
    field_hits = []
    for field, value in delta_public_text_fields(args).items():
        for line_number, rule in scan_text(value):
            field_hits.append((field, line_number, rule))
    if field_hits:
        rules = ", ".join(sorted({rule for _, _, rule in field_hits}))
        fields = ", ".join(sorted({field for field, _, _ in field_hits}))
        raise ValueError(f"delta contains prohibited public data in {fields}: {rules}")

    now = datetime.now(timezone.utc)
    base_identifier = f"delta-{now.strftime('%Y%m%d-%H%M%S')}-{slug(args.agent)}"
    target_dir = root / "inbox"
    target_dir.mkdir(parents=True, exist_ok=True)
    supersedes = args.supersedes or "—"

    for sequence in range(1, 1001):
        identifier = base_identifier if sequence == 1 else f"{base_identifier}-{sequence}"
        target = target_dir / f"{identifier}.md"
        body = f"""# Memory Delta

- id: `{identifier}`
- agent: {args.agent}
- created_at: {now.isoformat(timespec='seconds')}
- area: `{args.area}`
- operation: `{args.operation}`
- status: `{args.status}`
- exposure: `{args.exposure}`
- source: {args.source}
- supersedes: {supersedes}

## المحتوى الجديد

{args.content.strip()}

## الدليل

{args.evidence.strip()}

## إجراء الدمج

- [ ] اعتماد المالك مطلوب.
- [ ] لا تكرار.
- [ ] لا يوجد سر تقني أو كلمة مرور أو مفتاح API أو توكن أو إيميل أو رقم موبايل أو رقم بطاقة صالح (Luhn).
- [ ] تحديد الملف الهدف.
"""
        try:
            with target.open("x", encoding="utf-8", newline="\n") as handle:
                handle.write(body)
            return target
        except FileExistsError:
            continue

    raise RuntimeError("could not allocate a unique delta filename after 1000 attempts")


def save_knowledge_text_fields(args) -> dict[str, str]:
    fields = {"title": args.title, "body": args.body}
    if args.source:
        fields["source"] = args.source
    if args.tags:
        fields["tags"] = args.tags
    return fields


def save_entry(args, root: Path = ROOT) -> Path:
    field_hits = []
    for field, value in save_knowledge_text_fields(args).items():
        for line_number, rule in scan_text(value):
            field_hits.append((field, line_number, rule))
    if field_hits:
        rules = ", ".join(sorted({rule for _, _, rule in field_hits}))
        fields = ", ".join(sorted({field for field, _, _ in field_hits}))
        raise ValueError(f"knowledge entry contains prohibited public data in {fields}: {rules}")

    target = root / "knowledge" / KNOWLEDGE_KINDS[args.kind]
    target.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    source = args.source or "—"
    tags = args.tags or "—"
    entry = (
        f"\n## {args.title.strip()}\n\n"
        f"- added: {now.isoformat(timespec='seconds')}\n"
        f"- kind: `{args.kind}`\n"
        f"- source: {source}\n"
        f"- tags: {tags}\n\n"
        f"{args.body.strip()}\n"
    )
    if not target.exists():
        target.write_text(f"# {KNOWLEDGE_TITLES[args.kind]}\n", encoding="utf-8", newline="\n")
    with target.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    return target


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    commands = result.add_subparsers(dest="command", required=True)
    commands.add_parser("build", help="rebuild MEMORY.md from canonical source files")
    commands.add_parser("validate", help="scan public content for prohibited technical secrets and contact data")

    delta = commands.add_parser("add-delta", help="create an append-only delta in inbox/")
    delta.add_argument("--agent", required=True)
    delta.add_argument("--area", required=True)
    delta.add_argument("--operation", choices=("add", "update", "remove", "conflict"), required=True)
    delta.add_argument("--status", choices=("confirmed", "inferred", "disputed"), required=True)
    delta.add_argument("--exposure", choices=("public", "redacted", "never_sync"), default="public")
    delta.add_argument("--source", required=True)
    delta.add_argument("--supersedes")
    delta.add_argument("--content", required=True)
    delta.add_argument("--evidence", required=True)

    save = commands.add_parser("save", help="append a reusable trick, prompt, or keyword to knowledge/")
    save.add_argument("--kind", choices=("trick", "prompt", "keyword"), required=True)
    save.add_argument("--title", required=True)
    save.add_argument("--body", required=True)
    save.add_argument("--source")
    save.add_argument("--tags")
    return result


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    if args.command == "build":
        path = build()
        print(f"BUILT: {path.relative_to(ROOT).as_posix()}")
        return 0
    if args.command == "validate":
        hits = validate()
        if hits:
            print("SAFETY CHECK FAILED: prohibited public data found.", file=sys.stderr)
            for path, line_number, rule in hits:
                print(f"{path}:{line_number}:{rule}", file=sys.stderr)
            return 1
        print("SAFETY CHECK PASSED: no prohibited technical secrets or contact data found.")
        return 0
    if args.command == "save":
        try:
            path = save_entry(args)
        except ValueError as error:
            print(f"SAVE FAILED: {error}", file=sys.stderr)
            return 1
        print(f"SAVED: {path.relative_to(ROOT).as_posix()}")
        return 0
    try:
        path = add_delta(args)
    except ValueError as error:
        print(f"ADD DELTA FAILED: {error}", file=sys.stderr)
        return 1
    print(f"CREATED: {path.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
