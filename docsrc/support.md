---
description: 'Email-only support for IT admins running YeetnGreet: contact support@yeetngreet.app
  after checking the docs.'
---

# Support

Need help with YeetnGreet? Start with the docs, then email us. This page is for **IT admins** running the Windows app against Microsoft 365 tenants.

## How to get help

In the Windows app, open **Settings → Support** for the same contact path, a support-bundle export, and a link back to these docs.

![Settings Support page with support@yeetngreet.app, a docs link, Contact support, and Export support bundle](assets/images/settings-support.png){ width="720" }
*Settings → Support opens a draft email and can export a redacted support bundle.*

Email **[support@yeetngreet.app](mailto:support@yeetngreet.app?subject=YeetnGreet%20support%20request&body=Please%20fill%20in%20the%20details%20below.%0D%0A%0D%0AYeetnGreet%20version%20%28Help%20%3E%20About%29%3A%0D%0AWindows%20version%3A%0D%0APlan%20%28Free%2C%20Starter%2C%20Growth%2C%20Business%2C%20Scale%2C%20Large%2C%20or%20Enterprise%29%3A%0D%0AMicrosoft%20365%20tenant%20domain%3A%0D%0AWorkflow%20%28Onboarding%2C%20Offboarding%2C%20License%20Report%2C%20or%20Activation%29%3A%0D%0A%0D%0AWhat%20I%20did%3A%0D%0A%0D%0AWhat%20I%20expected%3A%0D%0A%0D%0AExact%20error%20or%20screenshot%3A%0D%0A%0D%0AOptional%20sanitized%20diagnostic%20log%20from%20Documents%5CYeetnGreet%3A%0D%0ANever%20send%20passwords%2C%20tokens%2C%20client%20secrets%2C%20or%20full%20mailbox%20contents.)**.

That is the public support address. Please do **not** open GitHub Issues for product support — the application repository is private, and Issues are not a customer support channel. YeetnGreet is proprietary software.

## Check the docs first

Many how-tos are already covered here:

| Topic | Docs |
| --- | --- |
| Install and launch | [Install](getting-started/install.md) |
| First tenant sign-in and preview | [First run](getting-started/first-run.md) |
| Offboard / onboard / schedules | [Jobs](jobs/offboard.md) |
| License and unused-license reports | [Reports](reports/overview.md) |
| Switching tenants | [Multi-tenant](tenants/multi-tenant.md) |
| Plans and limits | [Pricing and licensing](pricing-and-licensing.md) |
| What we store | [Privacy](privacy.md) |

If the docs answer it, you save a round-trip — and we can spend support time on the harder cases.

## What to include in your email

The support link above opens a pre-filled message. The more context you send up front, the faster we can help. Please include:

1. **YeetnGreet version** — Help > About
2. **Windows version** — for example Windows 11 23H2, or `winver` output
3. **Plan** — Free, Starter, Growth, Business, Scale, Large, or Enterprise
4. **Microsoft 365 tenant domain** — for example `contoso.com`, not passwords or secrets
5. **Workflow** — Onboarding, Offboarding, License Report, or Activation
6. **What you did, what you expected, and the exact error or screenshot**
7. **Optional sanitized diagnostic log** from `Documents\YeetnGreet`. Never send passwords, tokens, client secrets, or full mailbox contents.

!!! tip "Do not send secrets"
    Do not include passwords, refresh tokens, client secrets, or full mailbox contents. Tenant domain and a short error message are enough for most Graph failures.

## Response expectations

We monitor **support@yeetngreet.app** and reply on **business days**. Timing varies with volume and how much detail is in the initial email — we do not publish a formal SLA here.

Urgent production blockers still go to the same address; put a clear subject line (for example `Offboard blocked — Graph 403`) so we can prioritize.

## Related

- [Install](getting-started/install.md)
- [Pricing and licensing](pricing-and-licensing.md)
- [Homepage](https://yeetngreet.app/)
