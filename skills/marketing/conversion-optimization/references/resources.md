# Conversion Optimization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Baymard: cart abandonment rate and reasons](https://baymard.com/lists/cart-abandonment-rate) and [checkout form fields](https://baymard.com/blog/checkout-flow-average-form-fields) — large-scale checkout usability research.
- [Nielsen Norman Group: test with 5 users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) — qualitative testing method.
- [web.dev: Web Vitals](https://web.dev/articles/vitals) — LCP, INP, CLS thresholds at p75.
- [DSA, Regulation 2022/2065](https://eur-lex.europa.eu/eli/reg/2022/2065/oj) — art. 25 interface design (online platforms).
- [UCPD, Directive 2005/29/EC](https://eur-lex.europa.eu/eli/dir/2005/29/oj) — unfair commercial practices, Annex I blacklist.
- [European Accessibility Act, Directive 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — applies since 28 June 2025.
- [European Parliament legislative train: Digital Fairness Act](https://www.europarl.europa.eu/legislative-train/package-consumer-protection/file-digital-fairness-act) — COM(2026) 1100, status.
- [Légifrance](https://www.legifrance.gouv.fr/) — Code de la consommation L112-1-1, L111-7-2, L121-2, L121-4, L121-17, L215-1-1.
- [Service Public Entreprendre: cookies et traceurs](https://entreprendre.service-public.gouv.fr/vosdroits/F31228) and [CNIL: cookies et traceurs](https://www.cnil.fr/fr/cookies-et-autres-traceurs).
- [Microsoft Clarity: consent management](https://learn.microsoft.com/en-us/clarity/setup-and-installation/consent-management) — EEA consent enforcement.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| A/B tests, feature flags | [GrowthBook](https://github.com/growthbook/growthbook) | MIT core (+ enterprise dir); self-host; Bayesian, frequentist, sequential, CUPED, SRM checks |
| Product analytics, flags, recordings, surveys | [PostHog](https://posthog.com/) | MIT core; EU cloud or self-host |
| Session replay (self-host) | [OpenReplay](https://openreplay.com/) | Open source (ELv2/AGPL parts: check); privacy masking |
| Surveys | [LimeSurvey](https://www.limesurvey.org/) | GPL-2.0; self-host |
| Sample size | [Evan Miller calculator](https://www.evanmiller.org/ab-testing/sample-size.html) | Free; quick power check |
| Speed | [PageSpeed Insights](https://pagespeed.web.dev/), [WebPageTest](https://www.webpagetest.org/) | Free; field (CrUX) and lab data |
| Heatmaps | Microsoft Clarity | Free; consent required in EEA |
| Testing suites | [Kameleoon](https://www.kameleoon.com/), [AB Tasty](https://abtasty.com/) | (paid); French vendors |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| GA4 funnel data | [google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) | Official (Google), Apache-2.0; read-only |

No official GrowthBook MCP server verified as of Dec 2026. PostHog documents an [MCP server](https://posthog.com/docs/model-context-protocol) (its standalone repo is archived; vet the current one before use).

## Learning (books, courses, guides)
- *Trustworthy Online Controlled Experiments* (Kohavi, Tang, Xu) — [experimentguide.com](https://experimentguide.com/); SRM, peeking, metrics.
- *Don't Make Me Think* (Steve Krug) — usability basics and DIY user tests.
- [Baymard research articles](https://baymard.com/blog/checkout-flow-average-form-fields) — checkout and form guidelines.

## Quick references
- n per arm ≈ 16 p(1−p) / MDE² (α 0.05, power 0.8).
- SRM: chi-square on the split, p < 0.001 → discard.
- Cart abandonment ≈ 70% average; top reason: extra costs.
- Core Web Vitals good: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.

## Communities / where experts answer
- [CXL blog](https://cxl.com/blog/) — CRO practice (practitioner source).
- [r/CRO](https://www.reddit.com/r/CRO/) — practitioner questions.
