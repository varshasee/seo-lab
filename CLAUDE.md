# CLAUDE.md: seo-lab

## What this repo is
Varsha's public SEO/AEO/GEO lab for a 30-day sprint (17 Dec 2026 – 15 Jan 2027). Each folder is a small tool or experiment that proves a skill to hiring managers at AI-native SEO agencies (first target: Discovered Labs). Plan: `plan/03_30_DAY_PLAN.md`. Curriculum: `plan/04_CURRICULUM.md`.

## How to work with me
- I'm relearning web basics and coding. **Explain each change in 2–3 plain sentences**, keep code simple and commented, and teach as you go.
- Stack: Python 3 (requests, httpx, beautifulsoup4, pandas, typer). Pin dependencies in `requirements.txt`. Keep dependencies few.
- First session: create `.gitignore` (Python defaults + `.env`) and `.env.example`. Never commit secrets.
- **Small, real commits** with clear messages ("keyword-miner: cluster suggestions by shared words"). No empty or cosmetic commits to fill the graph.
- Every tool's `README.md`: problem, how to run, sample output **from a real run**, what I learned. Update the table in the root README when a tool's status changes.
- Fetching: respect robots.txt, rate-limit, set a clear user-agent, never scrape behind logins, and don't automate consumer AI chat websites (use official APIs or manual runs).
- **Never fabricate data.** Mark any mock data `MOCK`.
- Grey-hat techniques (expired domains, parasite SEO, link networks) are for analysis only. No tooling that spams or deploys them.
- No paid APIs unless I've approved them in chat; see the budget rules in the project.
- Open a pull request for my review; never merge it yourself.

## End of each session
1. Add 5 bullets to `notes/` on what I learned.
2. Suggest the commit/PR message.
3. Draft a one-line X post about what we built, with a real number from the run if there is one.
