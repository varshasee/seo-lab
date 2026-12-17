"""
agent-readiness: can an AI agent read this SaaS site's prices and find its sign-up?

What it does, for each site in a CSV:
  1. Reads robots.txt and checks which AI agents are allowed to fetch the
     homepage and the pricing page.
  2. Checks for /llms.txt.
  3. Finds the pricing page from the homepage links (falls back to /pricing).
  4. Checks whether prices are in the plain HTML (what a simple agent sees),
     only inside <script> data (needs JavaScript), or not on the page at all.
  5. Looks for JSON-LD structured data with prices (Offer / price).
  6. Looks for a direct sign-up / free-trial link and a demo link on the homepage.

Why: Discovered Labs' study "How AI agents sign up for B2B SaaS" (30 Nov 2026)
found agents read pricing correctly 100% of the time on static HTML vs 43% on
JavaScript-rendered pages, and recommends linking directly to sign-up pages.
This script only does the static side of that: it reads raw HTML like a
simple agent would. It does NOT run JavaScript and does NOT submit any form.

Polite fetching: one request at a time, a pause between requests, a clear
user-agent, and we skip any page our own user-agent is disallowed from.

Run:
  python agent_readiness.py sites/helpdesk.csv --out results/helpdesk
"""

import csv
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

import requests
import typer
from bs4 import BeautifulSoup

# Who we say we are. Site owners can read this in their logs.
USER_AGENT = "seo-lab-agent-readiness/0.1 (+https://github.com/varshasee/seo-lab)"
PAUSE_SECONDS = 2.0  # wait between requests so we never hammer a site
TIMEOUT_SECONDS = 20

# AI agents and crawlers we check robots.txt for. These are the user-agent
# tokens each company documents (OpenAI, Anthropic, Perplexity, Google, Common Crawl).
AI_AGENTS = [
    "GPTBot",           # OpenAI: training crawler
    "OAI-SearchBot",    # OpenAI: ChatGPT search index
    "ChatGPT-User",     # OpenAI: fetches a page when a user asks
    "ClaudeBot",        # Anthropic: training crawler
    "Claude-SearchBot", # Anthropic: search index
    "Claude-User",      # Anthropic: fetches a page when a user asks
    "PerplexityBot",    # Perplexity: search index
    "Perplexity-User",  # Perplexity: fetches a page when a user asks
    "Google-Extended",  # Google: opt-out token for Gemini training
    "CCBot",            # Common Crawl: open dataset many models train on
]

# Words we look for in link text. Lowercase.
PRICING_WORDS = ["pricing", "plans & pricing", "plans and pricing", "prices", "plans"]
SIGNUP_WORDS = [
    "sign up", "signup", "start free trial", "start your free trial", "free trial",
    "try for free", "try free", "try it free", "start for free", "get started free",
    "get started", "create account", "create an account", "start trial",
]
DEMO_WORDS = ["book a demo", "request a demo", "get a demo", "schedule a demo", "see a demo", "demo"]

# A price looks like "$19", "€ 29", "£15.50", "19 €" or "19,99€".
PRICE_RE = re.compile(r"(?:[$€£]\s?\d[\d,.]*)|(?:\d[\d,.]*\s?[€£$])")

app = typer.Typer(add_completion=False)
session = requests.Session()
session.headers.update({"User-Agent": USER_AGENT, "Accept-Language": "en"})


def fetch(url: str) -> requests.Response | None:
    """GET a URL politely. Returns None if the request fails (timeout, DNS, blocked)."""
    time.sleep(PAUSE_SECONDS)
    try:
        resp = session.get(url, timeout=TIMEOUT_SECONDS, allow_redirects=True)
    except requests.RequestException as err:
        print(f"    ! could not fetch {url}: {type(err).__name__}")
        return None
    # If the server doesn't say which text encoding it uses, let requests guess
    # (otherwise "€" can turn into garbage and we'd miss euro prices).
    if "charset" not in resp.headers.get("Content-Type", "").lower():
        resp.encoding = resp.apparent_encoding
    print(f"    {resp.status_code} {url}")
    return resp


