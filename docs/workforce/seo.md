---
description: "The lazy-carl SEO specialist: six SEO capabilities, an eleven-step operating flow, a Python toolkit for real search data, and an approval-gated SEO backlog."
---

# SEO specialist

`seo-specialist` is the workforce's SEO strategist. It covers technical SEO, keyword research, content SEO, competitor research, backlinks and SEO analytics, works from real data (Search Console, GA4, PageSpeed Insights, a crawler, and Semrush or Ahrefs when you have keys), and keeps a prioritized SEO backlog in the project it works on. It is one agent with six capabilities, not a department: the work shares one data set and one backlog, and the existing developer, writer and performance agents already do the implementation.

Start it with the skill, or ask for it by name:

```text
/project-seo https://example.org grow organic sign-ups for the pricing pages
/project-seo monitor
```

## Architecture

```mermaid
flowchart LR
    CEO[Main session<br/>/project-seo] -->|delegation contract| SEO[seo-specialist]
    SEO -->|runs| CLI[seo.py CLI]
    subgraph TK[Toolkit: skills/project-seo/scripts]
        CLI --> APP[audit.py<br/>application services]
        APP --> DOM[domain.py<br/>Metric, Finding, BacklogItem]
        CLI --> AD[adapters]
        AD --> CR[crawler<br/>BeautifulSoup, Playwright]
        AD --> GO[google<br/>PSI, Search Console, GA4]
        AD --> TP[thirdparty<br/>Semrush, Ahrefs]
        AD --> ST[store<br/>.seo/ JSON files]
    end
    SEO -->|approved items| DEV[frontend-developer<br/>technical-writer]
    DEV --> REV[code-reviewer]
```

The toolkit follows ports and adapters: `domain.py` holds the rules (provenance, priority score, approval transitions) with no I/O, `ports.py` names what the application needs, and each adapter wraps one outside system. Adding a data source means one function in `adapters/` and one sub-command; nothing else changes.

There is no LLM inside the toolkit. The agent is the reasoning layer, and the toolkit returns plain JSON, so it works with whichever model the agent runs on and from any other agent or script.

## Capabilities

| Capability | Covers | Main data |
|---|---|---|
| Technical SEO | crawling, indexing, robots.txt, sitemaps, redirects, canonicals, structured data, Core Web Vitals | `crawl`, `pagespeed`, Search Console |
| Keyword research | discovery, search intent, clustering, opportunities | Search Console queries; Semrush |
| Content SEO | strategy, briefs, on-page optimization, E-E-A-T | crawl, Search Console pages and queries |
| Competitor research | who ranks, content and keyword gaps | Semrush, web search |
| Backlinks | profile, referring domains, ethical link earning | Ahrefs |
| SEO analytics | clicks, impressions, CTR, position, sessions, key events, trends | Search Console, GA4, stored reports |

## Operating flow

1. Receive a website or objective.
2. Understand the business, audience and goals.
3. Collect the available data (`seo.py status`, then each configured source).
4. Technical audit.
5. Keywords and search intent.
6. Competitors.
7. Content and backlink opportunities.
8. Prioritized recommendations in the backlog.
9. Roadmap: now, next, later, each with the metric that will show success.
10. Execute approved items through the owning agents.
11. Monitor and re-prioritize.

The owner approves each backlog item that publishes content, changes a production site, contacts third parties or spends money. The toolkit enforces part of this: an item that needs approval cannot move to `approved`, `in_progress` or `done` without `--approved-by`.

## Data rules

Every metric carries a provenance:

| Provenance | Meaning | Sources |
|---|---|---|
| `measured` | observed from your own site or Google's data about it | crawler, Search Console, GA4, CrUX field data, Lighthouse lab run |
| `estimate` | a third party's model, or a projection | Semrush, Ahrefs, the agent's own forecasts |
| `unavailable` | no data; never filled with a guess | any source without credentials |

The agent never invents keyword volumes, rankings or traffic, gives evidence for every recommendation, and does no black-hat SEO.

## Setup

The toolkit needs Python 3.9 or later. Only `crawl` needs a third-party package.

