---
name: cold-outreach-networking
description: Cold outreach and networking messages in French and English — first contact with prospects, partners, experts, journalists, investors and mentors; finding the right person, real personalization, value-first asks, short message structure and subject lines, LinkedIn connection notes and InMail, double opt-in introductions, follow-up cadence and breakup email, and France/EU legal rules for B2B prospecting (CNIL legitimate interest, opt-out, B2C consent). Use when writing a cold email or LinkedIn message to someone you have never met (a researcher, author, stranger) without sounding spammy, asking for an introduction or making one, planning an outreach sequence, or checking whether a prospecting email is legal in France. Mots-clés FR — prospection, mail de prospection, démarchage, prise de contact, réseautage, message LinkedIn, relance commerciale, mise en relation, sollicitation, séquence de relances, contacter un inconnu, chercheur, RGPD.
license: MIT
---

# Cold Outreach and Networking

General email craft (tone, FR/EN formules, signatures): `email-writing`. Sales process, ICP and
CRM: `go-to-market-sales`. Sending tools, mail merge, SPF/DKIM/DMARC setup:
`email-tools-automation`. Templates FR+EN: [references/templates-fr-en.md](references/templates-fr-en.md).
Legal points are information, not legal advice; for a large prospecting campaign or a purchased
list, have a DPO or GDPR lawyer review (`gdpr-compliance`).

## 1. Hard rules

1. **One person, one reason, one ask.** If you can't write in one sentence why *this* person
   and why *now*, don't send.
2. **Personalization must be checkable and relevant**: something they did or wrote that connects
   to your ask. "I loved your profile" or a first-name merge field is not personalization.
3. **Small ask first**: a 15-minute call, one question answered by email, a pointer to the right
   person. Never ask a stranger for a job, an investment or a purchase in message one.
4. **Short**: 50-125 words, readable on a phone without scrolling; one link at most; no
   attachments in a first email (spam filters and trust).
5. **Legal before volume** (section 6): B2B email to a professional address about their job is
   fine with an opt-out; consumers need prior consent; never use scraped contact data.
6. **Stop on a no**, on an unsubscribe, and after the breakup message. Log it.

## 2. Find the right person

- Target the person who owns the problem or decision, one level above the user; in small
  companies, the founder. For press, the journalist who covered the topic in the last 3 months.
- Sources: company site (team page, press page), their own articles or talks, LinkedIn,
  annuaire-entreprises.data.gouv.fr (dirigeants), conference speaker lists, alumni directories.
- Email address: use one they published or a generic address (contact@) and ask to be routed.
  Pattern-guessing tools are a grey zone: verify the address is professional and that you
  inform the person (section 6); never buy B2C lists.
- Warm path first: a mutual contact who can introduce you beats any cold message (section 5).

## 3. Message structure

| Part | Content | Length |
|---|---|---|
| Subject | Specific, lowercase-ish, no hype: "question about your talk on X", "intro: A ↔ B", "[mutual name] suggested I write" | 3-7 words |
| Hook | Why them: the specific thing (article, project, talk, hiring, funding news) | 1 sentence |
| Who you are | Only what makes you credible for this ask | 1 sentence |
| Value or reason | What's in it for them, or why their answer matters to you | 1-2 sentences |
| Ask | One concrete, easy-to-answer ask with a time frame | 1 sentence |
| Exit | "If this isn't for you, no reply needed" / opt-out line for prospecting | 1 line |

FR: open with « Bonjour [Prénom] » for peers and startups, « Bonjour Madame [Nom] » for
senior, institutional or older counterparts; keep vouvoiement unless they tutoie first.
Close with « Bonne journée » or « Bien cordialement ». EN: first name, "Best" or "Thanks".

## 4. By audience

| Audience | Hook and value | Ask | Avoid |
|---|---|---|---|
| Prospect (B2B) | Trigger event (hiring, funding, new regulation) + a result for a similar company with a number | "Worth a 15-min call to see if it applies?" | Feature lists, fake "Re:" subjects |
| Partner | Shared customers, complementary product, concrete joint idea | Short exploratory call | Asking for their customer list |
| Expert / researcher | Their specific paper or talk, your precise question | 2-3 questions by email, or 20 min | Questions answered in their FAQ |
| Journalist | Their beat + why it's news now, data or a source they can't get elsewhere, availability | "Would this fit a piece?" Pitch in body, no attachment | Mass pitching, chasing more than once |
| Investor | Warm intro strongly preferred; traction metric, round size, why their thesis fits | 20-30 min call; short deck link only if asked (`fundraising-france`) | Long decks in first email, NDA requests |
| Recruiter / hiring manager | Role-specific value, one proof | Referral or 15-min chat (`career-correspondence`) | "Any opening?" |
| Alumni / mentor | Shared school or path, specific reason you chose them | One question or 20 min; respect their time | Vague "pick your brain" |

