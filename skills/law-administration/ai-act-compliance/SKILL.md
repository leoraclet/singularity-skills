---
name: ai-act-compliance
description: EU AI Act (Reg. 2024/1689, 2026 Digital Omnibus) for companies building or using AI — roles (provider, deployer, importer), risk tiers (prohibited, high-risk Annex I and III, Art. 50 transparency, GPAI models and Code of Practice), current timeline, AI literacy duty, high-risk documentation and conformity assessment, labelling AI-generated content, GDPR and CNIL interplay, French authorities. Use when launching or integrating an AI feature or LLM in software in the EU, asking what obligations apply, answering an AI Act questionnaire, classifying a use case (HR, credit, biometrics, chatbot, deepfake), fine-tuning or releasing a model, or planning AI governance. Mots-clés FR — AI Act, règlement IA, règlement européen sur l'intelligence artificielle, conformité IA, IA à haut risque, fournisseur et déployeur, IA à usage général, maîtrise de l'IA, transparence IA, marquage des contenus générés, deepfake, CNIL IA, obligations européennes, intégrer un LLM, logiciel RH, recrutement
license: MIT
---

# EU AI Act Compliance

Information, not legal advice. For a high-risk classification, a conformity assessment, a GPAI
model release, or a regulator inquiry, consult a lawyer specialised in AI/digital law. Dates and
guidance changed in 2026 and are still moving: **verify current** on EUR-Lex, the Commission AI
Act Service Desk, and CNIL before relying on any date below.
Personal data side: `gdpr-compliance`. AI inside physical products (machinery, toys, medical):
`product-compliance-eu`. Security controls: `llm-security`. Images of people: `computer-vision`.

## 1. Is it an AI system, and is it in scope?

- AI system = machine-based, infers from inputs how to generate outputs (predictions, content,
  recommendations, decisions) with some autonomy (Art. 3(1); Commission definition guidelines).
  Anything calling an LLM qualifies; plain rule-based software usually does not.
- Territorial: applies if you place it on the EU market, or its **output is used in the EU**,
  wherever you are established.
- Out of scope: military/defence, pure scientific R&D before market, personal non-professional
  use. Free and open-source components are exempt **except** when prohibited, high-risk, Art. 50,
  or a GPAI model (partial exemption).

## 2. Determine your role per system (Art. 3, 25)

| You... | Role |
|---|---|
| Develop (or have developed) a system and put it on the market or into service under your name | **Provider** |
| Use a system under your authority in a professional activity | **Deployer** |
| Bring a non-EU provider's system into the EU market | Importer |
| Resell / make available otherwise | Distributor |
| Train or release a general-purpose model | **GPAI model provider** |

A startup wrapping a third-party LLM API into a product is the **provider of an AI system**
(and the API vendor is the GPAI model provider). You **become provider** of a high-risk system
if you put your name on it, substantially modify it, or repurpose a non-high-risk system
(including a general chatbot) into a high-risk use (Art. 25). Fine-tuning a GPAI model makes you
a GPAI provider only for significant modifications (Commission guidelines use an indicative
threshold of more than one third of the original training compute; verify current).

## 3. Classify each use case (in this order)

1. **Prohibited (Art. 5)**: manipulative or deceptive techniques causing significant harm;
   exploiting vulnerabilities (age, disability, social situation); social scoring; predicting
   an individual's criminality from profiling alone; untargeted scraping of facial images;
   emotion recognition at work or in education (except medical/safety); biometric categorisation
   inferring sensitive traits; real-time remote biometric identification in public for law
   enforcement (narrow exceptions). Added by the Omnibus from 2 Dec 2026: generating
   non-consensual intimate imagery ("nudifier" apps) and CSAM. Stop the project if it fits.
