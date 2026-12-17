# Curriculum: web fundamentals → SEO → AEO/GEO → building with AI

**Depth tiers**
- **CORE:** you can do it alone, explain it on a call, and show a GitHub artefact.
- **WORKING:** done once, end to end.
- **AWARE:** you can explain it and spot it.

**How each topic runs:** pass the quiz at 4/5, then tick it in the tracker's Learning Checklist.

**Sources first:**
- MDN Web Docs (developer.mozilla.org/en-US/docs/Learn)
- web.dev/learn
- Google Search Central (developers.google.com/search/docs)
- GitHub Docs and GitHub Skills (skills.github.com)
- LearningSEO.io (Aleyda Solis's free roadmap)
- the Discovered Labs research library

---

## Module W: web fundamentals refresher (Days 1–3) · CORE
Everything later depends on this. It's the "absolute basics" checklist.

**W1: how the web works (Day 1)**
- [ ] Client vs server; what a browser does when you type a URL.
- [ ] Domain names, DNS, IP addresses; registrar vs host.
- [ ] HTTP vs HTTPS; request and response; status codes (200, 301, 302, 404, 410, 500, 503).
- [ ] What a URL is made of: protocol, subdomain, domain, path, query string, fragment.
- [ ] Static vs dynamic sites; what a CMS is (WordPress, Webflow).
- **Read:** MDN → "How the web works", "What is a domain name?", "What is a web server?", "HTTP overview".
- **Do:** open Chrome DevTools (Cmd+Option+I) → Network tab, load a site, and find its status codes and redirects.

**W2: what a page is made of (Day 2)**
- [ ] HTML: structure, headings (h1–h6), links, images and alt text, the `<head>` (title, meta description, canonical, robots meta).
- [ ] CSS in one sentence; JavaScript in one sentence.
- [ ] Client-side rendering vs server-side vs static HTML, and why it matters to search engines and AI agents (Discovered measured 43% pricing accuracy on JS-rendered pages vs 100% on static HTML).
- [ ] robots.txt, sitemap.xml, llms.txt: what each one is.
- **Read:** MDN → "HTML basics", "What's in the head?"; web.dev/learn/html (first 5 chapters).
- **Do:** View Source on 3 pages and find the title, meta description, canonical and h1 in each.

**W3: your toolkit (Day 3)**
- [ ] The Mac Terminal: `pwd`, `ls`, `cd`, `mkdir`, `cat`, `open .`
- [ ] Git: repo, commit, branch, push, pull; what GitHub adds.
- [ ] Markdown basics (README files).
- [ ] Hosting a static site on GitHub Pages.
- [ ] Python in one hour: variables, lists, dicts, loops, functions, `pip install`, running a `.py` file.
- **Read:** GitHub Skills → "Introduction to GitHub"; GitHub Docs → "Quickstart for GitHub Pages"; MIT "Missing Semester" lecture 1 (the shell).
- **Do:** your site is live at https://varshasee.github.io (built with Claude Code).

## Module 0: SEO foundations (Days 4–5) · CORE
- [ ] Crawl → render → index → rank (Google Search Central, "How Search works").
- [ ] On-page: titles, headings, internal links, URLs, metadata; search intent; E-E-A-T.
- [ ] Google Search Console: properties, verification, the Performance report (clicks, impressions, CTR, position), the Pages report, sitemaps, URL Inspection.
- [ ] Bing Webmaster Tools (import from Search Console; IndexNow). GA4 basics.
- **Read:** Google's "SEO Starter Guide"; the Search Console help on adding a property.
- **Do:** verify your site in Search Console, submit the sitemap, import into Bing Webmaster Tools, add GA4.

## Module 1: how AI answer engines pick sources (Days 6–9) · CORE
- [ ] Retrieval-augmented answers; query fan-out (one prompt becomes many hidden searches).
- [ ] How ChatGPT, Perplexity, Claude, Gemini and Google AI Overviews choose and cite sources.
- [ ] Brand recall from training data vs live retrieval.
- [ ] Third-party sources: Reddit, review sites (G2, Capterra), listicles, YouTube. The Tally case: a tracking tool found Tally's own site was about a quarter of the sources AI used about Tally; the rest was other people's content.
- [ ] Measuring it: buyer-prompt sets, citation share, share of voice, sentiment.
- **Read:** all six Discovered studies.
- **Do:** a 20-prompt buyer set × 3 engines → CSV of brands and URLs → a one-page audit (`ai-citation-audit/`).

## Module 2: entities and semantic SEO (Days 10–11) · CORE
- [ ] Entities vs keywords; the Knowledge Graph; schema.org (Organization, Person, Product, Article, FAQ, sameAs); Wikidata; topical maps; disambiguating a brand that shares a name.
- **Read:** Google Search Central's structured data introduction; schema.org/docs/gs.html.
- **Do:** add Person schema plus sameAs links to your site, and run an entity-consistency check on one SaaS (`entity-audit/`).

## Module 3: keyword and opportunity research (Days 12–13) · CORE / WORKING
- [ ] Why real queries show "0 volume"; mining autocomplete, People Also Ask, Reddit and reviews; Google Trends for emerging terms.
- [ ] Micro-niche scoring (demand × competition × money).
- [ ] AWARE: exact-match domains, and why they mostly stopped working on their own.
- **Do:** `keyword-miner/` (autocomplete and People Also Ask suggestions → clusters).

## Module 4: technical SEO (Days 14–17) · CORE / WORKING
- [ ] robots.txt, sitemaps, canonicals, redirects, JS rendering, Core Web Vitals.
- [ ] AI crawlers: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, Google-Extended. Know which crawl for training and which fetch for search.
- [ ] Server log analysis; automated content audits; contextual internal linking.
- **Tools:** Screaming Frog (free up to 500 URLs), PageSpeed Insights, Search Console.
- **Do:** `content-auditor/`, `internal-linker/`, `log-analyzer/` (public sample logs if your host gives you none).

## Module 5: agent-readiness (Day 18) · CORE (Discovered-specific)
- [ ] OPERABLE; the agent sign-up study; static vs JS pricing; required fields up front.
- **Do:** test 5 EU SaaS sign-up flows with an agent plus the Agentic Browsing Checker (`agent-readiness/`).

## Module 6: programmatic SEO with your own data (Days 19–21) · WORKING
- [ ] Templates × datasets; data you own beats scraped data; Google's "scaled content abuse" policy; indexing control.
- **Do:** 30–50 pages on your site generated from a dataset you collected (`pseo-lab/`).

## Module 7: controlled SEO experiments (Days 22–23, running through Day 30) · CORE
- [ ] Hypothesis, control vs variant, check at 14 and 28 days, signal vs noise.
- [ ] Search Console's Performance report (including its AI-features breakdown, if your property shows one) as evidence.
- **Do:** pre-register 2 experiments in `experiments/`. Publish your Discovered replication study (Day 23).

## Module 8: off-page and reverse engineering (Days 24–26) · WORKING / AWARE
- [ ] Link quality; anchor text; backlink audits (Ahrefs Webmaster Tools is free for your own verified site).
- [ ] Expired domains: history checks with the Wayback Machine; Google's "expired domain abuse" policy.
- [ ] Publisher networks: shared ownership, templates, analytics IDs.
- [ ] Reverse engineering a site that started ranking recently.
- [ ] AWARE: parasite SEO and Google's "site reputation abuse" policy.
- **Read:** Google Search Central → "Spam policies for Google web search".
- **Do:** one teardown (`teardowns/`).

## Module 9: cross-platform search + affiliate basics (Day 27) · WORKING / AWARE
- [ ] Reddit, YouTube, LinkedIn, G2/Capterra, app stores (your ASO background), Bing, Brave and DuckDuckGo, and how each feeds AI answers.
- [ ] Affiliate models and micro-niche sites. Reality check: a brand-new site rarely earns within 30 days. Treat it as an experiment.
- **Do:** a Reddit-visibility check for one category.

## Module 10: building with AI (Days 28–29, used daily from Day 3) · CORE
- [ ] Calling APIs; context engineering (what goes in the prompt, chunking, caching, keeping token cost down); MCP servers as tools; agentic workflows.
- **Do:** capstone `aeo-agent/`: one command → buyer prompts → answers → citations → scored report. Record a Loom demo.

---

## The topic list from your saved post, mapped to modules
| Topic | Module | Tier |
|---|---|---|
| Exact-match domain research | M3 | Aware |
| Parasite SEO | M8 | Aware |
| Cross-platform SEO beyond Google | M9 | Working |
| Expired domain research, backlink auditing | M8 | Working / Aware |
| Reverse-engineering publisher networks and newly ranking sites | M8 | Working |
| Untapped micro-niches; zero-volume and emerging keywords | M3 | Core / Working |
| Programmatic SEO with proprietary datasets | M6 | Working |
| Controlled SEO experiments | M7 | Core |
| Query fan-out and AI citation analysis | M1 | Core |
| Entity disambiguation and semantic SEO | M2 | Core |
| Googlebot and AI-crawler log analysis | M4 | Working |
| Automated content audits; contextual internal linking | M4 | Core |
| Custom SEO tools with APIs | M10 | Core |
| Context engineering and token optimisation | M10 | Core |
| MCP and agentic SEO workflows | M10 | Core |
| Third-party sources that influence AI recommendations | M1 | Core |

## Career map
- **Entry level:** SEO Content Editor; SEO/AEO Analyst.
- **Mid level:** SEO Strategist; Client Growth/Account Strategist; Technical SEO.
- **Senior:** Head of Organic; SEO/AEO Lead; growth engineer; your own agency.
- **Adjacent:** AI-search researcher; content engineer; growth PM.
- **Your edge:** product thinking, plus built tools, plus fintech and consent-data knowledge.
