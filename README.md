# BridgeCoach Canada: AI Career Coaching for Newcomers

**Your experience counts. BridgeCoach helps Canada see it.** Skilled newcomers often have years of work behind them that Canadian employers can't see. The employers are unfamiliar, the job titles come from overseas, the résumé format doesn't fit, and interview answers undersell the person. BridgeCoach Canada turns that experience into a tailored Canadian résumé, a matching cover letter and practised interview answers. It works in English or French, with explanations in 80+ languages.

**Live product: [www.bridgecoachcanada.com](https://www.bridgecoachcanada.com).** This repository is the public case study. The product's source code is private because BridgeCoach is a commercial service. Here you'll find the dashboards, the code that builds them, and the build statistics they come from.

[![Live product](https://img.shields.io/badge/Live_product-0c565f?style=for-the-badge)](https://www.bridgecoachcanada.com)
[![6 dashboards](https://img.shields.io/badge/6_dashboards-f0a93b?style=for-the-badge)](#dashboards)
[![Python](https://img.shields.io/badge/Python_report_builder-083c42?style=for-the-badge&logo=python&logoColor=white)](#rebuild-the-dashboards)

![BridgeCoach Canada home page](docs/screenshots/home.png)

## At a glance

| | |
|---|---|
| Build period | 26 Nov – 16 Dec 2026: 355 commits in 21 days |
| Code | 30,871 lines of TypeScript and SQL |
| Tests | 373 automated tests; 363 pass in the latest full run |
| Pages | 48 pages, 10 of them for signed-in users |
| Languages | 2,018 English / French interface strings, plus explanations in 80+ languages |
| Business model | Free core coaching; 19 products in Canadian dollars, from CA$2.99 sessions to a CA$39.99/month Pro plan |

## My role

I was the product owner, designer and builder:
- market research and pricing
- the bilingual interface
- the AI prompts and their safety rules
- the fit-score model
- payments, privacy and accessibility
- the testing behind every release

I built it with an AI-assisted workflow: Lovable for hosting and scaffolding, and Claude Code for engineering. Every change was type-checked and tested before release.

## The applicant journey

```mermaid
flowchart LR
  A[1 · Your details<br/>résumé + target posting] --> B[2 · Bridge report<br/>fit score, keywords, bullets]
  B --> C[3 · Résumé<br/>Canadian résumé + cover letter]
  C --> D[4 · Interview<br/>AI recruiter: text, voice, video]
  D --> E[5 · Answer bank]
  E --> F[6 · Interview Day sheet]
  J[Job board<br/>daily Canadian postings] --> B
  T[Free tools<br/>take-home pay, salary check, licensing] -.-> A
```

## Design principles

- **Never invent facts.** Every claim comes from the applicant. Missing details (dates, cities, figures) become fill-in prompts in the document.
  - Regenerating a résumé keeps the applicant's own edits.
- **Transparent scoring.** The fit score follows a written rubric (dashboard 3). Ticking a missing keyword updates the score instantly in the browser, with no extra AI cost.
- **Honest limits.**
  - Career coaching only, with no legal or immigration advice.
  - No job is promised.
  - Practice interviewers are clearly labelled as AI.
- **Built for newcomers.**
  - Bilingual throughout.
  - Gender-neutral examples.
  - Works on phones and installs as an app (PWA).
  - Accessible labels and keyboard focus.

## Architecture

```mermaid
flowchart TB
  UI[Browser / installed app<br/>React · TanStack Router · Tailwind] --> SF[Server functions<br/>TanStack Start · Zod-validated inputs]
  SF --> AI[AI layer<br/>OpenAI models with written grounding rules]
  SF --> DB[(Supabase Postgres<br/>sign-in, saved work, migrations)]
  SF --> PAY[Stripe and PayPal<br/>CAD payments]
  SF --> JOBS[Daily job discovery<br/>signed scheduled calls]
  UI --> DOC[Word and PDF documents<br/>built in the browser, 15 designs]
```

## Dashboards

Six 16:9 pages in [`docs/dashboards/`](docs/dashboards/). They are also bound together in [`bridgecoach_case_study.pdf`](docs/dashboards/bridgecoach_case_study.pdf).

### 1 · Overview
The problem, the headline build numbers and my role.

![Overview](docs/dashboards/P1_overview.png)

### 2 · The applicant journey
The six guided steps, the job board, the free tools and the trust rules.

![Applicant journey](docs/dashboards/P2_applicant_journey.png)

### 3 · How the fit score moves
The rubric, and an illustrative example of the score rising as bullets are applied and keywords confirmed.

![Fit score](docs/dashboards/P3_fit_score.png)

### 4 · Architecture
How the browser, server functions, AI, data, documents and payments fit together.

![Architecture](docs/dashboards/P4_architecture.png)

### 5 · Build velocity and codebase
Commits per day, cumulative commits, lines of code by area, and test status.

![Build and codebase](docs/dashboards/P5_build_and_codebase.png)

### 6 · Business model
The full price list in Canadian dollars, and the pricing choices behind it.

![Business model](docs/dashboards/P6_business_model.png)

## More screens

| Canadian job board | Take-home pay across Canada |
|---|---|
| ![Job board](docs/screenshots/jobs.png) | ![Take-home pay](docs/screenshots/take-home-pay.png) |

![Pricing](docs/screenshots/pricing.png)

## Rebuild the dashboards

```bash
python -m pip install -r requirements.txt
python tools/build_dashboards.py
```

`data/project_stats.json` holds the statistics. To refresh it from a local copy of the private repository:

```bash
python tools/extract_stats.py PATH_TO_PRIVATE_REPO --tests 373 --passed 363
```

The extractor copies counts only: commit dates, lines per folder, test and page counts, bilingual strings and the public price list. It never copies source code, commit messages, secrets or user data.

| File | What it does |
|---|---|
| `tools/extract_stats.py` | Reads build statistics from the private repository |
| `tools/build_dashboards.py` | Draws the six dashboards (PNG at 200 dpi) and the combined PDF |
| `data/project_stats.json` | The statistics behind every number in this README |

## Limits

- **Build statistics only.** These measure the size and pace of the build, not outcomes for applicants. No usage or hiring results are claimed.
- **Five failing tests.** 5 of 373 tests fail in the latest run, in two interface test files with known test-setup issues.
- **The fit-score chart is illustrative.** It uses a made-up example, not a real applicant.
- **Screenshots** are of public pages on 16 December 2026. The product changes often.

---

Designed and built by Osman Zakaria, PMP · © 2026 Osman Zakaria. All rights reserved.

**BridgeCoach Canada** · Website: https://www.bridgecoachcanada.com · Phone: +1 (778) 651-4824 · Email: hello@bridgecoachcanada.com · info@bridgecoachcanada.com
