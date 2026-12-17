# agent-readiness

**Status:** v0.1 built, first real run pending

Can a simple AI agent read a SaaS company's prices and find its sign-up page, using only the raw HTML?

## The problem
AI agents (ChatGPT, Claude, Perplexity and coding/computer-use agents) increasingly visit SaaS sites for buyers: "compare pricing", "start a trial for me". Discovered Labs' study [How AI agents sign up for B2B SaaS](https://discoveredlabs.com/research/how-ai-agents-sign-up-for-b2b-saas) (30 Nov 2026, 1,143 runs) found agents read pricing correctly **100% of the time on static HTML vs 43% on JavaScript-rendered pages**, and recommends linking directly to sign-up pages.

This tool checks the static side of that, for a list of real sites, in one command.

## What it checks (per site)
| Check | How |
|---|---|
| AI agents allowed | Reads `robots.txt` and asks, for 10 AI user-agents (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, CCBot), "may you fetch the homepage and the pricing page?" |
| `llms.txt` | Does `/llms.txt` return 200 and plain text (not an HTML page)? |
| Pricing page | Finds the "Pricing" link on the homepage (falls back to `/pricing`). |
| Prices in plain HTML | Strips `<script>`/`<style>`, then looks for prices like `$19`, `€29`, `£15`. **static** = visible in HTML; **js-only** = prices only inside `<script>` data; **no-prices** = none found (often "contact sales"). |
| Price structured data | JSON-LD on the pricing page that contains `price` / `lowPrice`. |
| Direct sign-up link | A homepage link whose text is "Sign up", "Start free trial", "Get started", etc. Also records a demo link. |

## Limits (read before quoting results)
- It **does not run JavaScript** and **never submits a form**. "static" means a no-JS agent can see a price; it does not check the price is correct.
- A site that blocks plain HTTP clients (403) is reported as such; a browser-based agent might still get in.
- Link matching is by English link text, so a sign-up button with unusual wording can be missed. Spot-check by hand.
- One run is one snapshot. Sites change.

## How to run
Needs Python 3.10+ (`python3 --version`).

```bash
cd agent-readiness
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 agent_readiness.py sites/helpdesk.csv --out results/helpdesk-YYYY-MM-DD
```

Input is a CSV with `name,start_url` ([sites/helpdesk.csv](sites/helpdesk.csv)). Output is a CSV with every field plus a Markdown summary table.

Polite by design: one request at a time, 2 seconds apart, user-agent `seo-lab-agent-readiness/0.1 (+https://github.com/varshasee/seo-lab)`, and any page our user-agent is disallowed from is skipped. About 5 requests per site.

## Sample output
_Pending: from a real run only._

## What I learned
_To be added after the first run._
