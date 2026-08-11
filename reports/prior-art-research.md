# Prior-art Research

Research date: 2026-08-11

## Scope and evidence

- Discovery used the `qiaomu-meta-skill` dual-catalog research runner with the queries `one click website generator`, `landing page builder deploy`, and `company website generation`.
- The strict discovery run completed across skills.sh and SkillsMP and returned 66 deduplicated candidate families.
- Full source was inspected for the shortlisted mechanisms below. Catalog popularity is discovery evidence only, not proof of output quality.

## Candidates studied

### `kostja94/marketing-skills@landing-page-generator`

- Why shortlisted: direct conversion-page generator with a clear page narrative.
- Observed catalog evidence: 1.3K skills.sh installs at review time.
- Keep: start from goal, traffic source, and audience; use a narrative that earns attention, trust, understanding, objection removal, and action; keep one dominant CTA.
- Adapt: expand from a landing-page plan into implementation plus local verification, while allowing broader official-site types.
- Reject: its explicit non-homepage boundary and plan-only completion are too narrow for this user's “one-click official website” job.

### `leonxlnx/taste-skill@design-taste-frontend`

- Why shortlisted: mature frontend design constraints and practical anti-template discipline.
- Keep: infer a brief, state a one-line design read, control visual variance/motion/density, and perform responsive/accessibility/performance preflight.
- Adapt: compress a very large design rule set into a small website contract and quality gates so it remains usable across stacks.
- Reject: copying the full stylistic rulebook would dominate the website workflow and consume unnecessary context.

### `joeseesun/qiaomu-website-develop`

- Why shortlisted: complementary local-project deployment, HTTPS, provider, and domain workflow.
- Keep: inspect readiness, run the build before deployment, verify the resulting URL, and keep provider/domain steps explicit.
- Adapt: make deployment an optional downstream adapter rather than part of default generation.
- Reject: automatic publication is outside the user's current request and would cross an external-state boundary.

### `anygenio/anygen-skills@anygen-website`

- Why shortlisted: direct “website generation” neighbor and useful boundary comparison.
- Observed catalog evidence: 147 skills.sh installs at review time.
- Keep: the user-facing goal of turning a brief into a website.
- Reject: it delegates execution to AnyGen's hosted service and requires `ANYGEN_API_KEY`; that conflicts with the user's self-hosted, no-required-upload goal and provides too little local implementation guidance to adapt safely.

## Synthesis ledger

- **Keep:** brief normalization, single CTA, truthful conversion narrative, design contract, responsive and accessible preflight, build-before-publish, URL verification.
- **Adapt:** unify planning, copy, design, code, build, and browser verification in one platform-neutral local workflow; use optional adapters for specialized deployment or knowledge-site work.
- **Reject:** hosted-generator dependency, automatic deployment, fake proof, plan-only completion, framework-by-default, and wholesale copying of a large design manifesto.
- **Invent:** an explicit truth ledger, honest CTA behavior gate, local-first static default, `pass/fail/not run` verification report, and a publication authorization boundary.

## Evidence limits

- Candidate mechanisms were source-reviewed; this is concrete design evidence.
- The new package's validation and trigger behavior are recorded separately in generated reports.
- Comparative website-output quality, conversion lift, and human preference remain `missing evidence` until real tasks and controlled reviews are run.
