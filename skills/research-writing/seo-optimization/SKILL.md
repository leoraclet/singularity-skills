---
name: seo-optimization
description: Making web pages discoverable and rankable — technical SEO (crawlability, indexability, Core Web Vitals), on-page content and E-E-A-T, structured data, internal linking, and generative-engine optimization for AI answers (Google AI Overviews, ChatGPT, Perplexity). Use when auditing or improving a site's search ranking, writing content meant to rank, adding schema markup, fixing indexing or page-speed problems, or optimizing for AI-answer citations. Mots-clés FR — référencement naturel, référencement SEO, positionnement Google, optimiser un site, balises, données structurées, maillage interne, vitesse de chargement, indexation, mots-clés, rédaction web, moteurs de recherche.
license: MIT
---

# SEO Optimization

Rank = the page is crawlable, indexable, relevant, trustworthy, and fast, for a query with real
demand. Fix in that order; a brilliant page that can't be crawled ranks nowhere.

## 1. Can search engines use the page? (technical)

- **Crawlable**: not blocked by `robots.txt`; reachable by internal links (not only JS
  navigation); no crawl traps (infinite params, faceted URLs). Check `robots.txt` and server
  logs / Search Console crawl stats.
- **Indexable**: no unintended `noindex`, correct `rel=canonical` (self-referential by default;
  points to the version you want ranked), one canonical per cluster of duplicates, `sitemap.xml`
  lists canonical URLs only. Confirm with Search Console's URL Inspection, not assumption.
- **Rendered**: content must exist in the rendered DOM. Client-only rendering delays or loses
  indexing; prefer SSR/SSG/prerendering for primary content. Test with the URL Inspection
  "view rendered HTML".
- **One URL per page**: consistent trailing slash, case, protocol (HTTPS), www vs non-www;
  301-redirect the rest. `hreflang` for localized variants (reciprocal; add `x-default` for
  the fallback page).
- `robots.txt` blocks crawling, not indexing: a disallowed URL can still be indexed from links.
  To keep a page out, allow crawling and serve `noindex` (meta or `X-Robots-Tag`).
- Bing, Yandex, and others accept IndexNow pings for changed URLs; Google does not use it.

## 2. Core Web Vitals (speed/stability)

"Good" thresholds (75th percentile, field data): **LCP ≤ 2.5 s**, **INP ≤ 200 ms** (INP
replaced FID in March 2024), **CLS ≤ 0.1**. Use field data (CrUX/Search Console), not just
Lighthouse lab scores. Common fixes: LCP → optimize the largest image (modern format, correct
size, `fetchpriority=high`, no lazy-load on it) and reduce server TTFB; INP → cut long main-thread
tasks, break up JS, defer third-party scripts; CLS → set width/height on media, reserve space
for ads/embeds, avoid late-injected content. See `performance-optimization` for method.

## 3. Relevance and content

- Match **search intent** (informational / navigational / transactional / commercial): look at
  what already ranks for the query; a listicle won't outrank a calculator the user actually wants.
- One primary keyword/topic per page; cover the subtopics the top results and "People Also Ask"
  cover. Target topics with real demand (keyword data) and achievable difficulty.
- Put the answer near the top; descriptive `<title>` (≤ ~60 chars, keyword near front) and
  `<h1>`; logical heading hierarchy; descriptive meta description (for CTR, not ranking).
  Google rewrites titles that are vague, stuffed, or don't match the `<h1>`; keep them aligned.
- **E-E-A-T** (Experience, Expertise, Authoritativeness, Trust): author bylines with
  credentials, citations to primary sources, original data/images/experience, accurate and
  updated content, clear contact/about. Critical for "Your Money or Your Life" topics
  (health, finance, legal).
- Avoid thin, duplicated, or mass-generated pages. Helpfulness is assessed by Google's core
  ranking systems (the separate "helpful content system" was folded in during 2024), so such
  pages drag on the whole site. AI-assisted content is allowed; mass-producing low-value pages
  by any means is the *scaled content abuse* spam policy.

