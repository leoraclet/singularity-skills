---
name: smart-contract-auditing
description: Security review of Solidity/EVM smart contracts — reentrancy and checks-effects-interactions, access control, oracle and price manipulation, flash-loan economics, integer and rounding issues, upgradeable proxy pitfalls, signature replay, token integration quirks, and testing with Foundry fuzzing, invariants, Slither, and Echidna. Use when auditing or writing Solidity contracts, reviewing a DeFi protocol change, preparing a contract for audit or deployment, or analyzing an on-chain incident for your own protocol. Mots-clés FR — audit de smart contract, contrat intelligent, sécurité Solidity, blockchain, DeFi, faille de réentrance, audit de sécurité, revue de code, fuzzing, déploiement de contrat, protocole décentralisé, failles
license: MIT
---

# Smart Contract Auditing (EVM)

Deployed code is usually immutable and holds money; every bug is public and exploitable by
anyone. Review like `secure-code-review` (verify each finding before reporting), plus the
classes below. Classification reference: SWC registry (historical) and the OWASP Smart Contract Top 10.

## 1. Understand first

Write down: actors and their privileges, assets held, external calls, trust assumptions
(oracles, admins, bridges), and the **invariants** ("sum of balances == totalSupply",
"vault shares never redeem for more than deposited + yield"). Most critical bugs violate an
invariant nobody wrote down.

## 2. Bug classes to check

| Class | Look for |
|---|---|
| **Reentrancy** | External call (incl. ERC-777/721/1155 hooks, `call{value:}`) before state update; cross-function and read-only reentrancy (view functions read mid-update). Fix: checks-effects-interactions + `nonReentrant` |
| **Access control** | Missing modifiers on privileged functions, unprotected `initialize`, `tx.origin` auth, role admin misconfiguration. Since EIP-7702, `msg.sender == tx.origin` and `code.length == 0` no longer prove the caller is a plain EOA: never use them as reentrancy or flash-loan guards |
| **Oracle / price** | Spot price from an AMM pool (manipulable in one tx with a flash loan); Chainlink: use `latestRoundData()` (not deprecated `latestAnswer`), require `answer > 0` and `block.timestamp - updatedAt` within that feed's heartbeat (per feed and chain; `answeredInRound` is deprecated), check the L2 sequencer uptime feed |
| **Math** | Rounding direction (round against the user; vault share inflation / first-depositor attack), division before multiplication, `unchecked` blocks, unsafe downcasts. Solidity ≥ 0.8 reverts on overflow outside `unchecked` |
| **Upgradeable proxies** | Storage layout collisions between versions (use ERC-7201 namespaced storage), uninitialized implementation, `delegatecall` to untrusted targets in implementation, missing `_disableInitializers()`. `selfdestruct` only deletes code in the creating transaction since EIP-6780; flag it as deprecated, and don't assume it can kill or redeploy a contract |
| **Signatures** | Replay across chains/contracts (EIP-712 domain with chainId), missing nonce/deadline, `ecrecover` returning 0, malleability (use OpenZeppelin ECDSA) |
| **Tokens** | Fee-on-transfer and rebasing tokens, missing return values (use SafeERC20), approvals race, ERC-4626 rounding |
| **DoS / gas** | Unbounded loops over user-growable arrays, push payments to reverting receivers (use pull), block gas limits |
| **Front-running / MEV** | Missing slippage limits and deadlines, commit-reveal where ordering matters |

## 3. Tooling (free/open source)

- **Slither** (static analysis; triage, many false positives).
- **Foundry**: unit tests, fuzz tests (`forge test`), **invariant tests** (`invariant_` functions
  with handlers), mainnet fork tests (`--fork-url`) for integrations.
- **Echidna** / Medusa for property-based fuzzing; Halmos or Certora for formal checks of key invariants.
- Reuse audited building blocks (OpenZeppelin Contracts); diff against them when code is "inspired by".

## 4. Report

Each finding: severity (impact × likelihood), affected function, a **runnable PoC test** (Foundry)
showing the loss or broken invariant, and the fix. No PoC → it is a candidate, listed separately.
Note centralization risks (admin can drain/upgrade) as their own category.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Invariants are written and tested by fuzzing, every class above was checked against each
external entry point, and each reported finding has a passing PoC test that fails after the fix.
