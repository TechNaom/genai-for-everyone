<a href="https://github.com/TechNaom"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/brand/logo-dark.svg">
  <img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/brand/logo-light.svg" alt="TechNaom AI R&amp;D Lab" height="44">
</picture></a>

# GenAI for Everyone

[![CI Checks](https://github.com/TechNaom/genai-for-everyone/actions/workflows/ci.yml/badge.svg)](https://github.com/TechNaom/genai-for-everyone/actions/workflows/ci.yml)
[![Sessions on the site](https://img.shields.io/badge/site%20sessions-12%20%2F%2042-2E6BB8)](docs/curriculum/index.html)
[![Live site](https://img.shields.io/badge/live%20site-technaom.github.io-0E7C86)](https://technaom.github.io/genai-for-everyone/)
[![No signup required](https://img.shields.io/badge/signup-not%20required-FFC93C)](https://technaom.github.io/genai-for-everyone/)

Free, job-ready GenAI program for everyone — beginners to working professionals. 7 weeks, 40 live sessions covering LLMs, prompting, RAG, agents, evaluation & safety, and deployment. Includes lesson docs, slide decks, hands-on code, quizzes, exams & interview prep.

<img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/icons/link.svg" width="16" height="16" align="center" alt=""> **Live site:** <https://technaom.github.io/genai-for-everyone/>

<img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/icons/star.svg" width="16" height="16" align="center" alt=""> If this course helps you, star the repo so other learners can find it.

---

## What this is

A volunteer-run, cohort-based program that takes learners — complete beginners and working professionals alike, in the same room — from GenAI fundamentals to job-ready skills:

- Prompt engineering & application design
- Embeddings & Retrieval-Augmented Generation (RAG)
- AI agents & tool use
- Evaluation, safety & responsible AI
- Deployment, cost, and scaling

Every session ships with a **lesson doc**, **slide deck**, **hands-on Python exercise**, and a **quiz**. Every week adds a **written exam** and an **interview-question set**. The program closes with a real-world **capstone project**.

## Program structure

| Week | Theme |
|---|---|
| 1 | Foundations of GenAI & LLMs |
| 2 | Prompt Engineering & Application Design |
| 3 | Working with Data: Embeddings & RAG |
| 4 | Tool Use, Agents & Automation |
| 5 | Evaluation, Safety & Responsible AI |
| 6 | Deployment, Cost, Scaling & MLOps-for-GenAI |
| 7 | Capstone, Real-World Case Studies & Career Prep |

Full session-by-session breakdown: [`docs/curriculum/CURRICULUM_MAP.md`](docs/curriculum/CURRICULUM_MAP.md)

## Website UI

The course also ships as a static site at [`index.html`](index.html) — a visual, styled version of the curriculum, built session by session on top of the underlying Markdown content. Each converted session gets:

- A full lesson page with a persistent sidebar, table of contents, and (where relevant) an in-browser Python playground
- An interactive fill-in-the-blank quiz with instant feedback
- An interview-prep page (strong-answer / red-flag / follow-up breakdowns + a rapid-fire review)
- A guided exercise page and, where the session has an extended challenge, a project page

**Weeks 1–2 (12 of 42 sessions) are live in this template.** The rest of the curriculum already exists as complete Markdown content (see `weeks/`, `codebase/`, `assessments/`) — see [`docs/curriculum/index.html`](docs/curriculum/index.html) for the live, session-by-session build status.

Live at <https://technaom.github.io/genai-for-everyone/> (see the badges at the top of this README).

## Repo structure

```
genai-for-everyone/
├── index.html              → visual learning dashboard / website shell
├── chapters/                → built site pages (lesson/quiz/interview/exercise/project HTML), one folder per converted session
├── docs/
│   ├── curriculum/        → master curriculum map, learning outcomes
│   └── program/            → how to run a cohort, program overview
├── weeks/
│   └── week-01-foundations/
│       └── session-1.1-what-genai-actually-is.md
├── codebase/
│   ├── exercises/          → starter code learners work from
│   ├── solutions/          → reference solutions
│   └── datasets/           → sample data used in exercises
├── assets/
│   └── slides/              → PPTX decks, one per session
├── assessments/
│   ├── quizzes/             → per-session quizzes
│   ├── written-exams/       → per-week exams
│   ├── interview-questions/ → per-week interview prep
│   └── answer-keys/         → answer keys for the above
└── .github/
    └── workflows/           → CI checks (see below)
```

## Getting started (as a learner)

1. Start at [`docs/curriculum/CURRICULUM_MAP.md`](docs/curriculum/CURRICULUM_MAP.md) for the full roadmap.
2. Go week by week — read the lesson doc, review the slides, do the exercise, take the quiz.
3. Most exercises run on free/open tools. Where a paid API is used, a free alternative is always documented alongside it.

## Getting started (running exercises locally)

```bash
git clone https://github.com/TechNaom/genai-for-everyone.git
cd genai-for-everyone
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in any API keys you choose to use (only needed for sessions that call a paid API — noted in that session's doc).

## Maintenance

This repo is solo-maintained and isn't open to external contributions — issues and PRs from outside contributors aren't reviewed. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the maintainer's own workflow notes, including the file-naming convention and the scaffold script used to add new sessions.

## CI

Every push/PR runs automated checks (`.github/workflows/ci.yml`):
- Folder structure & naming convention validation
- Placeholder/leftover-text detection
- Python syntax + lint checks on exercises
- Secret/API-key leak scanning
- PPTX file integrity checks

## License

Code is under the [MIT License](LICENSE). Lessons, slides and other course content are under [CC BY 4.0](LICENSE-CONTENT): free to use for running your own cohort, with credit.

## Follow me

- Website: https://manoharpapasani.pages.dev
- LinkedIn: https://www.linkedin.com/in/manohar-papasani-b89916aa/
- GitHub: https://github.com/TechNaom