## 5. Introductions (double opt-in)

1. Ask the connector: why this person, what you want, and a **forwardable blurb** (3-4 lines)
   they can paste. Make it easy to say no.
2. The connector asks the target first ("open to an intro to X about Y?"); only on yes, a
   short intro email with both in To.
3. The requester replies within 24 hours, moves the connector to BCC ("moving [name] to BCC,
   thanks!"), proposes slots.
4. Close the loop: thank the connector after the meeting with the outcome.

## 6. Legal: France and EU (verify current)

| Target | Email / electronic message | Phone |
|---|---|---|
| Professional, about their job (B2B) | Allowed on legitimate interest; inform at collection; easy free opt-out in every message; identify sender | B2B calls outside the 2026 consumer opt-in regime |
| Consumer / private person (B2C) | Prior consent (free, specific, informed, active), unless existing customer and similar products | Prior provable consent since 11 Aug 2026 (`go-to-market-sales`) |
| Generic company address (contact@, info@) | Not personal data of an individual; B2B rules above don't apply in the same way | — |

- **Scraping**: collecting contact details people restricted (e.g. LinkedIn visible only to
  connections) is unlawful; CNIL fined the enrichment tool KASPR 240 000 € (Dec 2024) for this.
  Don't use tools that extract hidden emails or phone numbers; LinkedIn's terms also forbid
  automation and scraping.
- **Information duty**: when you collect data indirectly, tell the person at the first message
  where you got it and how to object (one line + link to your privacy notice).
- **Retention**: delete prospects with no response after 3 years from collection or their last
  own contact (CNIL benchmark); an email open is not a contact.
- **Tracking pixels**: measuring opens for profiling needs consent per the CNIL recommendation
  of April 2026; for cold outreach, turn open-tracking off.
- Personal networking (one person, non-commercial ask) is outside prospecting rules, but GDPR
  still applies to the contact data you store in a CRM.

## 7. Follow-up cadence

- Default sequence: message 1 → J+3 to J+4 working days: short bump adding one new piece of
  value → J+7 to J+10: different angle or channel (LinkedIn) → J+14 to J+21: breakup ("I'll
  stop here; if timing changes, I'm at this address"). 3-4 touches total, then stop.
- Journalists: one follow-up maximum. Introductions: no chasing the target, ask the connector.
- Reply in-thread for follow-ups; never fake "Re:" or "Fwd:" on a first message.

## 8. LinkedIn

- Connection note: free accounts are limited to about 200 characters and a few personalized
  notes per month (check current); Premium allows more. Note = hook + reason, no pitch.
- After they accept: wait, then one message with the ask; don't pitch in the thank-you.
- InMail (Premium/Sales Navigator): same structure as email, subject included; credits are
  limited, so spend them on people you cannot reach otherwise.
- Engage first: a substantive comment on their post makes the later message warm.
- No automation tools that break LinkedIn's terms (account restriction risk, and section 6).

## 9. Deliverability basics for outreach

- Send from a real person's mailbox, plain text, one link, no images, no attachments.
- Volume: keep cold sends low per mailbox per day (tens, not hundreds); ramp a new domain or
  mailbox over weeks. Many teams use a separate subdomain or domain for prospecting so the main
  domain's reputation is protected; that domain still needs SPF, DKIM and DMARC.
- Gmail and Yahoo (and Outlook.com) bulk-sender rules: above ~5 000 messages per day to their
  users, DMARC alignment, one-click unsubscribe (RFC 8058) and a user-reported spam rate under
  0.3% are required (keep it under 0.1%); setup: `email-tools-automation`.
- Bounce rate above ~3% or spam complaints rising: stop, clean the list, fix targeting.

## Traps

| Trap | Instead |
|---|---|
| Generic "hope you're well, I'd love to connect" | Specific hook tied to the ask |
| Three asks in one email | One ask; the rest after they reply |
| Long bio and company history | One credibility line |
| "Quick call?" with no reason | Say what they get from the call |
| Purchased or scraped list | Build the list from published professional data, inform, opt-out |
| Same template to 500 people with {{first_name}} | Fewer, researched messages; reply rate beats volume |
| Chasing after a no | Thank, log, stop |
| Intro email without asking the target first | Double opt-in |

Once a prospect replies and terms are on the table: see `negotiation`; brand and campaign messaging: `digital-marketing`.

Target account selection, ABM tiers and sales-marketing SLA: `b2b-marketing-abm`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each message names one person and one reason, carries one small ask, fits on a phone screen,
and (for prospecting) identifies the sender, states the data source when collected indirectly,
and offers an opt-out; the target is B2B on a professional address or has consented; the
follow-up plan has at most 4 touches with a breakup; intros were double opt-in; replies, no's
and unsubscribes are logged with a deletion date.
