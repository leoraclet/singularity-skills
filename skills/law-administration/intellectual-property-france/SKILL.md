---
name: intellectual-property-france
description: Protecting and clearing intellectual property in France and the EU — patents (INPI, European patent, Unitary Patent, novelty and prior disclosure, freedom-to-operate searches), trademarks (INPI or EUIPO, Nice classes, clearance), designs, copyright and software (proof by e-Soleau or timestamps), employee inventions, open-source license compliance (MIT, Apache-2.0, GPL, AGPL, LGPL, compatibility, SPDX, choosing a license), trade secrets, and domain names. Use when someone asks whether to patent an invention, files or searches a trademark or design, protects code or a creative work, checks who owns code written by employees or freelancers, ships software with open-source dependencies, picks a license for a project, protects know-how, or registers or disputes a domain name. Mots-clés FR — propriété intellectuelle, brevet, déposer une marque, INPI, droit d'auteur, enveloppe Soleau, licence libre, logiciel libre, nom de domaine, secret des affaires, protéger son invention
license: MIT
---

# Intellectual Property (France / EU)

**Fees, deadlines and participating states change: confirm on inpi.fr, epo.org, euipo.europa.eu,
unified-patent-court.org and Légifrance (CPI).** Information, not legal advice; use a conseil en
propriété industrielle (CPI, patents/trademarks) or an IP lawyer before filing a patent, before
a trademark opposition or litigation, and for any licensing deal with money at stake.

## 0. Triage: which right protects what

