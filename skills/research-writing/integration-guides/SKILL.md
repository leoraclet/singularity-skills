---
name: integration-guides
description: Documenting how systems connect — software SDK and API integration guides, hardware/software interface documents, interface control documents (ICDs), pinouts and connector tables, register maps, protocol and message specifications, timing diagrams, bring-up and porting guides, compatibility matrices, and integration troubleshooting. Use when documenting a serial or communication protocol between a board and host software, writing documentation for integrating a library, service, device, board, sensor, or module into another system, specifying an interface between teams, or writing a bring-up or porting guide. Mots-clés FR — guide d'intégration, document d'interface, brochage, table des registres, spécification de protocole, chronogramme, mise en service, portage, matrice de compatibilité, intégrer une bibliothèque, dépannage, documenter un protocole, liaison série, trame, carte électronique, logiciel hôte.
license: MIT
---

# Integration Guides and Interface Documents

Integration fails at the boundary: an assumed unit, endianness, voltage, timing, or version.
The document's job is to make every boundary assumption explicit and checkable.

## 1. Integration guide (SDK, API, module, board)

```
1. What you get and what you need: supported platforms/versions (matrix), prerequisites
2. Quickstart: smallest working integration with expected output ("you should see …")
3. Concepts: lifecycle, threading/ISR context, ownership of buffers, error model
4. Step-by-step integration: install → configure → initialize → use → shut down
5. Configuration reference: every option, default, range, unit
6. Verification: how to confirm it works (test command, LED, log line, loopback)
7. Troubleshooting: symptom → cause → check → fix
8. Migration notes between versions
```

## 2. Interface specification (ICD) — what must be pinned down

| Layer | Specify |
|---|---|
| Physical / electrical | Connector part numbers; pinout table; power sequencing; ESD and grounding |
| Timing | Clock rates, setup/hold, latency bounds, timeouts; timing diagrams with units (WaveDrom) |
| Protocol | Message/frame format (field, offset, size, type, endianness, units, range), state machine, error handling, retries |
| Data | Units, scaling (raw → physical formula), coordinate frames, timestamps (clock source, epoch) |
| Software API | Signatures, threading guarantees, blocking behavior, error codes, memory ownership |
| Versioning | Interface version field, compatibility rules, deprecation |

Pinout table columns: pin, name, direction, voltage level, max current, pull-up/down.

Register maps: address, name, reset value, access (RO/RW/W1C), bit fields with meaning, side
effects of reads/writes. Generate them (and headers) from one machine-readable source
(SystemRDL, IP-XACT, YAML) so docs and code can't diverge.

## 3. Bring-up and porting guides

Ordered checks from power to function: power rails and sequencing → clocks → reset → debug
access → first communication (ID register read) → basic I/O → full function. Each step: what to
measure, expected value, what a wrong value means (`mcu-bringup-debug`, `hardware-debugging`).
Porting: list the platform-specific layer (HAL functions to implement) with a test for each.

## 4. Rules

- Tables over prose for anything with fields; one source of truth, linked, not copied.
- Describe software interfaces in a machine-readable spec and generate docs, mocks, and
  contract tests from it: OpenAPI for HTTP APIs, AsyncAPI for event/message brokers, Protobuf
  or JSON Schema for payloads. The prose guide links to the generated reference.
- Every example uses the real API/version and is tested in CI where possible.
- Units and conventions stated once at the top and repeated in each table header.
- Compatibility matrix tested, not aspirational; mark "untested" honestly.
- Name the owner and change process for the interface.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A new integrator reaches the quickstart's expected output from the document alone, every
interface field has type, unit, range, and endianness or electrical level, and the
troubleshooting section covers the top failure modes seen in support or bring-up.
