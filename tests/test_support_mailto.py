from __future__ import annotations

import pathlib
import re
import unittest
from html.parser import HTMLParser
from urllib.parse import parse_qs, quote, unquote, urlsplit

from tests.support_mailto import (
    SUPPORT_EMAIL,
    SUPPORT_MAILTO_HREF,
    SUPPORT_MAILTO_HREF_HTML,
    SUPPORT_MAIL_BODY,
    SUPPORT_MAIL_SUBJECT,
    build_support_mailto_href,
)


ROOT = pathlib.Path(__file__).resolve().parents[1]
SUPPORT_ADDR = f"mailto:{SUPPORT_EMAIL}"
BARE = SUPPORT_ADDR

REQUIRED_BODY_SNIPPETS = (
    "YeetnGreet version (Help > About)",
    "Windows version",
    "Plan (Free, Starter, Growth, Business, Scale, Large, or Enterprise)",
    "Microsoft 365 tenant domain",
    "Workflow (Onboarding, Offboarding, License Report, or Activation)",
    "What I did",
    "What I expected",
    "Exact error or screenshot",
    r"Documents\YeetnGreet",
    "Never send passwords, tokens, client secrets, or full mailbox contents.",
)

BANNED_COPY = (
    "seat",
    "seats",
    "Community",
    "MSP",
    "open source",
)

MARKETING_SUPPORT_FOOTERS = (
    "index.html",
    "product.html",
    "privacy.html",
    "terms.html",
    "refunds.html",
    "404.html",
)

PURPOSE_SPECIFIC_BARE = {
    "privacy.html": 2,
    "refunds.html": 1,
    "terms.html": 1,
    "pricing.html": 2,
    "docsrc/pricing-and-licensing.md": 1,
}


class _HrefCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []
        self.footer_hrefs: list[str] = []
        self.body_hrefs: list[str] = []
        self._in_footer = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: (v or "") for k, v in attrs}
        if tag == "footer":
            self._in_footer = True
        if tag == "a" and data.get("href"):
            href = data["href"]
            self.hrefs.append(href)
            if self._in_footer:
                self.footer_hrefs.append(href)
            else:
                self.body_hrefs.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag == "footer":
            self._in_footer = False


def parse_html(html: str) -> _HrefCollector:
    parser = _HrefCollector()
    parser.feed(html)
    return parser


def support_hrefs(hrefs: list[str]) -> list[str]:
    return [href for href in hrefs if href.startswith(SUPPORT_ADDR)]


def decode_mailto(href: str) -> tuple[str, str, str]:
    parsed = urlsplit(href)
    if parsed.scheme != "mailto":
        raise AssertionError(f"not a mailto href: {href}")
    query = parse_qs(parsed.query, keep_blank_values=True, strict_parsing=True)
    if set(query) != {"subject", "body"}:
        raise AssertionError(f"mailto query keys {sorted(query)} in {href}")
    if len(query["subject"]) != 1 or len(query["body"]) != 1:
        raise AssertionError(f"mailto query must have one subject and one body: {href}")
    return parsed.path, query["subject"][0], query["body"][0]


