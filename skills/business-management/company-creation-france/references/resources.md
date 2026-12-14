# Creating a Company in France: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — official fiches on every legal form, regulated activities, and post-creation obligations.
- [Guichet unique (formalites.entreprises.gouv.fr)](https://formalites.entreprises.gouv.fr/) — the only official channel to register, modify, or close a business (free except legal fees).
- [Autoentrepreneur URSSAF](https://www.autoentrepreneur.urssaf.fr/) — micro-entrepreneur declarations and payments; official.
- [URSSAF](https://www.urssaf.fr/) — contributions, ACRE conditions, TNS vs assimilé salarié rules.
- [impots.gouv.fr, espace professionnel](https://www.impots.gouv.fr/professionnel) — IS/IR options, TVA franchise, CFE.
- [INPI](https://www.inpi.fr/) — trademark filing; [Base marques](https://www.inpi.fr/ressources/propriete-intellectuelle/rechercher-une-marque-base-marques) to check name availability.
- [data.inpi.fr](https://data.inpi.fr/) — RNE (national business register) data, statuts and filings of existing companies.
- [Bpifrance Création](https://bpifrance-creation.fr/) — guides, sample statuts explanations, legal-form comparisons, aid directory.
- [France Travail: ARE/ARCE for creators](https://www.francetravail.fr/candidat/je-creereprends-une-entreprise/les-aides-financieres-creation-d.html) — choosing ARE maintenance vs ARCE lump sum.
- [Légifrance](https://www.legifrance.gouv.fr/) — Code de commerce (SARL, SAS rules), Code civil (sociétés).
- [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) — check homonyms, SIREN, and directors of existing companies.
- [ACRE, entreprendre.service-public F11677](https://entreprendre.service-public.gouv.fr/vosdroits/F11677) — 2026 eligibility list, 60-day request, rates for micro and other founders.
- [Cotisations sociales du micro-entrepreneur, F36232](https://entreprendre.service-public.gouv.fr/vosdroits/F36232) — current social contribution rates by activity.
- [Versement libératoire (impots.gouv.fr)](https://www.impots.gouv.fr/professionnel/le-versement-liberatoire) — RFR per-part ceiling and option deadlines.
- [Franchise en base de TVA, F21746](https://entreprendre.service-public.gouv.fr/vosdroits/F21746) — VAT franchise thresholds by activity.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Compare statuses: contributions, net income | [mon-entreprise.urssaf.fr](https://mon-entreprise.urssaf.fr/) | Free official simulators (micro, EI, SASU, EURL) |
| Find aids | [mes-aides.francetravail.fr](https://mes-aides.francetravail.fr/) | Free; job-seeker and creator aids |
| Prêts d'honneur | [Initiative France](https://www.initiative-france.fr/), [Réseau Entreprendre](https://www.reseau-entreprendre.org/), [France Active](https://www.franceactive.org/) | 0% personal loans + mentoring |
| Online legal formalities (statuts drafting) | [Legalstart](https://www.legalstart.fr/), [LegalPlace](https://www.legalplace.fr/), [Captain Contrat](https://www.captaincontrat.com/) | (paid); the guichet unique filing itself is free |
| Artisans / trades | [artisanat.fr](https://www.artisanat.fr/) | Chambres de métiers: qualification and registration help |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Sector data, existing companies by activity code | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and APIs, queries tabular files |

No MCP server as of Nov 2026 for the guichet unique or mon-entreprise; use the [mon-entreprise API](https://mon-entreprise.urssaf.fr/d%C3%A9veloppeur/api) for status and cost simulations.

## Learning (books, courses, guides)
- [Bpifrance Création, guides](https://bpifrance-creation.fr/) — step-by-step creation guides and sector files.
- [Le Coin des Entrepreneurs](https://www.lecoindesentrepreneurs.fr/) — detailed status comparisons (private site; verify figures).
- [Bpifrance Création, synthèse loi de finances 2026](https://bpifrance-creation.fr/encyclopedie/syntheses-legislatives-reglementaires/loi-finances/synthese-loi-finances-2026) — micro thresholds 2026-2028 and other founder measures.

## Quick references and cheat sheets
- [Autoentrepreneur URSSAF](https://www.autoentrepreneur.urssaf.fr/) — current micro rates and ceilings. Beware look-alike paid sites (e.g. portail-autoentrepreneur.fr is not official).
- [Bpifrance Création, cotisations des indépendants](https://bpifrance-creation.fr/boiteaoutils/travailleurs-independants-cotisations-a-verser-debut-dactivite-regime-normal) — micro-entrepreneur rate table for the year, CFP and versement libératoire totals.

## Communities / where experts answer
- [r/AutoEntrepreneur](https://www.reddit.com/r/AutoEntrepreneur/) — peer answers on micro-entreprise practice (verify on official sites).
- [Ordre des experts-comptables](https://www.experts-comptables.fr/) — find an accountant for the status simulation.
