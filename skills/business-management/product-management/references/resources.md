# Product Management: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Product Talk: opportunity solution trees](https://www.producttalk.org/opportunity-solution-trees/) — Teresa Torres's continuous discovery structure.
- [Intercom: RICE prioritization](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) — origin and scoring scales of RICE.
- [Amplitude North Star playbook](https://www.amplitude.com/north-star) — North Star and input metrics method.
- [Evan Miller sample size calculator](https://evanmiller.org/ab-testing/sample-size.html) — A/B test sample size before launch.
- [Silicon Valley Product Group](https://www.svpg.com/) — Cagan's four risks, product teams vs feature teams.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Issues, roadmap (open source) | [Plane](https://plane.so/) | AGPL-3.0; self-host; Jira/Linear alternative |
| Issues, roadmap (SaaS) | [Linear](https://linear.app/), [Jira](https://www.atlassian.com/software/jira) | Free tiers; Jira is the enterprise default |
| Product analytics, flags, experiments | [PostHog](https://posthog.com/) | MIT core; EU cloud; sequential testing |
| Experiments and flags | [GrowthBook](https://www.growthbook.io/) | MIT core; self-host; warehouse-native stats |
| Design and prototypes | [Penpot](https://penpot.app/), [Figma](https://www.figma.com/) | Penpot MPL-2.0; Figma free tier |
| Interview repository | Shared doc or [Dovetail](https://dovetail.com/) | Dovetail (paid); a tagged spreadsheet works at small scale |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Issues and projects in Linear | [Linear MCP](https://linear.app/docs/mcp) | Official (Linear); remote, OAuth; read/write, scope carefully |
| Jira and Confluence | [Atlassian remote MCP](https://support.atlassian.com/rovo/docs/getting-started-with-the-atlassian-remote-mcp-server/) | Official (Atlassian); remote, OAuth |
| Analytics, flags, experiments | [PostHog MCP](https://posthog.com/docs/model-context-protocol) | Official (PostHog), MIT; API key |

## Learning (books, courses, guides)
- *Continuous Discovery Habits* (Teresa Torres) — weekly interviewing, opportunity trees.
- *The Mom Test* (Rob Fitzpatrick), [momtestbook.com](https://www.momtestbook.com/) — interview questions that avoid false positives.
- *Inspired* and *Empowered* (Marty Cagan) — product discovery and empowered teams.
- *Shape Up* (Ryan Singer), [basecamp.com/shapeup](https://basecamp.com/shapeup) — appetite, shaping, free online.
- *Trustworthy Online Controlled Experiments* (Kohavi, Tang, Xu) — A/B testing pitfalls (SRM, peeking).
- *The Principles of Product Development Flow* (Reinertsen) — cost of delay.

## Quick references
- RICE = Reach × Impact × Confidence ÷ Effort; Kano categories: must-be, performance, attractive, indifferent, reverse.
- A/B defaults: alpha 0.05, power 0.8, randomize by user, whole weeks, SRM check.

## Communities / where experts answer
- [Mind the Product](https://www.mindtheproduct.com/) — articles, ProductTank meetups (incl. Paris).
- [Lenny's Newsletter](https://www.lennysnewsletter.com/) — benchmarks and practitioner interviews (partly paid).
