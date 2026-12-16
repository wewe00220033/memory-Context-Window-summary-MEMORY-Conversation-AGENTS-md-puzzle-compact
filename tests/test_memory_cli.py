import argparse
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

import memory_cli


class MemoryCliTests(unittest.TestCase):
    def test_normal_human_conversation_is_allowed(self):
        self.assertEqual(memory_cli.scan_text("أنا شغال في مشروع ودي تفاصيل الحوار العادي"), [])

    def test_email_is_rejected(self):
        self.assertEqual(memory_cli.scan_text("mail me at user@example.com")[0][1], "EMAIL")

    def test_egyptian_mobile_is_rejected(self):
        self.assertEqual(memory_cli.scan_text("اتصل على 01012345678")[0][1], "EG_PHONE")

    def test_ipv4_is_allowed(self):
        self.assertEqual(memory_cli.scan_text("host 192.0.2.10"), [])

    def test_payment_card_is_rejected(self):
        self.assertEqual(memory_cli.scan_text("card 4111 1111 1111 1111")[0][1], "PAYMENT_CARD")

    def test_payment_card_with_dashes_is_rejected(self):
        self.assertEqual(memory_cli.scan_text("card 4111-1111-1111-1111")[0][1], "PAYMENT_CARD")

    def test_git_sha_with_long_digit_run_is_allowed(self):
        sha = "8c03b75094867cd4c832a8b11362068284645585"
        self.assertEqual(memory_cli.scan_text(f"baseline {sha}"), [])

    def test_non_luhn_long_number_is_allowed(self):
        self.assertEqual(memory_cli.scan_text("order 1234 5678 9012 3456"), [])

    def test_api_key_assignment_is_rejected(self):
        self.assertEqual(memory_cli.scan_text("api_key=abcdefgh12345678")[0][1], "COMMON_SECRET_ASSIGNMENT")

    def test_openai_style_key_is_rejected(self):
        value = "sk-" + "a" * 20
        self.assertEqual(memory_cli.scan_text(value)[0][1], "OPENAI_STYLE_KEY")

    def test_github_token_is_rejected(self):
        value = "ghp_" + "a" * 20
        self.assertEqual(memory_cli.scan_text(value)[0][1], "GITHUB_TOKEN")

    def test_jwt_is_rejected(self):
        value = ".".join(("eyJ" + "a" * 10, "b" * 10, "c" * 10))
        self.assertEqual(memory_cli.scan_text(value)[0][1], "JWT")

    def test_build_is_deterministic_and_excludes_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "projects").mkdir()
            (root / "sources").mkdir()
            (root / "GLOSSARY.md").write_text("# Glossary\n", encoding="utf-8")
            (root / "PROFILE.md").write_text("# Profile\n", encoding="utf-8")
            (root / "PROJECTS.md").write_text("# Projects\n", encoding="utf-8")
            (root / "projects" / "one.md").write_text("# One\n", encoding="utf-8")
            (root / "sources" / "raw.md").write_text("MUST NOT APPEAR", encoding="utf-8")
            first = memory_cli.render_memory(root)
            second = memory_cli.render_memory(root)
            self.assertEqual(first, second)
            self.assertIn("# One", first)
            self.assertNotIn("MUST NOT APPEAR", first)

    def test_validate_ignores_python_rule_definitions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "memory_cli.py").write_text("user@example.com", encoding="utf-8")
            (root / "README.md").write_text("محتوى عادي", encoding="utf-8")
            self.assertEqual(memory_cli.validate(root), [])

    def test_validate_reports_public_markdown(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("user@example.com", encoding="utf-8")
            self.assertEqual(memory_cli.validate(root), [("README.md", 1, "EMAIL")])

    def test_add_delta_is_append_only(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                agent="test-agent",
                area="preference",
                operation="add",
                status="confirmed",
                exposure="public",
                source="owner",
                supersedes=None,
                content="معلومة عادية",
                evidence="قرار المالك",
            )
            target = memory_cli.add_delta(args, root)
            self.assertTrue(target.is_file())
            self.assertIn("معلومة عادية", target.read_text(encoding="utf-8"))

    def test_add_delta_resolves_same_second_filename_collision(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                agent="test-agent",
                area="preference",
                operation="add",
                status="confirmed",
                exposure="public",
                source="owner",
                supersedes=None,
                content="معلومة عادية",
                evidence="قرار المالك",
            )
            fixed_time = datetime(2026, 12, 9, 18, 0, 0, tzinfo=timezone.utc)
            fake_datetime = mock.Mock()
            fake_datetime.now.return_value = fixed_time
            with mock.patch.object(memory_cli, "datetime", fake_datetime):
                first = memory_cli.add_delta(args, root)
                second = memory_cli.add_delta(args, root)

            self.assertNotEqual(first, second)
            self.assertEqual(second.stem, f"{first.stem}-2")
            self.assertTrue(first.is_file())
            self.assertTrue(second.is_file())

    def test_add_delta_rejects_prohibited_content(self):
        with tempfile.TemporaryDirectory() as directory:
            args = argparse.Namespace(
                agent="test",
                area="preference",
                operation="add",
                status="confirmed",
                exposure="public",
                source="owner",
                supersedes=None,
                content="token=abcdefgh12345678",
                evidence="owner",
            )
            with self.assertRaises(ValueError):
                memory_cli.add_delta(args, Path(directory))

    def test_add_delta_rejects_prohibited_metadata_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            args = argparse.Namespace(
                agent="user@example.com",
                area="preference",
                operation="add",
                status="confirmed",
                exposure="public",
                source="owner",
                supersedes=None,
                content="معلومة عادية",
                evidence="owner",
            )
            with self.assertRaises(ValueError):
                memory_cli.add_delta(args, Path(directory))

    def test_save_appends_trick_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                kind="trick",
                title="external research",
                body="search github when stuck",
                source="owner",
                tags="workflow",
            )
            target = memory_cli.save_entry(args, root)
            self.assertTrue(target.is_file())
            text = target.read_text(encoding="utf-8")
            self.assertIn("external research", text)
            self.assertIn("search github when stuck", text)

    def test_save_rejects_prohibited_content(self):
        with tempfile.TemporaryDirectory() as directory:
            args = argparse.Namespace(
                kind="prompt",
                title="leak",
                body="token=abcdefgh12345678",
                source="owner",
                tags=None,
            )
            with self.assertRaises(ValueError):
                memory_cli.save_entry(args, Path(directory))

    def test_build_includes_knowledge(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "projects").mkdir()
            (root / "knowledge").mkdir()
            (root / "GLOSSARY.md").write_text("# Glossary\n", encoding="utf-8")
            (root / "PROFILE.md").write_text("# Profile\n", encoding="utf-8")
            (root / "PROJECTS.md").write_text("# Projects\n", encoding="utf-8")
            (root / "KNOWLEDGE.md").write_text("# Knowledge index\n", encoding="utf-8")
            (root / "knowledge" / "tricks.md").write_text("# Tricks\nMY TRICK\n", encoding="utf-8")
            rendered = memory_cli.render_memory(root)
            self.assertIn("# Knowledge index", rendered)
            self.assertIn("MY TRICK", rendered)


if __name__ == "__main__":
    unittest.main()
