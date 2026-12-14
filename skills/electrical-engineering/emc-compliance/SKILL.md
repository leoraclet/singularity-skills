---
name: emc-compliance
description: Getting electronics through EMC and regulatory testing — which standards apply (FCC Part 15, CISPR 32/35, EN 55032, IEC 61000-4-x immunity, automotive CISPR 25), radiated and conducted emissions, ESD/EFT/surge immunity, pre-compliance scans with a near-field probe and spectrum analyzer, and fixing failures by finding the current loop. Use when designing a product that must be certified (FCC, CE, UKCA), planning or interpreting an EMC test, debugging a radiated or conducted emissions failure, or fixing ESD resets and immunity problems. Mots-clés FR — CEM, compatibilité électromagnétique, marquage CE, perturbations rayonnées, émissions conduites, immunité, essais CEM, pré-conformité, décharge électrostatique, normes, certification, filtre CEM, antiparasitage
license: MIT
---

# EMC Compliance

EMC is designed in, then proven by measurement. Layout rules are in `pcb-layout`; this skill is
standards, test planning, and fixing failures. Always confirm the current edition of each
standard and the product's category with the test lab: requirements depend on market and use.

## 1. Which standards (typical, confirm for the product)

| Market / product | Emissions | Immunity |
|---|---|---|
| US, unintentional radiators | FCC Part 15 Subpart B (Class A commercial / B residential) | none mandated |
| EU/UK multimedia & IT (CE/UKCA, EMC Directive) | EN 55032 (CISPR 32), Class A/B | EN 55035 (CISPR 35) → IEC 61000-4-2 ESD, -3 radiated, -4 EFT, -5 surge, -6 conducted, -8 magnetic, -11 dips |
| Industrial | EN/IEC 61000-6-4 | EN/IEC 61000-6-2 (harsher levels) |
| Automotive components | CISPR 25 | ISO 11452-x, ISO 7637-2, ISO 10605 (ESD) |
| Medical | IEC 60601-1-2 | same |
| Radios (intentional) | FCC Part 15C / RED radio standards (ETSI EN 300 328, EN 300 220…) | ETSI EN 301 489-1 plus the radio-specific part (-17 Wi-Fi/BLE, -3 SRD…) |

Mains-powered products also face harmonics/flicker (IEC 61000-3-2/-3-3). Class B limits are
about 10 dB stricter than Class A. Connected radio products in the EU also need RED
cybersecurity (Delegated Reg. 2022/30, EN 18031-1/-2/-3, applicable since 1 Aug 2025; check
the restrictions in the OJ citation): plan it with EMC, it changes firmware, not the board.

**Upper test frequency follows the highest internal frequency** (clock, PLL, SerDes). FCC
15.33(b) for unintentional radiators: < 108 MHz → 1 GHz; 108-500 MHz → 2 GHz; 500 MHz-1 GHz
→ 5 GHz; > 1 GHz → 5th harmonic or 40 GHz, whichever is lower. CISPR 32 uses a similar
tiered rule up to 6 GHz; confirm with the lab, since it decides whether you need > 1 GHz scans.

Typical EN 55035 immunity levels (confirm): ESD ±4 kV contact / ±8 kV air; EFT ±1 kV on AC
mains; surge ±1 kV line-line, ±2 kV line-earth on AC mains.

## 2. Design for the test (cheap now, expensive later)

- Every cable is an antenna: filter and reference I/O at the connector to chassis/ground;
  common-mode chokes on USB/Ethernet/power entry where needed.
- Edge rate, not clock frequency, sets the spectrum: slow edges (series R, drive strength,
  spread-spectrum clocking) where timing allows.
- Switching regulators: smallest hot loop, input filter sized for conducted limits, snubber
  footprint (RC) on the switch node, shielded inductors.
- ESD: TVS at the connector, path to ground short and before anything else; reset/IRQ lines
  filtered; firmware recovers (watchdog, re-init peripherals) instead of latching up.
- Leave footprints for fixes: ferrites (0 Ω), Y-caps, snubbers, shield clips.

## 3. Pre-compliance before the lab

- Near-field H-probe + spectrum analyzer (or a cheap SA like tinySA) to find hot spots;
  relative comparison before/after a fix, not absolute limits.
- Common-mode current clamp on each cable: the best predictor of radiated emissions from cables.
  Rule of thumb (Ott): only ~5-8 µA of high-frequency CM current on a ~1 m cable fails FCC/CISPR
  Class B at 3 m; convert clamp readings with the probe's transfer impedance.
- Conducted: LISN + SA with a limiter; scan quasi-peak/average after a fast peak scan.
- Use CISPR 16 receiver settings so results compare with the lab: RBW 200 Hz (9-150 kHz),
  9 kHz (150 kHz-30 MHz), 120 kHz (30 MHz-1 GHz), 1 MHz above 1 GHz; quasi-peak/average below
  1 GHz, peak/average above. A peak scan under the QP/AV limit is a pass; above it, re-measure
  that frequency with the proper detector.
- Immunity: an ESD gun on contact points and coupling planes, in the configuration the lab will use.
- Test the real configuration: production firmware, all cables attached, worst-case mode.

## 4. Fixing a failure

1. Read the scan: frequency of each failing peak. Harmonic series → find the source clock or
   switcher (divide by the fundamental); broadband hump → switching edges or ringing.
2. Find the antenna: unplug cables one at a time, clamp-probe current on each; near-field the board.
3. Find the loop: the current path and its return. Fix at the source first (edge rate,
   loop area), then the path (filter, choke), then shielding last.
4. Change one thing at a time and re-measure; keep a log with frequencies and dB deltas.
5. Margins: aim for ≥ 6 dB under the limit at pre-compliance (setups differ between labs).

## Pitfalls

- Fixing with shielding what is a cable common-mode problem.
- Ferrites chosen by impedance at 100 MHz without checking DC-bias saturation.
- Ground "stitching" a split plane at one point and leaving signals crossing the gap.
- Treating a lab pass on one sample as done: production variation (parts, firmware) moves results.
- Changing a "pin-compatible" part (switcher, clock, MCU, ferrite) after certification without
  re-scanning: edge rates and spread-spectrum settings differ between vendors and revisions.

For product electrical safety (IEC 62368-1, LVD, insulation classes), see `electrical-safety`.
For the EU legal route (CE, DoC, technical file, RED/CRA, RoHS, WEEE/EPR), see `product-compliance-eu`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The applicable standards (with editions) and the upper test frequency are listed and
confirmed with the lab, pre-compliance with CISPR 16 detector/RBW settings shows ≥ 6 dB margin
on emissions in the worst-case configuration on more than one sample, and immunity tests show
the specified performance criterion (A/B/C) is met.