```bash
cd ~/.claude/skills/project-seo/scripts
python3 -m pip install -r requirements.txt
python3 seo.py status
```

On Windows PowerShell:

```powershell
Set-Location (Join-Path $HOME ".claude\skills\project-seo\scripts")
py -m pip install -r requirements.txt
py seo.py status
```

Optional packages, only for what you use: `playwright` for `crawl --render` (then `python -m playwright install chromium`), and `google-auth` with `requests` for a service-account file.

### Credentials

Put them in a private credentials file, which the toolkit reads on every run, so no shell profile has to change and every terminal and Claude Code session sees them: `~/.config/lazy-carl/seo.env` (on Windows `%USERPROFILE%\.config\lazy-carl\seo.env`), or the path in `SEO_ENV_FILE`. One `KEY=value` per line; only the variables below are read, and a variable already set in the environment wins. The toolkit never prints or stores the values, and `seo.py status` shows whether the file was found.

```bash
mkdir -p ~/.config/lazy-carl
read -rsp "PageSpeed API key: " k && echo
(umask 077; printf 'PAGESPEED_API_KEY=%s\n' "$k" > ~/.config/lazy-carl/seo.env); unset k
```

Restrict each Google API key to the one API it is for (Google Cloud console, Credentials, API restrictions).

| Variable | For |
|---|---|
| `SEO_GOOGLE_ACCESS_TOKEN` | Search Console and GA4 with an OAuth token, for example from `gcloud auth print-access-token` with the right scopes |
| `GOOGLE_APPLICATION_CREDENTIALS` | or a service-account JSON file; add the service account as a user of the Search Console property and the GA4 property |
| `PAGESPEED_API_KEY` | recommended: keyless PageSpeed Insights calls share one daily quota and often answer HTTP 429 |
| `SEMRUSH_API_KEY` | Semrush Analytics API (billed per line) |
| `AHREFS_API_KEY` | Ahrefs API v3 |

## Commands

```bash
python3 seo.py crawl https://example.org/ --max-pages 100
python3 seo.py pagespeed https://example.org/ --strategy mobile
python3 seo.py gsc sc-domain:example.org --start 2026-11-01 --end 2026-11-30 --dimensions query,page
python3 seo.py ga4 123456789 --start 2026-11-01 --end 2026-11-30
python3 seo.py semrush example.org --database us
python3 seo.py ahrefs example.org
python3 seo.py backlog import .seo/reports/20261205-101500-000000-crawl.json
python3 seo.py backlog list
python3 seo.py backlog set 3 approved --approved-by owner
python3 seo.py history
```

Each command prints one JSON document: `command`, `target`, `status` (`ok`, `unavailable` or `error`), `generated_at`, `metrics`, `findings`, `data`, `errors`, and `report` (where it was stored). The exit code is 2 when a source answered with an error after retries, and 0 otherwise.

### What is stored

In the project the agent works on, not in this repository:

```text
.seo/reports/<timestamp>-<command>.json   one result per run
.seo/history.jsonl                        execution history
.seo/backlog.json                         the prioritized SEO backlog
```

The toolkit writes `.seo/.gitignore` on first use: reports and history (which can hold private Search Console and GA4 data) stay out of git, and the backlog is committed so the team can see the work. Edit that file to change it for a project.

## Reliability

- HTTP calls retry three times with exponential backoff on timeouts, HTTP 429 and 5xx, and log each retry to standard error (`-v` for more).
- The crawler obeys robots.txt, stays on the starting host, waits one second between requests by default, and records redirect chains. A page that fails does not stop the crawl.
- Store writes go through a temporary file and a rename, so an interrupted run never leaves a half-written backlog.

## Tests

`tests/test_seo_toolkit.py` covers provenance rules, prioritization, approval transitions, unavailable sources, PageSpeed and Semrush parsing, and a full crawl, audit and backlog import against a local test server. The crawl test is skipped when `beautifulsoup4` is not installed; CI installs it.

```bash
python3 -m unittest tests.test_seo_toolkit -v
```

PageSpeed, Search Console, GA4 and Semrush responses are tested on sample payloads; the Ahrefs adapter is not. None of the adapters has been run against the live APIs in this repository's CI.