## 4. Structured data

Add Schema.org JSON-LD matching the page, choosing types from Google's current search gallery
(e.g. Article, Product with Offer and Review, LocalBusiness, BreadcrumbList, Organization,
Event, Recipe, Video, Discussion forum, Profile page). Mark up only content visible on the page.
Validate with the Rich Results Test and Schema.org validator. Eligibility ≠ guarantee of rich
results.

Google retires rich results often: HowTo is gone, FAQ rich results stopped showing in May 2026,
and several niche types were dropped in 2025. Check the gallery before promising a rich
result; never sell FAQ or HowTo markup as a ranking or display win. Retired markup does not
hurt and may still help machines read the page; leaving it in place is fine.

## 5. Links

Internal: link from high-authority pages to important ones; descriptive anchor text; keep
important pages within a few clicks of home; fix broken links and redirect chains. External:
earn links with genuinely citeworthy content; `rel="sponsored"`/`"ugc"`/`"nofollow"` where
required. Don't buy links (manual-action risk).

## 6. Generative Engine Optimization (AI answers)

Google states there are no extra requirements, special schema, or AI-specific files (such as
`llms.txt`) for AI Overviews or AI Mode: the page must be indexed and snippet-eligible, and
normal SEO applies. Don't sell "GEO hacks". What helps across Google, ChatGPT, Perplexity, and
Claude: answer directly and early in plain language; question-style headings; extractable facts
(definitions, steps, comparisons, tables); cited sources; current information; unique data or
experience the model can't get elsewhere.

Bot controls in `robots.txt` (set per the site's policy, one token at a time):

| Goal | Token |
|---|---|
| Google Search incl. AI Overviews / AI Mode | `Googlebot` only. Limit what is quoted with `nosnippet`, `data-nosnippet`, `max-snippet`; `noindex` to drop the page |
| Gemini training and grounding outside Search | `Google-Extended` (does **not** affect Search or AI Overviews) |
| OpenAI | `GPTBot` training · `OAI-SearchBot` ChatGPT search results · `ChatGPT-User` user-triggered fetches |
| Anthropic | `ClaudeBot` training · `Claude-SearchBot` search quality · `Claude-User` user-triggered fetches · `Claude-Agent` hosted browser acting for a user |
| Perplexity | `PerplexityBot` index · `Perplexity-User` user-triggered fetches |

Blocking a training bot doesn't block that vendor's search bot; blocking a search bot removes
the site from that assistant's citations. User-triggered fetchers may not follow `robots.txt`
(check each vendor's page). Verify with server logs which bots actually arrive.

## Audit output

Group findings: **blocking** (not indexable, blocked, noindex, broken canonical) → **high**
(intent mismatch, failing CWV, missing/wrong canonical at scale, thin content) → **medium**
(schema, internal linking, titles) → **low** (nice-to-have). Each: the problem, the affected
URLs/scope, the fix, and how to verify it (which tool). Measure against real data (Search
Console impressions/clicks/position, CrUX), never vanity scores.

## Avoid / red flags

Keyword stuffing · hidden text · cloaking · doorway pages · buying links · scaled low-value
content (AI or not) · site reputation abuse (hosting third-party pages to ride the host's
ranking) · expired-domain abuse · chasing Lighthouse lab scores while field CWV fails · optimizing a
page no one searches for. These range from useless to penalty-inducing.

For the app side of localized sites (locale routing, message catalogs, translation workflow), see `software-internationalization`.

For WordPress SEO plugins, performance and hosting, see `wordpress-cms`.
Wider marketing (positioning, social, paid ads, newsletters, analytics consent and UTMs): see `digital-marketing`.

Google Business Profile, NAP consistency and reviews for local businesses: `local-marketing`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every blocking and high finding has a fix and a verification step (URL Inspection, Rich Results
Test, CrUX/Search Console field data), recommended schema types are in Google's current gallery,
and `robots.txt` bot rules match the stated policy for search vs training bots.
