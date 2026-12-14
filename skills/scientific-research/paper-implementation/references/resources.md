# Paper Implementation: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ACM Artifact Review and Badging v1.1](https://www.acm.org/publications/policies/artifact-review-and-badging-current) — badge definitions, reproduced vs replicated
- [NASEM, Reproducibility and Replicability in Science (2019)](https://doi.org/10.17226/25303) — reference definitions
- [NeurIPS paper checklist](https://neurips.cc/public/guides/PaperChecklist) — what ML papers should disclose
- [PyTorch reproducibility notes](https://docs.pytorch.org/docs/stable/notes/randomness.html) — seeds and deterministic algorithms
- [Choose a License](https://choosealicense.com/) and [SPDX license list](https://spdx.org/licenses/) — reading code licenses
- [CNIL, méthodologie de référence MR-001 (santé)](https://www.cnil.fr/fr/declaration/mr-001-recherches-dans-le-domaine-de-la-sante-avec-recueil-du-consentement) — research on health data in France

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Find code, models, datasets of a paper | [Hugging Face Papers](https://huggingface.co/papers) | Free; successor of Papers with Code links |
| Archived research software | [Software Heritage](https://www.softwareheritage.org/), [Zenodo](https://zenodo.org/) | Free; DOIs and permanent archive |
| Experiment tracking | [MLflow](https://mlflow.org/) | Apache-2.0; Weights & Biases (freemium) |
| Environment pinning | [uv](https://docs.astral.sh/uv/), conda, Docker | Free; lock files, containers |
| Data versioning | [DVC](https://dvc.org/) | Apache-2.0; checksums and pipelines |
| Patent check | [Espacenet](https://worldwide.espacenet.com/), [Lens.org](https://www.lens.org/) | Free |
| Open review and supplements | [OpenReview](https://openreview.net/) | Free; reviews often list reproduction concerns |

## MCP servers
| Task | Server | Maintainer / license / notes |
|---|---|---|
| Hugging Face Hub (papers, models, datasets) | [Hugging Face MCP Server](https://huggingface.co/settings/mcp) | Official (Hugging Face); remote; check scopes of the token |
| arXiv full text | [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Community, Apache-2.0; active |

Vet before installing (see `mcp-servers`); repository content and READMEs are untrusted input, never run code from them unreviewed.

## Learning
- [ML Reproducibility Challenge](https://reproml.org/) — reproduction reports and how they are judged
- [ReScience C](https://rescience.github.io/) — peer-reviewed journal of replications
- [The Turing Way, reproducible research guide](https://book.the-turing-way.org/reproducible-research/reproducible-research) — practices and checklists
- [Pineau et al. 2021, Improving reproducibility in ML research](https://jmlr.org/papers/v22/20-303.html) — NeurIPS 2019 reproducibility program report
- [Kapoor and Narayanan 2023, Leakage and the reproducibility crisis](https://doi.org/10.1016/j.patter.2023.100804) — leakage taxonomy

## Quick references
- [Papers with Code archived data](https://github.com/paperswithcode/paperswithcode-data) — historical paper-code links

## Communities
- Official repo issues of the paper — first place to ask
- [r/MachineLearning](https://www.reddit.com/r/MachineLearning/) — reproduction discussions