def read_robots(origin: str) -> tuple[RobotFileParser | None, int | None]:
    """Download and parse robots.txt. Returns (parser, HTTP status)."""
    resp = fetch(origin + "/robots.txt")
    if resp is None:
        return None, None
    parser = RobotFileParser()
    if resp.status_code == 200:
        parser.parse(resp.text.splitlines())
    else:
        # No robots.txt (e.g. 404) means everything is allowed.
        parser.parse([])
    return parser, resp.status_code


def find_link(soup: BeautifulSoup, base_url: str, words: list[str]) -> str | None:
    """Return the first link whose visible text matches one of `words` (in order of priority)."""
    links = []
    for a in soup.find_all("a", href=True):
        text = " ".join(a.get_text(" ", strip=True).lower().split())
        href = a["href"].strip()
        if not text or href.startswith(("#", "javascript:", "mailto:", "tel:")):
            continue
        links.append((text, urljoin(base_url, href)))
    for word in words:  # earlier words win, so "pricing" beats "plans"
        for text, href in links:
            if text == word or text.startswith(word):
                return href
    return None


def price_check(html: str) -> dict:
    """Are prices in the visible HTML text, only in <script> data, or nowhere?"""
    soup = BeautifulSoup(html, "html.parser")

    # 1. Structured data: JSON-LD blocks that mention a price.
    jsonld_types, jsonld_has_price = set(), False
    for tag in soup.find_all("script", type="application/ld+json"):
        raw = tag.string or ""
        jsonld_has_price |= '"price"' in raw or '"lowPrice"' in raw
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            continue
        items = data if isinstance(data, list) else data.get("@graph", [data])
        for item in items:
            if isinstance(item, dict) and "@type" in item:
                t = item["@type"]
                jsonld_types.update(t if isinstance(t, list) else [t])

    # 2. Prices hidden inside any <script> (JS data, e.g. __NEXT_DATA__).
    script_text = " ".join(s.string or "" for s in soup.find_all("script"))
    prices_in_scripts = len(PRICE_RE.findall(script_text))

    # 3. Visible text: remove scripts/styles, then look for prices.
    for tag in soup(["script", "style", "noscript", "template"]):
        tag.decompose()
    visible = soup.get_text(" ", strip=True)
    visible_prices = PRICE_RE.findall(visible)

    if visible_prices:
        verdict = "static"        # a simple agent can read prices
    elif prices_in_scripts:
        verdict = "js-only"       # prices exist, but only for agents that run JS
    else:
        verdict = "no-prices"     # e.g. "contact sales" only
    return {
        "price_verdict": verdict,
        "visible_price_count": len(visible_prices),
        "price_examples": " ".join(dict.fromkeys(p.strip() for p in visible_prices))[:80],
        "prices_in_scripts": prices_in_scripts,
        "mentions_contact_sales": bool(re.search(r"contact sales|talk to sales", visible, re.I)),
        "jsonld_types": ";".join(sorted(jsonld_types)),
        "jsonld_has_price": jsonld_has_price,
    }


