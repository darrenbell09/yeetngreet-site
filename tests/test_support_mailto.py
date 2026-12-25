"""Pre-filled support mailto is encoded and wired only to product-support links."""

from __future__ import annotations

import pathlib
import unittest
from html.parser import HTMLParser
from urllib.parse import parse_qs, urlparse


ROOT = pathlib.Path(__file__).resolve().parents[1]
SNIPPET_PATH = ROOT / "snippets" / "support-mailto.href"

SUPPORT_SOURCES = (
    "docsrc/support.md",
    "overrides/partials/footer.html",
    "index.html",
    "product.html",
    "privacy.html",
    "terms.html",
    "refunds.html",
    "404.html",
)

BARE_BODY_SOURCES = (
    "privacy.html",
    "terms.html",
    "refunds.html",
    "pricing.html",
    "docsrc/pricing-and-licensing.md",
)

REQUIRED_BODY = (
    "YeetnGreet version (Help > About)",
    "Windows version",
    "Plan (Free, Starter, Growth, Business, Scale, Large, or Enterprise)",
    "Microsoft 365 tenant domain",
    "Workflow (Onboarding, Offboarding, License Report, or Activation)",
    "What I did",
    "What I expected",
    "Exact error or screenshot",
    r"Documents\YeetnGreet",
    "Never send passwords, tokens, client secrets, or full mailbox contents",
)


class _MailtoCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.footer_hrefs: list[str] = []
        self.body_hrefs: list[str] = []
        self._in_footer = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: (v or "") for k, v in attrs}
        if tag == "footer":
            self._in_footer = True
        if tag == "a" and data.get("href", "").startswith("mailto:"):
            href = data["href"]
            if self._in_footer:
                self.footer_hrefs.append(href)
            else:
                self.body_hrefs.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag == "footer":
            self._in_footer = False


def snippet() -> str:
    return SNIPPET_PATH.read_text(encoding="utf-8").strip()


def parse_mailtos(html: str) -> _MailtoCollector:
    parser = _MailtoCollector()
    parser.feed(html)
    return parser


class SupportMailtoTests(unittest.TestCase):
    def test_snippet_is_encoded_mailto_with_required_prompts(self) -> None:
        href = snippet()
        self.assertTrue(href.startswith("mailto:support@yeetngreet.app?"))
        self.assertEqual(href.count("\n"), 0)
        self.assertNotIn(" ", href)
        self.assertIn("%20", href)
        self.assertIn("%0D%0A", href)
        self.assertIn("%5C", href)
        self.assertIn("%3E", href)
        self.assertNotIn("Help > About", href)

        parsed = urlparse(href)
        self.assertEqual(parsed.scheme, "mailto")
        self.assertEqual(parsed.path, "support@yeetngreet.app")
        fields = parse_qs(parsed.query, keep_blank_values=True)
        self.assertEqual(fields["subject"], ["YeetnGreet support"])
        self.assertEqual(len(fields["body"]), 1)
        body = fields["body"][0]
        for needle in REQUIRED_BODY:
            self.assertIn(needle, body)
        lower = body.lower()
        self.assertNotRegex(lower, r"\bseats?\b")
        self.assertNotRegex(lower, r"\bmsp\b")
        self.assertNotIn("community", lower)
        self.assertNotIn("open source", lower)

    def test_support_sources_paste_the_snippet(self) -> None:
        href = snippet()
        for rel in SUPPORT_SOURCES:
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn(href, text, rel)
            self.assertEqual(text.count(href), 1, rel)

    def test_marketing_and_docs_footers_expose_the_snippet_href(self) -> None:
        href = snippet()
        for rel in (
            "index.html",
            "product.html",
            "privacy.html",
            "terms.html",
            "refunds.html",
            "404.html",
            "docs/index.html",
            "docs/support/index.html",
        ):
            page = parse_mailtos((ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn(href, page.footer_hrefs, rel)
            if rel == "docs/support/index.html":
                self.assertIn(href, page.body_hrefs, rel)

    def test_pricing_footer_stays_bare(self) -> None:
        href = snippet()
        pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
        self.assertNotIn(href, pricing)
        page = parse_mailtos(pricing)
        self.assertEqual(page.footer_hrefs, ["mailto:support@yeetngreet.app"])
        self.assertIn("mailto:support@yeetngreet.app", page.body_hrefs)

    def test_purpose_specific_body_links_stay_bare(self) -> None:
        href = snippet()
        for rel in BARE_BODY_SOURCES:
            text = (ROOT / rel).read_text(encoding="utf-8")
            if rel.endswith(".md"):
                self.assertIn("](mailto:support@yeetngreet.app)", text, rel)
                self.assertNotIn(href, text, rel)
                continue
            page = parse_mailtos(text)
            self.assertTrue(page.body_hrefs, rel)
            for body_href in page.body_hrefs:
                self.assertEqual(body_href, "mailto:support@yeetngreet.app", rel)

    def test_support_page_lists_match_the_template(self) -> None:
        support = (ROOT / "docsrc/support.md").read_text(encoding="utf-8")
        for needle in (
            "YeetnGreet version",
            "Help > About",
            "Windows version",
            "Free, Starter, Growth, Business, Scale, Large, or Enterprise",
            "Microsoft 365 tenant domain",
            "Onboarding, Offboarding, License Report, or Activation",
            "What you did, what you expected, and the exact error or screenshot",
            r"Documents\YeetnGreet",
            "Never send passwords, tokens, client secrets, or full mailbox contents",
        ):
            self.assertIn(needle, support)


if __name__ == "__main__":
    unittest.main()