2. **High-risk**:
   - Annex I: AI that is (or is a safety component of) a product under EU harmonisation law
     needing third-party conformity assessment (medical devices, toys, lifts, radio equipment;
     machinery moved to section B by the Omnibus).
   - Annex III areas: biometrics; critical infrastructure; education (admission, grading,
     proctoring); **employment** (CV screening, ranking, promotion, task allocation, monitoring);
     essential services (credit scoring, life/health insurance pricing, public benefits,
     emergency triage); law enforcement; migration; justice and elections.
   - Art. 6(3) exit: an Annex III system is not high-risk if it only does a narrow procedural
     task, improves a completed human activity, detects patterns without replacing human
     assessment, or does a preparatory task, **and never if it profiles natural persons**.
     Document the assessment and register it before market.
3. **Transparency (Art. 50)**, for any risk level: chatbots, synthetic content, deepfakes,
   emotion recognition or biometric categorisation (see §6).
4. **Minimal risk**: no specific obligation beyond AI literacy; voluntary codes.

## 4. Timeline (as amended by Reg. 2026/1744, in force 27 July 2026; verify current)

| Date | What applies |
|---|---|
| 2 Feb 2025 | Prohibitions; AI literacy (Art. 4) |
| 2 Aug 2025 | GPAI model obligations; governance; penalties framework |
| 2 Aug 2026 | Art. 50 transparency; Commission enforcement powers over GPAI |
| 2 Dec 2026 | Art. 50(2) marking for generative systems placed on the market before 2 Aug 2026; new nudifier/CSAM prohibitions |
| 2 Aug 2027 | GPAI models placed on the market before 2 Aug 2025 must comply |
| 2 Dec 2027 | High-risk Annex III (Art. 6(2)); existing systems only if substantially modified after |
| 2 Aug 2028 | High-risk Annex I (Art. 6(1)) |
| 2 Aug 2030 | High-risk systems used by public authorities |

Fines (Art. 99, verify current): prohibited practices up to EUR 35 M or 7% of worldwide turnover;
most other obligations EUR 15 M or 3%; misleading information to authorities EUR 7.5 M or 1%;
for SMEs and start-ups the lower amount applies. The Omnibus added SME-style relief for "small
mid-caps" (under 750 staff and EUR 150 M turnover or EUR 129 M balance sheet).

## 5. AI literacy (Art. 4, applies now to every provider and deployer)

The Omnibus kept the duty in softened form: take measures to support a sufficient level of AI
literacy of staff and others operating AI on your behalf. No certificate is required. Do:
inventory who uses which AI tools; role-based training (all staff: limits, hallucinations,
confidentiality of inputs; developers: `llm-security`; HR/managers: bias and oversight); an
acceptable-use policy for AI tools; keep attendance records and materials as evidence.

## 6. Transparency obligations (Art. 50)

- Providers of systems interacting with people: tell users they are talking to an AI unless
  obvious from context.
- Providers of generative systems (text, image, audio, video): mark outputs in a
  machine-readable, detectable way (metadata such as C2PA plus watermarking; the final Code of
  Practice on transparency of AI-generated content, June 2026, expects at least two marking
  layers; verify current). Small "assistive editing" functions are exempt.
- Deployers: disclose deepfakes (image, audio, video resembling real people, places, events);
  disclose AI-generated text published to inform the public on matters of public interest
  unless a human reviewed it under editorial responsibility; inform people exposed to emotion
  recognition or biometric categorisation.
- Disclosure must be clear at the latest at first interaction or exposure, and accessible.

## 7. High-risk: provider and deployer duties (if §3 says high-risk)

Provider: risk management system (Art. 9); data governance and bias examination (10); technical
documentation per Annex IV (11); automatic logging (12); instructions for use (13); human
oversight design (14); accuracy, robustness, cybersecurity (15); quality management system (17);
conformity assessment (43: internal control for most Annex III; notified body for some
biometrics and Annex I per sector law); EU declaration of conformity, CE marking, registration
in the EU database (49); post-market monitoring (72); serious incident reporting (73, within
15 days, shorter for deaths or critical disruption). Harmonised standards (CEN-CENELEC JTC 21)
are still being finalised; ISO/IEC 42001 helps organise this but gives no presumption of
conformity.