| Asset | Right | Formality | Term |
|---|---|---|---|
| Technical invention (new, inventive, industrial) | Patent / certificat d'utilité | Filing + examination | 20 y / 10 y, annuities |
| Name, logo, slogan | Trademark | Filing per class | 10 y, renewable forever |
| Appearance of a product (shape, UI look) | Design (dessin et modèle) | Filing (or unregistered EU design: 3 y from EU disclosure) | 5 y renewable to 25 y |
| Code, text, images, music, UI assets | Copyright (droit d'auteur) | None: arises on creation; keep proof | Life + 70 y |
| Know-how, algorithms kept private, customer lists | Trade secret | Reasonable protection measures | While secret |
| Web address | Domain name | Registrar | Renewable |

Software as such is not patentable in Europe (art. 52 EPC); a computer-implemented invention
with a technical effect can be. Ideas and business methods are protected by nothing: use NDAs
(`contracts-france`) and secrecy.

## 1. Patents

**Rule 1: do not disclose before filing.** Europe has absolute novelty and no general grace
period: a talk, demo, pitch deck, thesis, blog post, open-source commit, crowdfunding page or
sale before the filing date can destroy novelty, including your own disclosure. Pitch under NDA
or file first. (The US 12-month grace period does not save the European rights.)

Workflow:
1. **Prior-art and FTO search** on Espacenet (free; use CPC classes, not just keywords), Google
   Patents, and the literature. Novelty search asks "can I patent it?"; freedom to operate (FTO)
   asks "do in-force patents in my target countries block me?" (check claims, legal status and
   territory via the EP Register / national registers). A professional FTO opinion before a big
   launch or fundraise is money well spent.
2. **Choose the first filing** (sets the priority date; 12 months to extend abroad under the
   Paris Convention):
   - French INPI patent: cheap (2026: filing €26, search report €520, grant €90, 50% reduction
     for individuals, SMEs, non-profits; verify current), search report with a written opinion
     in about 9 months, a good low-cost priority filing. Since 2020 INPI examines inventive step
     and an opposition is possible within 9 months of grant.
   - Demande provisoire (INPI): minimal formalities to secure a date, must be converted or
     followed by a full filing within 12 months; the content must already support the claims.
   - Certificat d'utilité: 10 years, no search report; can be converted.
3. **Extend within 12 months**: European patent application (EPO) and/or PCT (one filing,
   national phases at 30/31 months; buys time before big costs).
4. **After EPO grant**: request **unitary effect** within 1 month (one patent, one renewal fee,
   covers the EU states that ratified the UPC Agreement: 18 in 2026, verify current; not Spain,
   Poland, Ireland yet) and/or validate classic national patents in other EPC states (UK, CH,
   ES, PL...).
5. **UPC**: classic European patents fall under the Unified Patent Court unless opted out (the
   transitional opt-out window runs to 2030, extendable); one UPC action can revoke or enforce
   across all participating states. Decide opt-out deliberately with your attorney.

Rough budget (verify): French filing drafted by a CPI €4-8k; EP to grant €15-40k over 3-5 years;
broad international coverage €100k+ over life. Patent only if you will enforce it, license it,
or need it for fundraising/defense; otherwise secrecy or publication (defensive) may be better.

## 2. Trademarks

1. **Clearance search before using a name** (and before buying domains or printing):
   identical and similar earlier marks in your classes on INPI data (data.inpi.fr), EUIPO
   (eSearch), TMview (all EU offices), WIPO Global Brand Database; plus company names (Annuaire
   des entreprises) and domain names. Similar sign + similar goods = risk of opposition or
   infringement. Descriptive names ("Best Plombier") are refused or weak.
2. **Classes**: Nice classification (45 classes); list the real goods/services with TMclass
   terms. Software: class 9 (downloadable) and 42 (SaaS); online retail 35; training 41.
3. **Where**: INPI (France only, 2026: €190 for one class, €40 per extra class; verify current);
   EUIPO (all EU states in one title, from €850 one class, €50 second, €150 each further;
   verify; one successful opposition in any state kills it); WIPO Madrid for other countries,
   based on the French or EU filing, within 6 months to keep priority.
4. **Opposition**: INPI publishes in the BOPI; third parties have 2 months to oppose (2026 fee
   €400). Since 2020 INPI also handles nullity and revocation (déchéance) actions. Watch your
   mark (surveillance) and oppose conflicting filings yourself.
5. **Use it**: a mark not seriously used for 5 years can be revoked. Renew every 10 years.

## 3. Designs

INPI design filing (2026: €39 + €23 per black-and-white reproduction, €47 colour; verify) or
the EU design at EUIPO. Novelty and individual character required, but a 12-month grace period
after your own disclosure exists (unlike patents). Unregistered EU design: 3 years from first
disclosure in the EU, protects only against copying.

## 4. Copyright and software

- Protection is automatic on creation of an original work; registration is impossible in France.
  The problem is **proof of date and authorship**:
  - INPI e-Soleau (15 EUR for up to 50 MB, kept 5 years, extendable to 20; verify current):
    dated deposit of files (source code snapshot, designs).
  - Git history signed and pushed to a third-party host, trusted timestamps (RFC 3161 / eIDAS
    qualified timestamp), deposit with a notary or commissaire de justice, APP (Agence pour la
    protection des programmes) deposit or escrow for software.
- Moral rights (attribution, integrity) are inalienable; economic rights transfer only by a
  written assignment listing each right, scope, territory and duration (L131-3 CPI). A freelance
  or agency contract without that clause leaves the copyright with the freelancer: fix it in
  the contract (`contracts-france`).

## 5. Who owns it: employees, freelancers, interns

| Creator | Ownership by default |
|---|---|
| Employee writing **software** in their duties or on employer instructions | Employer (L113-9 CPI), including documentation; no extra pay due |
| Employee creating other works (texts, graphics, photos) | **Employee**: needs an assignment clause/contract (L131-3), and a blanket future-works clause is fragile |
| Employee **invention** "de mission" (L611-7) | Employer; employee is owed additional remuneration (set by collective agreement or contract: it must exist) |
| Invention "hors mission attribuable" (made with employer's field/means) | Employee, but employer can claim it for fair price; employee must declare it |
| Freelancer, agency, contractor, co-founder before incorporation | **Creator**, until written assignment |
| Intern (stagiaire), PhD student, academic | Creator / institution rules; sign specific assignments |
| Civil servant, public researcher | Specific rules (L113-9-1, L611-7 + R611-14): check with the tech transfer office |

Before fundraising or acquisition, due diligence checks this chain of title: collect missing
assignments from founders and freelancers now.

## 6. Open-source license compliance

Inventory every dependency with license and version (SBOM: SPDX or CycloneDX, see
`release-and-dependencies`), then apply:

| License | Using it in your product | Key obligations |
|---|---|---|
| MIT, BSD-2/3, ISC | Anything, including proprietary | Keep copyright and license text in distributions (NOTICE / about screen) |
| Apache-2.0 | Anything | Keep license + NOTICE file, state changes; includes patent grant (terminated if you sue) |
| MPL-2.0 | Proprietary OK | Modified MPL files stay MPL and their source must be available (file-level copyleft) |
| LGPL-2.1/3.0 | Proprietary OK if dynamically linked | Allow user to replace/relink the library, provide its source and your modifications; static linking needs object files or relinking means |
| GPL-2.0/3.0 | Distribution of combined work must be GPL | When you **distribute** (binaries, firmware, apps), give full corresponding source; GPLv3 adds anti-tivoization (installation info for consumer devices) |
| AGPL-3.0 | Network use counts | Users interacting over a network must be offered the source of your modified version: avoid in proprietary SaaS unless isolated and unmodified, per legal review |
| SSPL, BUSL, Elastic, "Commons Clause" | Not open source | Read terms: often forbid offering as a service or competing use |
| No license | All rights reserved | Do not use; ask the author for a license |

Rules: GPL-2.0-only is incompatible with Apache-2.0 and GPL-3.0; Apache-2.0 into GPL-3.0 is
fine; permissive into anything is fine. Internal use with no distribution triggers no GPL
source obligation (AGPL network clause excepted). Firmware shipped in a device is distribution.
Check dual licensing and license changes on upgrade (`tool-selection`).

**Tools**: REUSE (`reuse lint`: SPDX headers in every file, LICENSES/ folder), ScanCode
Toolkit or FOSSology for scanning, ORT for pipelines, syft for SBOM. Use SPDX identifiers
(`SPDX-License-Identifier: Apache-2.0`).

**Choosing a license for your project**: maximal adoption and commercial use → MIT or
Apache-2.0 (Apache if patents matter); keep improvements open but allow proprietary linking →
MPL-2.0 or LGPL; force derivatives open → GPL-3.0; also cover SaaS → AGPL-3.0; documentation
and media → CC BY 4.0 (CC BY-SA for copyleft); CeCILL (French, GPL-compatible) for French
public bodies, though the State's list also accepts standard licenses. Get rights from all
contributors (DCO sign-off or CLA) before you may relicense. You need ownership (section 5)
before you can open-source company code.

## 7. Trade secrets (loi n° 2018-670, L151-1 Code de commerce)

Protected only if the information is secret, has commercial value from being secret, and is
subject to **reasonable protection measures**. Build the evidence: classify ("confidentiel"),
need-to-know access, NDAs and confidentiality clauses in employment and supplier contracts,
access logs, offboarding (return of devices, reminder letter). Reverse engineering of a lawfully
obtained product is legal unless contractually excluded. Remedies: injunction, damages,
protective orders in court.

## 8. Domain names (.fr)

- Register through an AFNIC-accredited registrar; .fr is open to EU residents and companies.
  Register your brand in .fr, .com and obvious typos at launch; hold domains in the company's
  name, not an employee's, with renewal auto-pay and registrar lock.
- Disputes: AFNIC **Syreli** (administrative, ~2 months) or WIPO PARL Expert for .fr; UDRP
  (WIPO) for .com. Grounds include infringement of a trademark, company name or bad faith.

## Traps

| Trap | Fix |
|---|---|
| Demo or pitch before patent filing | NDA or file a demande provisoire first |
| Name chosen, domain bought, logo printed, then an earlier mark appears | Clearance search in all target classes first |
| Freelancer-built app with no assignment clause | Written assignment of each economic right, before paying the last invoice |
| "Copyright registration" or paid "official copyright" sites | Not a French procedure; use e-Soleau or timestamps |
| GPL library in shipped firmware, no source offer | Provide corresponding source or replace the component |
| AGPL component in SaaS | Isolate, replace, or comply with network source offer |
| Trademark filed by the founder personally | Assign to the company, record the assignment at INPI |
| Missing 12-month priority deadline | Calendar it at filing; it is not extendable in practice |

Choosing a name before clearance (naming process, domain and handle checks): `brand-strategy-identity`.

Running the prior-art or FTO search itself (databases, CPC codes, claim charts, legal status): `patent-search`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Each asset is mapped to a right with its protection step done or consciously declined.
- No disclosure precedes any patent filing; priority deadlines (12 months) are calendared.
- Trademark clearance covered identical/similar marks in every target class and territory.
- Ownership chain is written for every founder, employee non-software work, freelancer and agency.
- An SBOM lists every dependency's SPDX license, each obligation is met, and `reuse lint` passes
  on your own repos.
- Figures used were checked on inpi.fr / EPO / EUIPO this session, and a CPI or IP lawyer is
  named for filings or disputes.