class SupportMailtoTests(unittest.TestCase):
    def test_canonical_href_is_stable_and_encoded(self) -> None:
        self.assertEqual(SUPPORT_MAILTO_HREF, build_support_mailto_href())
        self.assertEqual(SUPPORT_MAIL_SUBJECT, "YeetnGreet support request")
        self.assertEqual(SUPPORT_MAIL_BODY, decode_mailto(SUPPORT_MAILTO_HREF)[2])
        self.assertNotIn(" ", SUPPORT_MAILTO_HREF)
        self.assertIn("%20", SUPPORT_MAILTO_HREF)
        self.assertIn("%0D%0A", SUPPORT_MAILTO_HREF)
        self.assertNotIn("+", SUPPORT_MAILTO_HREF.split("?", 1)[1])
        self.assertEqual(
            SUPPORT_MAILTO_HREF_HTML,
            SUPPORT_MAILTO_HREF.replace("&", "&amp;"),
        )

    def assert_diagnostic_mailto(self, href: str, where: str) -> None:
        self.assertEqual(href, SUPPORT_MAILTO_HREF, where)
        self.assertTrue(href.startswith(SUPPORT_ADDR + "?"), where)
        self.assertNotEqual(href, BARE, where)

        path, subject, body = decode_mailto(href)
        self.assertEqual(path, SUPPORT_EMAIL, where)
        self.assertEqual(subject, SUPPORT_MAIL_SUBJECT, where)
        self.assertEqual(body, SUPPORT_MAIL_BODY, where)

        for snippet in REQUIRED_BODY_SNIPPETS:
            self.assertIn(snippet, body, f"{where}: missing {snippet!r}")

        lowered = f"{subject}\n{body}".lower()
        for banned in BANNED_COPY:
            self.assertNotIn(banned.lower(), lowered, f"{where}: banned {banned!r}")
        self.assertNotRegex(lowered, r"\bseats?\b", where)
        self.assertIn("Free", body, where)
        self.assertNotIn("Community", body, where)

        recoded = (
            f"{SUPPORT_ADDR}?subject={quote(subject, safe='')}"
            f"&body={quote(body, safe='')}"
        )
        self.assertEqual(href, recoded, where)
        self.assertEqual(unquote(quote(body, safe="")), body, where)

    def test_support_page_cta_is_encoded_diagnostic_mailto(self) -> None:
        text = (ROOT / "docsrc" / "support.md").read_text(encoding="utf-8")
        self.assertIn(f"]({SUPPORT_MAILTO_HREF})", text)
        match = re.search(
            r"\[support@yeetngreet\.app\]\((mailto:support@yeetngreet\.app[^)]*)\)",
            text,
        )
        self.assertIsNotNone(match, "support.md primary CTA")
        self.assert_diagnostic_mailto(match.group(1), "docsrc/support.md")

        built = parse_html((ROOT / "docs" / "support" / "index.html").read_text(encoding="utf-8"))
        article_hrefs = support_hrefs(built.body_hrefs)
        self.assertEqual(len(article_hrefs), 1, "docs/support CTA count")
        self.assert_diagnostic_mailto(article_hrefs[0], "docs/support/index.html CTA")

    def test_support_page_include_list_matches_template(self) -> None:
        text = (ROOT / "docsrc" / "support.md").read_text(encoding="utf-8")
        section = text.split("## What to include in your email", 1)[1]
        section = section.split("## ", 1)[0]
        for snippet in (
            "YeetnGreet version",
            "Help > About",
            "Windows version",
            "Free, Starter, Growth, Business, Scale, Large, or Enterprise",
            "Microsoft 365 tenant domain",
            "Onboarding, Offboarding, License Report, or Activation",
            "What you did, what you expected, and the exact error or screenshot",
            r"Documents\YeetnGreet",
            "Never send passwords, tokens, client secrets, or full mailbox contents.",
        ):
            self.assertIn(snippet, section, snippet)
        self.assertNotRegex(section.lower(), r"\bseats?\b")
        self.assertNotIn("Community", section)

    def test_marketing_support_footers_use_diagnostic_mailto(self) -> None:
        for name in MARKETING_SUPPORT_FOOTERS:
            source = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn(f'href="{SUPPORT_MAILTO_HREF_HTML}"', source, name)
            page = parse_html(source)
            footer_support = support_hrefs(page.footer_hrefs)
            self.assertEqual(len(footer_support), 1, name)
            self.assert_diagnostic_mailto(footer_support[0], f"{name} footer")

    def test_docs_footers_use_diagnostic_mailto(self) -> None:
        docs_pages = sorted((ROOT / "docs").rglob("*.html"))
        self.assertGreater(len(docs_pages), 5)
        checked = 0
        for path in docs_pages:
            page = parse_html(path.read_text(encoding="utf-8"))
            footer_support = support_hrefs(page.footer_hrefs)
            if not footer_support:
                continue
            self.assertEqual(len(footer_support), 1, str(path.relative_to(ROOT)))
            self.assert_diagnostic_mailto(
                footer_support[0],
                f"{path.relative_to(ROOT)} footer",
            )
            checked += 1
        self.assertGreaterEqual(checked, 20)

        override = (ROOT / "overrides" / "partials" / "footer.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{SUPPORT_MAILTO_HREF_HTML}"', override)
        match = re.search(r'href="(mailto:support@yeetngreet\.app[^"]*)"', override)
        self.assertIsNotNone(match, "overrides/partials/footer.html")
        href = match.group(1).replace("&amp;", "&")
        self.assert_diagnostic_mailto(href, "overrides/partials/footer.html")

    def test_purpose_specific_and_pricing_links_stay_bare(self) -> None:
        pricing = parse_html((ROOT / "pricing.html").read_text(encoding="utf-8"))
        self.assertEqual(support_hrefs(pricing.footer_hrefs), [BARE])
        self.assertEqual(support_hrefs(pricing.body_hrefs), [BARE])

        privacy = parse_html((ROOT / "privacy.html").read_text(encoding="utf-8"))
        self.assertEqual(support_hrefs(privacy.body_hrefs), [BARE, BARE])

        refunds = parse_html((ROOT / "refunds.html").read_text(encoding="utf-8"))
        self.assertEqual(support_hrefs(refunds.body_hrefs), [BARE])

        terms = parse_html((ROOT / "terms.html").read_text(encoding="utf-8"))
        self.assertEqual(support_hrefs(terms.body_hrefs), [BARE])

        licensing = (ROOT / "docsrc" / "pricing-and-licensing.md").read_text(encoding="utf-8")
        self.assertIn(f"]({BARE})", licensing)
        self.assertNotIn(f"]({BARE}?", licensing)

        built_licensing = parse_html(
            (ROOT / "docs" / "pricing-and-licensing" / "index.html").read_text(encoding="utf-8")
        )
        self.assertEqual(support_hrefs(built_licensing.body_hrefs), [BARE])

        for rel, expected in PURPOSE_SPECIFIC_BARE.items():
            text = (ROOT / rel).read_text(encoding="utf-8")
            bare = 0
            start = 0
            while True:
                i = text.find(BARE, start)
                if i < 0:
                    break
                nxt = text[i + len(BARE) : i + len(BARE) + 1]
                if nxt != "?":
                    bare += 1
                start = i + len(BARE)
            self.assertEqual(bare, expected, rel)


if __name__ == "__main__":
    unittest.main()
