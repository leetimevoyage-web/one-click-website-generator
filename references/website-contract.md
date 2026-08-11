# Website Generation Contract

Create this compact contract mentally or in working notes before editing. Do not burden the user with a long questionnaire when safe assumptions are possible.

## Required fields

1. **Website job** — What business or communication outcome should the site produce?
2. **Audience** — Who needs to understand and trust it?
3. **Offer** — What is being offered and what concrete outcome does it enable?
4. **Primary CTA** — One dominant next action and its real destination or behavior.
5. **Proof ledger** — Separate verified facts/assets from assumptions and missing proof.
6. **Page model** — Single page or sitemap, with the role of every route.
7. **Section model** — Recommended default: hero, proof, problem, solution, key benefits, how it works, objections/FAQ, final CTA, footer. Change this when the offer needs a different narrative.
8. **Design read** — One sentence defining visual character, then set three qualitative dials: visual variance, motion intensity, and information density (`low`, `medium`, or `high`).
9. **Asset plan** — Reuse supplied logo, photos, illustration, screenshots, and fonts first. List anything missing.
10. **Technical choice** — Existing stack, or the smallest new stack that meets navigation, content, interaction, localization, and hosting requirements.
11. **Acceptance checks** — Build, routes, CTA, responsive sizes, accessibility basics, metadata, and browser console.

## Truthful-copy protocol

- Label each substantive claim as verified, user-provided, safe synthesis, or placeholder.
- Safe synthesis may explain benefits implied by the product description but must not fabricate measured results.
- Use `[需要用户确认：…]` only in planning notes or a clearly marked handoff. Do not leave bracketed drafting artifacts in the public page.
- When pricing, legal terms, addresses, registration numbers, customer proof, or privacy policy are unknown, omit them or use an honest neutral route such as “联系我们”, then list the gap.

## Stack selection

- **Existing project:** keep its framework and component conventions unless they block the request.
- **Simple new brochure/official site:** static HTML/CSS/JavaScript is the portability default.
- **Multiple routes or reusable content-heavy pages:** a locally supported framework is reasonable.
- **Authentication, database, payments, CMS, or submission backend:** treat as expanded product scope. Implement only when requested and the necessary services/credentials are authorized.

## Suggested handoff shape

```text
Result: local site ready / partially ready / blocked
Path: <absolute project path>
Preview: <command or local URL>
Pages: <routes>
Primary CTA: <behavior>
Verified: <checks actually run>
Assumptions: <short list>
Gaps: <assets, backend, legal, analytics, deployment>
```
