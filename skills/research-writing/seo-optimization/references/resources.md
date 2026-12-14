# SEO Optimization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Google Search Central documentation](https://developers.google.com/search/docs) — the primary source for crawling, indexing, canonicals, and ranking guidance
- [Google Search Essentials (spam policies)](https://developers.google.com/search/docs/essentials) — what triggers manual actions and demotion
- [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) — Google's own E-E-A-T and helpful-content self-assessment
- [Search Quality Rater Guidelines (PDF)](https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf) — full E-E-A-T and YMYL definitions
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) — Bing (and Copilot) indexing rules
- [web.dev: Core Web Vitals](https://web.dev/articles/vitals) — LCP, INP, CLS thresholds and fixes
- [Schema.org](https://schema.org/) — structured data vocabulary
- [Google structured data gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) — which types produce rich results (several, like HowTo, were retired)
- [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309) — robots.txt standard
- [sitemaps.org](https://www.sitemaps.org/) — sitemap protocol
- [OpenAI crawlers](https://developers.openai.com/api/docs/bots) / [Anthropic crawlers (ClaudeBot, Claude-User, Claude-SearchBot)](https://support.claude.com/en/articles/8896518) / [Google common crawlers incl. Google-Extended](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) — AI bot user agents for robots.txt policy
- [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies) — scaled content abuse, site reputation abuse, expired domain abuse definitions
- [Google: simplifying the search results page (2025)](https://developers.google.com/search/blog/2025/06/simplifying-search-results) — rich result types retired; check before recommending markup
- [IndexNow](https://www.bing.com/indexnow) — URL change pings for Bing and other engines (not Google)
- [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) — how AI Overviews and AI Mode select and show pages

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Index coverage, queries, URL Inspection | [Google Search Console](https://search.google.com/search-console) | Free; ground truth for Google |
| Bing index and queries | [Bing Webmaster Tools](https://www.bing.com/webmasters) | Free |
| Field Core Web Vitals | [PageSpeed Insights](https://pagespeed.web.dev/) / [CrUX](https://developer.chrome.com/docs/crux) | Free; field data at p75 |
| Lab performance audits | [Lighthouse](https://developer.chrome.com/docs/lighthouse) | Apache-2.0; diagnosis, not the target |
| Real-user CWV in your own analytics | [web-vitals JS library](https://github.com/GoogleChrome/web-vitals) | Apache-2.0 |
| Structured data validation | [Rich Results Test](https://search.google.com/test/rich-results) / [Schema Markup Validator](https://validator.schema.org/) | Free |
| Site crawl audit | [Screaming Frog SEO Spider](https://www.screamingfrog.co.uk/seo-spider/) | Free up to 500 URLs; (paid) beyond; industry standard |
| Keyword demand and difficulty | [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner/) / [Ahrefs](https://ahrefs.com/) / [Semrush](https://www.semrush.com/) | Free with Ads account / (paid) industry standards |
| Search interest trends | [Google Trends](https://trends.google.com/) | Free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Search Console queries, URL Inspection | [mcp-gsc](https://github.com/AminForou/mcp-gsc) | Community, MIT; Search Analytics, URL Inspection, sitemaps; read-only OAuth scope by default |
| Lab and field performance traces | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official (Google Chrome), Apache-2.0; performance traces plus CrUX field data (`--no-performance-crux` opts out); sends usage stats |
| Render checks as Googlebot sees the page | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; accessibility-tree based; can save screenshots |

No official Google Search Console MCP server as of Nov 2026; the community one above uses the official API.

## Learning (books, courses, guides)
- [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) — official fundamentals
- [Moz Beginner's Guide to SEO](https://moz.com/beginners-guide-to-seo) — free, well-maintained overview
- [Aleyda Solis, Learning SEO](https://learningseo.io/) — free curated roadmap of resources by topic
- [web.dev Learn Performance](https://web.dev/learn/performance) — free course on page-speed fixes

## Communities / where experts answer
- [Google Search Central Community](https://support.google.com/webmasters/community) — official help forum with Product Experts
- [Google Search Central Blog](https://developers.google.com/search/blog) — algorithm and policy announcements
- [Search Engine Roundtable](https://www.seroundtable.com/) — daily tracking of ranking updates and Google statements