Deployer (Art. 26-27): use per instructions; assign trained human oversight; monitor and report
risks; keep logs at least 6 months; inform workers' representatives before workplace use; tell
affected persons a high-risk system assists decisions about them; fundamental rights impact
assessment for public bodies, private entities providing public services, and credit-scoring or
life/health insurance deployers; GDPR DPIA in parallel.

## 8. GPAI model providers (if you train or substantially modify a foundation model)

Technical documentation for the AI Office and downstream providers; copyright policy honouring
text-and-data-mining opt-outs (machine-readable reservations, robots.txt); public summary of
training content using the Commission template. Systemic-risk models (presumed above 10^25 FLOP
training compute): model evaluation, adversarial testing, serious incident reporting,
cybersecurity. Signing the GPAI Code of Practice (July 2025: transparency, copyright, safety and
security chapters) is the practical route to show compliance. Open-weight models without
systemic risk keep only the copyright policy and training summary duties.

## 9. GDPR interplay and French authorities

- Both regimes apply cumulatively. Follow CNIL's AI recommendations (fiches pratiques): purpose
  and legal basis for training (legitimate interest possible, with safeguards), web scraping
  limits, informing data subjects, handling rights on models, security, annotation. EDPB
  Opinion 28/2024: a model trained on personal data is not anonymous by default.
- Art. 22 GDPR (solely automated decisions with significant effects) still applies; human
  oversight must be real.
- France: national designation was pending in the DDADUE bill in 2026 (verify current). The
  draft scheme: DGCCRF and DGE coordinate market surveillance; CNIL takes a large share
  (prohibited practices, biometrics, many Annex III uses touching personal data); sector
  regulators (ACPR for finance, Arcom for media-related transparency) for their fields. ANSSI
  publishes security guidance for generative AI and supports on cybersecurity. Contact points:
  CNIL AI department, AI Act Service Desk (EU), Bpifrance/DGE support for startups.

## 10. Startup checklist: shipping an LLM feature

1. Inventory: each AI feature, model and vendor, intended purpose, users, EU exposure.
2. Role per feature (§2) and classification (§3), written down with reasons; re-check when the
   purpose or customer segment changes (HR or credit customers can make you high-risk).
3. Prohibited-practice screen in the product spec and in customer terms (forbid uses like
   emotion recognition of employees).
4. Art. 50: AI disclosure in the UI; output marking for generated media; deepfake and public-interest
   text labelling guidance for customers.
5. AI literacy measures and evidence (§5).
6. GDPR: record of processing, legal basis, DPA with the model vendor, transfer check, DPIA if
   risky, retention of prompts and logs (`gdpr-compliance`).
7. Vendor diligence: GPAI provider's Code of Practice signature, documentation for downstream
   providers, data use and retention terms.
8. Security and robustness: `llm-security` threat model and red-team evidence.
9. Customer-facing pack: one page answering role, classification, transparency, data, security;
   keep it versioned.
10. Calendar the dates in §4 and re-verify each quarter.

## Traps

| Trap | Reality |
|---|---|
| "We only use OpenAI/Mistral, the AI Act is their problem" | You are the provider of your AI system; they cover the GPAI model only |
| "It's just a chatbot" | Art. 50 disclosure applies; repurposed for HR screening it becomes high-risk |
| "High-risk is postponed, nothing to do" | Prohibitions, literacy, Art. 50 and GPAI already apply |
| "Open source, so exempt" | Not for prohibited, high-risk, Art. 50, or GPAI copyright/summary duties |
| Old articles cite 2 Aug 2026 for Annex III | Moved to 2 Dec 2027 by Reg. 2026/1744 |
| ISO 42001 certificate = AI Act compliant | Helpful management system; no presumption of conformity |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every AI feature has a written role and classification with reasons; no prohibited practice is
in scope or allowed by customer terms; Art. 50 disclosure and marking are implemented where they
apply; AI literacy measures are documented; GDPR records and DPIA decisions exist; for high-risk
or GPAI cases a lawyer has reviewed the plan and the documentation set is started; and each date
used was verified against EUR-Lex or the AI Act Service Desk on the day.
