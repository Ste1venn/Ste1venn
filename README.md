# Javen Shi · 师景文

**AI-native growth & decision data.** I turn messy operational signal into numbers a business can defend, then build the system that keeps them true.

Marketing major at China University of Mining and Technology (2028). Currently building the talent data and growth analytics platform behind SP1 / N1 — metric definitions, identity resolution, evaluation harnesses, and the audit gates that decide whether a dashboard is allowed to ship.

---

## What I actually do

- **Metric systems that hold up.** Define denominators, ownership boundaries, and change history so a number means the same thing to the analyst, the operator, and the person signing off. Then document it as spec — not as a comment in code.
- **Pipelines, not spreadsheets.** Multi-source sync into Postgres, scheduled recompute, encrypted snapshots, and a release gate of independent audit passes plus regression tests. If an audit fails, the dashboard does not ship.
- **Evaluation with a denominator.** Offline blind tests on held-out samples, per-case diffs, and explicit statements of what the evidence does *and does not* support. I would rather report "not yet measured" than a number I cannot reproduce.
- **Agent orchestration as a working method.** Multiple specialised agents plus coding workers in parallel, while I own the goal, the metric definitions, and the acceptance bar. One person, a small fleet, real deliverables.

---

## Selected public work

| Project | What it is | Stack |
|---|---|---|
| **[Javen-s-Web](https://ste1venn.github.io/Javen-s-Web/)** · [src](https://github.com/Ste1venn/Javen-s-Web) | Personal site and case notes. Content edited through a CMS, validated by CI before publish — bad fields fail the build instead of shipping a broken page. | Astro · Actions · Pages CMS |
| **[StatPick](https://ste1venn.github.io/statpick/)** · [src](https://github.com/Ste1venn/statpick) | Statistics as method selection, not trivia: 108 four-part problems (choose method / check assumptions / compute / state the business conclusion), 58 method cards, 3 decision trees, spaced review and calibration scoring. | HTML · JS |
| **[Personal_Web](https://github.com/Ste1venn/Personal_Web)** | Portfolio with a local RAG assistant — retrieval over personal knowledge base, no external vector service. | React · FastAPI · LlamaIndex · DeepSeek |
| **[WX_HTML](https://github.com/Ste1venn/WX_HTML)** | Rendering HTML reports inside WeChat: cloud function writes to static hosting, `web-view` renders it, with the ICP-filing constraint documented as the real launch blocker. | WeChat CloudBase |
| **[iBeauty](https://github.com/Ste1venn/iBeauty)** | Document normalisation prototype: font, spacing, and paragraph rules applied at scale, DOCX export. | TypeScript |
| **[christmas](https://github.com/Ste1venn/christmas)** | Interactive 3D scene: particle foliage, instanced ornaments, chaos→formed state machine, post-processing. Built to test how far a prompt-driven build can go. | React 19 · R3F · Three.js |

Private systems (talent data platform, growth dashboards, sourcing de-duplication, AI screening evaluation) stay private; the descriptions above are the parts that can be shown.

---

## How I work

- **Write the definition before the query.** Most "wrong numbers" are undefined numbers.
- **Make it auditable.** Every published figure traces back to a detail row, and every definition change is dated.
- **Kill your own metric.** I have more value from retiring a target I could not verify than from hitting it.
- **Ship with a gate.** Tests and independent audits decide release, not confidence.

---

## Toolbox

`SQL` · `Python` · `Feishu / Lark Base` · `PostgreSQL` · `Excel` · `Git / GitHub Actions` · `Astro` · `React` · `FastAPI` · agent orchestration (Orca, Codex, OMP)

**Languages:** Chinese (native) · English (CET-6)

---

<sub>Open to growth operations, creator/partner operations, and growth-analytics internships where the work includes talking to real people, not only dashboards.</sub>
