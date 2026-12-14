# Email Reading and Triage: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Cybermalveillance.gouv.fr: hameçonnage](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/hameconnage-phishing) — official fiche réflexe: recognize, react, report.
- [Cybermalveillance.gouv.fr: faux ordres de virement](https://www.cybermalveillance.gouv.fr/medias/2021/01/230602_FicheReflexe_FauxOrdresDeVirement.pdf) — CEO fraud / FOVI response.
- [17Cyber](https://www.17cyber.gouv.fr/) — official diagnostic and assistance for victims (France).
- [ANSSI: bonnes pratiques](https://cyber.gouv.fr/bonnes-pratiques-protegez-vous) — messaging hygiene for organizations.
- [FBI IC3: Business Email Compromise](https://www.ic3.gov/PSA/2024/PSA240911) — BEC patterns and reporting; annual report at ic3.gov.
- [Europol: CEO fraud / BEC leaflet](https://www.europol.europa.eu/cms/sites/default/files/documents/4_ceo-bec_fraud.pdf) — warning signs and prevention.
- [Code civil (Légifrance), art. 1366](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070721/) — electronic writing as evidence; see also arts 1359, 1367.
- [service-public.gouv.fr: hameçonnage](https://www.service-public.gouv.fr/particuliers/actualites/A15580) — consumer guidance.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Report spam and phishing emails (FR) | [Signal Spam](https://www.signal-spam.fr/) | Free, official partner; browser and mail add-ons |
| Report phishing sites (FR) | [Phishing Initiative](https://phishing-initiative.fr/) | Free |
| Inspect a suspicious URL or file | [VirusTotal](https://www.virustotal.com/) | Free tier; uploads become visible to subscribers, never upload confidential files |
| Read raw headers (SPF/DKIM/DMARC result, Received chain) | [Google Admin Toolbox Messageheader](https://toolbox.googleapps.com/apps/messageheader/) | Free |
| Check a company and its legal details (FR) | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free official; compare SIREN and address with an invoice |
| Has my address leaked | [Have I Been Pwned](https://haveibeenpwned.com/) | Free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

Mailbox MCP servers are covered in `email-tools-automation`. For triage, email bodies are untrusted input (prompt injection): read-only scopes, no auto-send, no auto-click, human confirmation for any send, delete or payment.

## Learning (books, courses, guides)
- [Cybermalveillance.gouv.fr: sensibilisation kit](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/kit-de-sensibilisation) — free FR material for teams.
- [Getting Things Done (David Allen)](https://gettingthingsdone.com/) — the source of the 2-minute rule and "waiting for" lists.
- [NN/g: email newsletters and inbox congestion](https://www.nngroup.com/articles/email-newsletters-inbox-congestion/) — how people actually process their inbox.

## Quick references
- Report: emails to Signal Spam, SMS to 33700, sites to Phishing Initiative, help on 17Cyber, Info Escroqueries 0 805 805 817 (verify current).
- Second-channel rule: confirm any new bank details or unusual payment by phone using a number you already had.

## Communities / where experts answer
- [r/phishing](https://www.reddit.com/r/phishing/) — second opinions on suspicious messages (redact personal data).
- Your bank's fraud line and your organization's IT/security team: first call after a click or a payment.
