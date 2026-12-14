# Smart Contract Auditing (EVM): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Solidity security considerations](https://docs.soliditylang.org/en/latest/security-considerations.html) — language-level pitfalls (reentrancy, `tx.origin`, gas).
- [OWASP Smart Contract Top 10](https://owasp.org/www-project-smart-contract-top-10/) — current classification for reports.
- [SWC Registry](https://swcregistry.io/) — historical weakness IDs; no longer maintained, cite for legacy reports only.
- [Ethereum EIPs](https://eips.ethereum.org/) — EIP-712 (typed signatures), ERC-4626 (vaults), ERC-20/721/1155 semantics.
- [OpenZeppelin Contracts docs](https://docs.openzeppelin.com/contracts) — audited building blocks (ECDSA, SafeERC20, upgradeable patterns).
- [Chainlink Data Feeds docs](https://docs.chain.link/data-feeds) — staleness checks and L2 sequencer uptime feeds.
- [EIP-7702](https://eips.ethereum.org/EIPS/eip-7702) — EOA code delegation; breaks EOA-detection assumptions.
- [EIP-6780](https://eips.ethereum.org/EIPS/eip-6780) — `selfdestruct` restricted to same-transaction creation.
- [Chainlink Data Feeds API reference](https://docs.chain.link/data-feeds/api-reference) — `latestRoundData` fields and deprecated functions.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Static analysis | [Slither](https://github.com/crytic/slither) | AGPL-3.0; detectors and printers (inheritance, storage layout) |
| Static analysis (Rust-based) | [Aderyn](https://github.com/Cyfrin/aderyn) | GPL-3.0; retired and archived Nov 2026, prefer Slither for ongoing use |
| Tests, fuzzing, invariants, forks | [Foundry](https://getfoundry.sh/) | MIT/Apache-2.0; `forge test`, invariant tests, `--fork-url` |
| Property-based fuzzing | [Echidna](https://github.com/crytic/echidna), [Medusa](https://github.com/crytic/medusa) | AGPL-3.0 |
| Symbolic testing | [Halmos](https://github.com/a16z/halmos) | AGPL-3.0; reuses Foundry tests as specs |
| Formal verification | [Certora Prover](https://github.com/Certora/CertoraProver) | GPL-3.0 (open source since 2025); CVL specs for key invariants |
| Real-exploit reproductions | [DeFiHackLabs](https://github.com/SunWeb3Sec/DeFiHackLabs) | Apache-2.0; Foundry PoCs of past incidents |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Slither detectors, contract facts | [slither-mcp](https://github.com/trailofbits/slither-mcp) | Trail of Bits, AGPL-3.0; small project; caches results in the project |

No mature MCP server as of Nov 2026 for Foundry, Echidna or Halmos; run them via CLI.

## Learning (books, courses, guides)
- [Building Secure Contracts](https://github.com/crytic/building-secure-contracts) (Trail of Bits) — guidelines plus Slither/Echidna tutorials.
- [Ethernaut](https://ethernaut.openzeppelin.com/) and [Damn Vulnerable DeFi](https://www.damnvulnerabledefi.xyz/) — hands-on bug class practice.
- [Cyfrin Updraft](https://updraft.cyfrin.io/) — free courses on Solidity, Foundry, and auditing.

## Quick references and cheat sheets
- [Solodit](https://solodit.cyfrin.io/) — searchable database of past audit findings; use for variant hunting.

## Communities / where experts answer
- [Ethereum Stack Exchange](https://ethereum.stackexchange.com/) — Solidity and EVM semantics questions.
