# Hardware Product Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IPC standards catalogue](https://www.electronics.org/ipc-standards) — IPC-A-610 / J-STD-001 acceptance criteria to put in CM contracts (paid).
- [ISO 9001](https://www.iso.org/iso-9001-quality-management.html) — quality management baseline to require from a CM (site blocks scripts).
- [Product Liability Directive (EU) 2024/2853](https://eur-lex.europa.eu/eli/dir/2024/2853/oj) — liability for defective products incl. software.
- [Kickstarter fees](https://help.kickstarter.com/hc/en-us/articles/115005028514-What-are-the-fees) — platform and payment fees, check current.
- [Framework: Calculating the full cost of a hardware product](https://frame.work/blog/calculating-the-full-cost-of-a-hardware-product) and [Hackaday: Your BOM is not your COGS](https://hackaday.com/2018/12/06/your-bom-is-not-your-cogs) — practitioner basis for landed-cost build-up; no reliable fixed BOM-to-price ratio exists, hence the margin-stacking method in SKILL.md.
- [Crowd Supply: properly pricing products](https://www.crowdsupply.com/guide/pricing-products) — all-inclusive pricing, distributor margin in the price.
- [Crowd Supply guide](https://www.crowdsupply.com/guide) — campaign, costing and fulfilment guide for hardware creators (site blocks scripts).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Part pricing, stock, lifecycle | [Octopart](https://octopart.com/) / [Nexar API](https://nexar.com/api) | Free search; API free tier; multi-distributor |
| Part pricing, stock | [FindChips](https://www.findchips.com/) | Free; distributor comparison |
| BOM costing from KiCad | [KiCost](https://github.com/hildogjr/KiCost) | MIT; spreadsheet with price breaks per distributor |
| BOM upload, PCN alerts | [Mouser BOM tool](https://www.mouser.com/bom/) | Free account; lifecycle flags |
| Inventory, builds, serials | [InvenTree](https://github.com/inventree/InvenTree) | MIT; stock, BOMs, build orders, serial tracking |
| Lifecycle / obsolescence data | [SiliconExpert](https://www.siliconexpert.com/) | (paid); industry standard for EOL forecasting |
| Moulding and machining DFM | [Protolabs design tips](https://www.protolabs.com/resources/design-tips/) | Free guides; instant DFM on quotes |
| Off-the-shelf enclosures | [Bopla](https://www.bopla.de/en/), Hammond, Takachi | (paid) parts; free CAD models |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for part lifecycle, BOM costing or CM quoting (Octopart/JLCPCB servers are single-author, few users); use the Nexar, DigiKey or Mouser APIs directly.

## Learning (books, courses, guides)
- Renee DiResta et al., *The Hardware Startup* (O'Reilly) — funding, prototyping, manufacturing path.
- Andrew "bunnie" Huang, *The Hardware Hacker* and [bunniestudios blog](https://www.bunniestudios.com/) — factory realities in Shenzhen, BOM and DFM lessons.
- [Instrumental: Build Better handbook](https://instrumental.com/build-better-handbook/) — EVT/DVT/PVT and NPI from consumer-electronics practice (site blocks scripts).
- [Hardware Pioneers](https://www.hardwarepioneers.com/) — European hardware product community, talks and guides.

## Quick references and cheat sheets
- Stage gates, cost stack and multipliers: sections 1-2 of SKILL.md.
- 8D problem solving (ASQ) — the standard RMA corrective-action format.

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — manufacturing, CM and certification experiences.
- [Hackaday.io](https://hackaday.io/) — open hardware projects documenting small-run production.
- [Hardware Pioneers](https://www.hardwarepioneers.com/) — meetups and founders in Europe.
