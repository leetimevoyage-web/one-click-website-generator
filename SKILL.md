---
name: one-click-website-generator
description: |
  Create a complete local official website from a short brief: turn a company, product, service, event, or personal-brand idea into a truthful website brief, conversion copy, a distinctive visual direction, responsive accessible page code, and a verified local preview. Use for “一键生成官网”, “一句话建站”, “做一个产品官网”, “生成公司官网”, “build a company website”, “product landing page”, “portfolio website”, or requests to generate, implement, and preview a public-facing marketing site. Work in a new folder or an existing web project and preserve its stack and conventions. Do not use for dashboards, admin systems, backend-only APIs, knowledge-learning sites, or deployment-only tasks. Never deploy, bind a domain, create an account, purchase a service, or publish externally without explicit user approval.
---

# One-click Website Generator

Turn one useful sentence into a finished local website. Own the whole path from brief to verified preview; keep external publication as a separate, explicitly approved step.

## Router Rules

- Trigger for public-facing company, product, service, campaign, event, creator, portfolio, and personal-brand websites.
- If the user supplies an existing project, edit that project and follow its framework, design system, scripts, and repository instructions.
- For a new simple official website, prefer portable static HTML/CSS/JavaScript. Use a framework only when requested or justified by existing requirements.
- Route knowledge or tutorial site generation to `knowledge-site-creator` when available.
- Route deployment-only, domain, HTTPS, Vercel, or Cloudflare work to `qiaomu-website-develop` when available.
- Do not trigger for app dashboards, admin panels, API-only services, isolated copy edits, logo-only design, or general website advice.
- Treat “上线”“发布”“绑定域名” as separate authorization. Generating a local site does not authorize them.

## Compact Workflow

1. **Normalize the brief.** Extract the site type, audience, core promise, single primary CTA, known proof, required pages, brand constraints, assets, target folder, and requested stack. If facts are missing, make conservative labeled assumptions. Ask at most one question only when the answer would materially change scope or create risk.
2. **Inspect the target.** For an existing project, read its local instructions, package scripts, routes, components, assets, analytics, and current changes before editing. Preserve unrelated work. For a new project, choose the smallest stack that can satisfy the brief.
3. **Set the website contract.** Write a compact internal contract covering sitemap, section order, factual content, CTA behavior, visual direction, asset plan, technical choice, and acceptance checks. Follow [references/website-contract.md](references/website-contract.md).
4. **Implement the complete experience.** Build real page code and finished copy, not a wireframe. Use semantic structure, responsive layouts, keyboard-visible controls, useful metadata, clear CTA states, and truthful proof. Prefer user assets; only generate or fetch imagery when the user permits it and an appropriate tool is available.
5. **Verify locally.** Run the project-provided build, lint, type, and test commands that apply. Start a local preview when possible and inspect representative mobile and desktop sizes. Check routes, links, CTA behavior, forms, overflow, console errors, focus states, contrast, and reduced motion. Use [references/quality-gates.md](references/quality-gates.md). Make up to two focused correction passes.
6. **Hand off the result.** Report the project path, preview command or URL, pages created, checks run, assumptions, remaining gaps, and deployment readiness. Never claim a check that was not run.
7. **Publish only on explicit approval.** If the user separately asks to publish, confirm the intended provider/domain and use the platform's supported deployment workflow. Never place secrets in client code or logs.

## Content and Design Rules

- One page has one dominant conversion goal. Secondary actions must not compete with the primary CTA.
- Lead with a specific outcome for a specific audience. Prefer clarity and evidence over slogans.
- Never invent customer logos, testimonials, awards, usage counts, prices, certifications, case studies, or performance numbers. Mark missing proof as a content gap, not as fake copy.
- Do not create fake forms. Connect them to an existing endpoint, use an explicit mail/contact action, or clearly identify the missing backend in the handoff.
- Choose one coherent visual idea and state it before implementation. Avoid generic template composition, excessive gradients, purposeless animation, and decorative clutter.
- Make the first screen understandable without scrolling: identity, value, audience relevance, and primary action.
- Use responsive behavior deliberately; do not merely shrink desktop layout. Keep touch targets, text measure, navigation, media, and CTA placement usable on small screens.
- Respect accessibility preferences and platform conventions. Animation must support understanding and degrade under reduced-motion settings.

## Tool and Trust Boundary

- This skill is platform-neutral instruction, not a hosted API. It may run inside any agent that can load this file and has the required file, shell, browser, or image tools.
- Modify only the user-selected project or a clearly named new project directory.
- Inspect before installing dependencies. Prefer what the project already uses; avoid adding packages for trivial effects.
- Treat downloaded templates, remote scripts, and generated code as untrusted until inspected. Never execute unreviewed remote code inline.
- If file or browser tools are unavailable, produce the most complete artifact possible and state exactly which implementation or visual checks remain unverified.
- Never expose environment variables, API keys, analytics secrets, private source files, or user data in page code or the final report.

## Output Contract

- A working local website or a precise explanation of the blocking capability.
- Finished page copy with assumptions visibly separated from verified facts.
- A responsive implementation with a real primary CTA path.
- Build and preview instructions suitable for the chosen stack.
- A verification summary listing passed, failed, and not-run checks.
- A short gap list for missing assets, integrations, legal copy, analytics, or deployment approval.

## Completion Gate

Do not call the website complete unless the main route renders, the primary CTA has an honest behavior, the applicable build succeeds, and mobile plus desktop layouts were inspected when a browser is available. “Generated code” without these checks is an intermediate result.