def audit_site(name: str, start_url: str) -> dict:
    """Run every check on one site and return one row of results."""
    print(f"\n== {name} ({start_url})")
    parsed = urlparse(start_url)
    origin = f"{parsed.scheme}://{parsed.netloc}"
    row: dict = {"name": name, "start_url": start_url}

    # --- robots.txt ---
    robots, robots_status = read_robots(origin)
    row["robots_status"] = robots_status
    if robots is None:
        row["error"] = "robots.txt unreachable"
        return row
    if not robots.can_fetch(USER_AGENT, start_url):
        row["error"] = "our user-agent is disallowed by robots.txt; skipped"
        return row

    # --- homepage ---
    home = fetch(start_url)
    row["home_status"] = home.status_code if home is not None else None
    if home is None or home.status_code != 200:
        row["error"] = f"homepage returned {row['home_status']} to a plain HTTP client"
        return row
    home_url = home.url  # after redirects
    soup = BeautifulSoup(home.text, "html.parser")

    # --- sign-up and demo links ---
    signup = find_link(soup, home_url, SIGNUP_WORDS)
    demo = find_link(soup, home_url, DEMO_WORDS)
    row["signup_link"] = signup or ""
    row["demo_link"] = demo or ""

    # --- llms.txt ---
    llms = fetch(origin + "/llms.txt")
    ctype = (llms.headers.get("Content-Type", "") if llms is not None else "").lower()
    row["llms_txt"] = bool(llms is not None and llms.status_code == 200 and "html" not in ctype)

    # --- pricing page ---
    pricing_url = find_link(soup, home_url, PRICING_WORDS) or urljoin(origin, "/pricing")
    row["pricing_url"] = pricing_url

    # --- which AI agents may fetch home + pricing, per robots.txt ---
    blocked = [
        bot for bot in AI_AGENTS
        if not (robots.can_fetch(bot, start_url) and robots.can_fetch(bot, pricing_url))
    ]
    row["ai_agents_allowed"] = f"{len(AI_AGENTS) - len(blocked)}/{len(AI_AGENTS)}"
    row["ai_agents_blocked"] = ";".join(blocked)

    if urlparse(pricing_url).netloc != parsed.netloc:
        row["pricing_status"] = None
        row["error"] = "pricing page is on another host; not fetched"
        return row
    if not robots.can_fetch(USER_AGENT, pricing_url):
        row["error"] = "pricing page disallowed for our user-agent; skipped"
        return row
    pricing = fetch(pricing_url)
    row["pricing_status"] = pricing.status_code if pricing is not None else None
    if pricing is not None and pricing.status_code == 200:
        row.update(price_check(pricing.text))
    else:
        row["error"] = f"pricing page returned {row['pricing_status']}"
    return row


def write_summary(rows: list[dict], path: Path, run_at: str) -> None:
    """Write a short Markdown table people can read on GitHub."""
    lines = [
        f"# Agent-readiness run: {run_at} (UTC)",
        "",
        "Raw HTML only (no JavaScript), fetched with a plain HTTP client. See README for method.",
        "",
        "| Site | Prices in plain HTML? | Example prices | Price JSON-LD | Direct sign-up link | llms.txt | AI agents allowed (robots.txt) |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        if r.get("error") and not r.get("price_verdict"):
            lines.append(f"| {r['name']} | n/a: {r['error']} | | | {'yes' if r.get('signup_link') else '—'} | | {r.get('ai_agents_allowed', '') or ''} |")
            continue
        lines.append(
            f"| {r['name']} | {r['price_verdict']} | {r.get('price_examples', '')} | "
            f"{'yes' if r.get('jsonld_has_price') else 'no'} | {'yes' if r.get('signup_link') else 'no'} | "
            f"{'yes' if r.get('llms_txt') else 'no'} | {r.get('ai_agents_allowed', '')} |"
        )
    path.write_text("\n".join(lines) + "\n")


@app.command()
def main(
    sites_csv: Path = typer.Argument(..., help="CSV with columns: name,start_url"),
    out: Path = typer.Option(Path("results/run"), help="Output path prefix (no extension)"),
):
    """Audit every site in SITES_CSV and write OUT.csv and OUT.md."""
    with open(sites_csv, newline="") as f:
        sites = list(csv.DictReader(f))
    run_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    rows = [{"run_at_utc": run_at, **audit_site(s["name"], s["start_url"])} for s in sites]

    # Every row gets every column (some sites stop early and have fewer).
    columns = list(dict.fromkeys(key for row in rows for key in row))
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out.with_suffix(".csv"), "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    write_summary(rows, out.with_suffix(".md"), run_at)
    print(f"\nSaved {out.with_suffix('.csv')} and {out.with_suffix('.md')}")


if __name__ == "__main__":
    app()
