from __future__ import annotations

from urllib.parse import quote

SUPPORT_EMAIL = "support@yeetngreet.app"

SUPPORT_MAIL_SUBJECT = "YeetnGreet support request"

SUPPORT_MAIL_BODY = (
    "Please fill in the details below.\r\n"
    "\r\n"
    "YeetnGreet version (Help > About):\r\n"
    "Windows version:\r\n"
    "Plan (Free, Starter, Growth, Business, Scale, Large, or Enterprise):\r\n"
    "Microsoft 365 tenant domain:\r\n"
    "Workflow (Onboarding, Offboarding, License Report, or Activation):\r\n"
    "\r\n"
    "What I did:\r\n"
    "\r\n"
    "What I expected:\r\n"
    "\r\n"
    "Exact error or screenshot:\r\n"
    "\r\n"
    "Optional sanitized diagnostic log from Documents\\YeetnGreet:\r\n"
    "Never send passwords, tokens, client secrets, or full mailbox contents."
)


def build_support_mailto_href() -> str:
    subject = quote(SUPPORT_MAIL_SUBJECT, safe="")
    body = quote(SUPPORT_MAIL_BODY, safe="")
    return f"mailto:{SUPPORT_EMAIL}?subject={subject}&body={body}"


SUPPORT_MAILTO_HREF = build_support_mailto_href()
SUPPORT_MAILTO_HREF_HTML = SUPPORT_MAILTO_HREF.replace("&", "&amp;")
