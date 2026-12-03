"""Offline documentation contract tests; no application services are required."""

from __future__ import annotations

import base64
import importlib.util
import ipaddress
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "scripts" / "build-user-docs.py"
PAGES = {"quickstart.md": "index.html", "user-guide.md": "user-guide.html", "privacy.md": "privacy.html"}
ASSETS = {"docs.css", "alerts-setup.png", "delivery-preferences.png", "delegation-subscribers.png"}
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aX1cAAAAASUVORK5CYII="
)


def load_builder():
    spec = importlib.util.spec_from_file_location("user_docs_builder", BUILDER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BuilderTests(unittest.TestCase):
    def setUp(self):
        if not BUILDER.exists():
            self.fail("The allowlisted documentation builder has not been implemented")
        self.builder = load_builder()
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.source = self.root / "source"
        self.output = self.root / "site"
        (self.source / "assets").mkdir(parents=True)
        for name in PAGES:
            (self.source / name).write_text(
                "# Guide\n\n[Other guide](user-guide.md#guide)\n\n"
                "![Alert settings](assets/alerts-setup.png)\n", encoding="utf-8"
            )
        for name in ASSETS:
            (self.source / "assets" / name).write_bytes(b"body { color: #222; }" if name.endswith(".css") else PNG)

    def build(self):
        return self.builder.build(self.source, self.output)

    def test_only_allowlisted_files_are_published_and_previous_artifact_replaced(self):
        private = "PRIVATE_APPENDIX_SENTINEL"
        (self.source / "private-access.md").write_text(private)
        (self.source / "assets" / "secret.txt").write_text(private)
        self.output.mkdir()
        (self.output / "index.html").write_text(private)
        self.build()
        expected = set(PAGES.values()) | {f"assets/{name}" for name in ASSETS}
        actual = {p.relative_to(self.output).as_posix() for p in self.output.rglob("*") if p.is_file()}
        self.assertEqual(actual, expected)
        for path in self.output.rglob("*"):
            if path.is_file():
                self.assertNotIn(private.encode(), path.read_bytes())

    def test_unknown_output_contents_are_never_removed(self):
        self.output.mkdir()
        user_data = self.output / "notes.txt"
        user_data.write_text("Keep my notes")
        with self.assertRaises(ValueError):
            self.build()
        self.assertEqual(user_data.read_text(), "Keep my notes")
        self.assertEqual(list(self.output.iterdir()), [user_data])

    def test_failed_validation_preserves_existing_artifact_without_partial_files(self):
        self.build()
        previous = {p.relative_to(self.output): p.read_bytes() for p in self.output.rglob("*") if p.is_file()}
        (self.source / "privacy.md").write_text("# Changed page\n\n[Broken](missing.md)")
        with self.assertRaises(ValueError):
            self.build()
        actual = {p.relative_to(self.output): p.read_bytes() for p in self.output.rglob("*") if p.is_file()}
        self.assertEqual(actual, previous)
        empty_output = self.root / "failed-build"
        with self.assertRaises(ValueError):
            self.builder.build(self.source, empty_output)
        self.assertFalse(empty_output.exists())

    def test_generated_text_is_checked_after_markdown_entity_decoding(self):
        (self.source / "quickstart.md").write_text("# Guide\n\nuser&#64;company.invalid")
        with self.assertRaises(ValueError):
            self.build()

    def test_public_destinations_use_the_docs_only_canonical_site(self):
        self.assertEqual(self.builder.PUBLIC_URLS, {
            "https://github.com/lindawa/ai-meeting-delegate-docs",
            "https://lindawa.github.io/ai-meeting-delegate-docs/",
        })

    def test_markdown_links_rewritten_and_raw_html_escaped(self):
        with (self.source / "quickstart.md").open("a") as source:
            source.write('\n<script>alert("unsafe")</script>\n\n<img src=x onerror=alert(1)>\n')
        self.build()
        html = (self.output / "index.html").read_text()
        self.assertIn('href="user-guide.html#guide"', html)
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script", html)
        self.assertNotIn("<img src=x", html)
        self.assertIn('aria-current="page"', html)
        self.assertIn('href="#main"', html)

    def test_data_tables_are_accessible_and_do_not_require_inline_styles(self):
        with (self.source / "privacy.md").open("a") as source:
            source.write("\n| Information | Purpose |\n| :--- | ---: |\n| Account | Access |\n")
        self.build()
        markup = (self.output / "privacy.html").read_text()
        self.assertIn('class="table-scroll"', markup)
        self.assertIn('aria-label="Data handling details"', markup)
        self.assertIn('tabindex="0"', markup)
        self.assertIn('scope="col"', markup)
        self.assertIn("<table>", markup)
        self.assertNotIn('style="', markup)

    def test_broken_or_unapproved_links_and_images_fail_closed(self):
        for markdown in (
            "[Missing](missing.md)", "[Anchor](user-guide.md#missing)",
            "![Missing](assets/missing.png)", "![](assets/alerts-setup.png)",
            "[Private appendix](private-access.md)", "[Outside](../README.md)",
            "[Unapproved](https://example.org/)", "![Remote](https://example.org/image.png)",
            "![Remote](https://github.com/lindawa/ai-meeting-delegate)",
            "![Stylesheet](assets/docs.css)",
            "[Absolute](/index.html)", "[Encoded](%2e%2e/private-access.md)",
        ):
            with self.subTest(markdown=markdown):
                (self.source / "quickstart.md").write_text("# Guide\n\n" + markdown)
                with self.assertRaises(ValueError):
                    self.build()

    def test_no_remote_active_content_or_private_data(self):
        for text in (
            "user@company.invalid", "https://" + "private.example.internal/",
            str(ipaddress.IPv4Address(0xC0A80117)),
            str(ipaddress.IPv4Address(0xAC140304)), str(ipaddress.IPv4Address(0x0A020304)),
            "/home/operator/private",
            "https://github.com/other/private", "ghp_" + "a" * 30,
        ):
            with self.subTest(text=text):
                (self.source / "quickstart.md").write_text("# Guide\n\n" + text)
                with self.assertRaises(ValueError):
                    self.build()
        (self.source / "quickstart.md").write_text("# Guide\n")
        (self.source / "assets" / "docs.css").write_text('@import "https://example.org/font.css";')
        with self.assertRaises(ValueError):
            self.build()

    def test_missing_asset_and_symlink_are_not_published(self):
        asset = self.source / "assets" / "alerts-setup.png"
        asset.unlink()
        with self.assertRaises(ValueError):
            self.build()
        outside = self.root / "outside.png"
        outside.write_bytes(PNG)
        asset.symlink_to(outside)
        with self.assertRaises(ValueError):
            self.build()

    def test_output_cannot_overwrite_sources_or_existing_symlink(self):
        for output in (self.source, self.source / "_site", self.root):
            with self.subTest(output=output), self.assertRaises(ValueError):
                self.builder.build(self.source, output)
        destination = self.root / "destination"
        destination.mkdir()
        self.output.symlink_to(destination, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.build()


class RepositoryDocsTests(unittest.TestCase):
    def test_privacy_preserves_detailed_data_handling_boundaries(self):
        source = (ROOT / "docs/user/privacy.md").read_text().lower()
        for heading in (
            "## information categories and purposes",
            "## processing lifecycle",
            "## hosting and provider boundaries",
            "## capture is not the same as recording",
            "## protection of stored information",
            "## feedback and operational records",
            "## retention and deletion",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, source)
        self.assertIn("not necessarily anonymous", source)
        self.assertIn("turning off webex recording or transcription", source)
        self.assertIn("not a universal stop-capture control", source)
        self.assertIn("infrastructure encryption", source)

    def test_all_pages_declare_light_and_dark_system_support(self):
        with tempfile.TemporaryDirectory() as output:
            site = Path(output) / "site"
            load_builder().build(ROOT / "docs" / "user", site)
            for filename in PAGES.values():
                with self.subTest(filename=filename):
                    markup = (site / filename).read_text()
                    self.assertIn('<meta name="color-scheme" content="light dark">', markup)
                    self.assertNotIn("<script", markup)

    def test_styles_follow_device_theme_without_changing_capture_images(self):
        css = (ROOT / "docs/user/assets/docs.css").read_text()
        self.assertIn("@media (prefers-color-scheme: dark)", css)
        self.assertIn("background: var(--background)", css)
        self.assertIn("color: var(--text)", css)
        self.assertNotIn("invert(", css)
        self.assertIn("@media print", css)

    def test_nudge_toggle_limitation_is_explicit(self):
        guide = (ROOT / "docs/user/user-guide.md").read_text().lower()
        self.assertIn("toggle is not currently enforced", guide)
        self.assertIn("may still appear", guide)

    def test_real_guides_build_and_have_resolvable_links_and_images(self):
        self.assertTrue(BUILDER.is_file(), "Documentation builder is required")
        with tempfile.TemporaryDirectory() as output:
            load_builder().build(ROOT / "docs" / "user", Path(output) / "site")

    def test_onboarding_keywords_and_delivery_precede_delegation(self):
        path = ROOT / "docs" / "user" / "quickstart.md"
        self.assertTrue(path.exists(), "Quickstart is required")
        source = path.read_text()
        self.assertGreaterEqual(len(source.splitlines()), 100)
        self.assertLessEqual(len(source.splitlines()), 130)
        headings = [line for line in source.splitlines() if line.startswith("## ")]
        alerts = next(i for i, h in enumerate(headings) if "keywords" in h.lower())
        delivery = next(i for i, h in enumerate(headings) if "delivery" in h.lower())
        delegate = next(i for i, h in enumerate(headings) if "delegate" in h.lower())
        self.assertLess(alerts, delivery)
        self.assertLess(delivery, delegate)
        before_delegation = source.split(headings[delegate])[0].lower()
        for invariant in (
            "warning", "project update", "action item", "user@example.com",
            "app and webex dm", "keyword filters",
            "save alerts", "default subscriber", "personas", "default persona",
            "subscriber dm alert threshold", "save delivery preferences",
            "working hours timezone", "morning digest timezone", "live nudges",
        ):
            self.assertIn(invariant, before_delegation)
        delegation = source.split(headings[delegate])[1].lower()
        for invariant in ("select", "subscriber", "review", "recipients"):
            self.assertIn(invariant, delegation)

    def test_readme_links_to_sources_and_published_hub(self):
        source = (ROOT / "README.md").read_text()
        for link in ("docs/user/quickstart.md", "docs/user/user-guide.md", "docs/user/privacy.md",
                     "https://lindawa.github.io/ai-meeting-delegate-docs/"):
            self.assertIn(f"]({link})", source)

    def test_workflow_separates_pr_validation_from_main_only_deployment(self):
        workflow = ROOT / ".github" / "workflows" / "pages.yml"
        self.assertTrue(workflow.exists(), "Pages workflow is required")
        source = workflow.read_text()
        build, deploy = source.split("\n  deploy:\n", 1)
        self.assertIn("pull_request:", build)
        self.assertIn("workflow_dispatch:", build)
        self.assertIn("branches: [main]", build)
        self.assertIn("contents: read", build)
        self.assertNotIn("pages: write", build)
        self.assertNotIn("id-token: write", build)
        self.assertIn(
            "github.ref == 'refs/heads/main' && (github.event_name == 'push' || "
            "github.event_name == 'workflow_dispatch')", deploy
        )
        self.assertNotIn("PAGES_ENABLED", source)
        self.assertIn("pages: write", deploy)
        self.assertIn("id-token: write", deploy)
        self.assertIn("needs: build", deploy)
        self.assertNotIn("actions/configure-pages@", build)
        self.assertIn("actions/configure-pages@", deploy)
        self.assertIn("actions/upload-pages-artifact@", build)
        self.assertIn("actions/deploy-pages@", deploy)
        self.assertIn("path: _site", build)
        test_command = 'python -m unittest discover -s scripts -p "test_user_docs.py"'
        self.assertLess(build.index(test_command), build.index("python scripts/build-user-docs.py"))
        self.assertIn("docs/user/requirements.txt", build)


if __name__ == "__main__":
    unittest.main()
