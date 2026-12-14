---
name: rf-design
description: RF and high-frequency engineering — transmission lines and impedance matching, Smith chart/S-parameters, antennas and layout, link budgets, RF front-end components, and measurements with VNA/spectrum analyzer. Use when designing or debugging a radio, antenna, matching network, or RF PCB (Wi-Fi, BLE, LoRa, cellular, GNSS), computing a link budget or range, or working with S-parameters, dBm, or impedance. Mots-clés FR — radiofréquence, conception RF, antenne, adaptation d'impédance, abaque de Smith, paramètres S, bilan de liaison, portée, ligne de transmission, analyseur de réseau vectoriel (VNA), analyseur de spectre, Wi-Fi, LoRa
license: MIT
---

# RF Design

## Core relations

- dBm = 10·log10(P/1 mW); 0 dBm = 1 mW; +30 dBm = 1 W; −174 dBm/Hz is thermal noise at 290 K.
- When is a trace a transmission line? When its length > ~λ/10 (or the rise-time rule: length
  > ~1/6 of the edge's spatial extent). λ in FR4 ≈ c/(f·√ε_eff), ≈ 70 mm at 2.4 GHz for
  microstrip (ε_eff ≈ 3.3).
- Mismatch: `Γ = (Z_L − Z_0)/(Z_L + Z_0)`, return loss = −20·log|Γ|, VSWR = (1+|Γ|)/(1−|Γ|).
  VSWR 2:1 ≈ RL 9.5 dB ≈ 11% power reflected (0.5 dB mismatch loss).

## Link budget

`P_rx = P_tx + G_tx − L_cable,tx − FSPL − L_other + G_rx − L_cable,rx`,
`FSPL(dB) = 20·log10(d_km) + 20·log10(f_MHz) + 32.44`.
Sensitivity = −174 + 10·log10(BW) + NF + SNR_required. Margin = P_rx − sensitivity; plan
10-20 dB for fading (more indoors/multipath, body loss ~3-10 dB for wearables). Every 6 dB
halves (free-space) range.

**EIRP** = P_tx + G_ant − losses is what regulators limit (examples to confirm for the band:
2.4 GHz ISM under ETSI EN 300 328 ≤ 20 dBm EIRP; FCC 15.247 ≤ 30 dBm conducted with ≤ 6 dBi
antenna before derating). A higher-gain antenna can make a compliant radio non-compliant.

Antenna **efficiency** (radiated/accepted power), not just S11, sets range: a chip antenna on a
small ground plane may be 20-50% efficient (−3 to −7 dB) with a perfect match. Judge in-product
performance by TRP/TIS in a chamber, or relative conducted vs radiated comparisons.

Receiver noise figure: **first stage dominates** (Friis): `F = F1 + (F2−1)/G1 + …`. Put the LNA
(low NF, enough gain) before lossy parts; loss before the LNA adds directly to NF.

## Matching

- Match on a VNA, at the actual board, with the actual enclosure and nearby objects (hand,
  battery, plastic detune antennas).
- L-network matches with 2 parts; pi/T networks give bandwidth control and harmonic filtering.
  Leave a pi pad footprint (series 0 Ω + 2 DNP shunts) on every antenna feed for tuning.
- Use RF-rated parts (high-Q, self-resonant frequency well above the operating band; C0G caps,
  wirewound/multilayer RF inductors), in the smallest practical package (0402/0201).
- Calibrate the VNA at the reference plane (SOLT at the cable end, then port extension/
  de-embed to the pad).

## RF PCB layout

- 50 Ω lines: grounded coplanar waveguide or microstrip **computed for your stackup** (fab
  calculator), solid ground directly underneath, ground vias along both sides of CPWG
  (spacing ≤ λ/20).
- Follow the chip/module vendor's reference layout and antenna keep-out **exactly**; chip
  antennas need the specified ground clearance and ground-plane size. Ground plane length
  is part of a monopole antenna.
- Keep RF traces short, no stubs, no vias in the RF path unless needed (and then with
  ground vias next to them). Shield cans over the front-end; shielding fence vias.
- Separate the RF section from switching regulators and digital clocks; filter supply into
  the RF section (ferrite + caps; check SRF).

## Front-end parts

PA linearity (P1dB, OIP3, for OFDM modulations keep back-off from P1dB), LNA NF and gain,
filters/SAW (insertion loss, rejection at known interferers), switches (isolation, power
handling), baluns for differential chip outputs. Harmonics and spurs must meet the
regulatory mask (FCC Part 15, ETSI EN 300 328, etc.). A harmonic filter is often needed.

## Measurement and debug

| Tool | For |
|---|---|
| VNA | S11 (match), S21 (filters, loss), antenna tuning |
| Spectrum analyzer | Output power, harmonics, spurs, occupied BW, phase noise (set RBW/VBW appropriately) |
| Near-field probes | Locating emission sources on the board |
| Conducted test | Test via a u.FL/coax pigtail before testing radiated |

Debug common failures: short range → measure conducted power first, then antenna match
in-situ, then desense (the receiver noise floor rising when the MCU/display/switcher is
active; compare sensitivity with these on/off). Frequency error → crystal load caps / ppm
budget (BLE ±50 ppm, LoRa tighter for narrow BW).

## Regulatory

Pre-certified modules save certification cost only if you follow their integration rules
(antenna type/gain, layout, trace; FCC modular rules in KDB 996369); the host still needs
unintentional-radiator (Part 15B / EN 55032) and, in the EU, EN 301 489 EMC and RED
cybersecurity (Delegated Reg. (EU) 2022/30, EN 18031-1/-2/-3, applies since 1 Aug 2025) for
connected products; it is repealed from 11 Dec 2027 when the Cyber Resilience Act takes over
(Delegated Reg. (EU) 2026/339; verify current on EUR-Lex). Plan pre-compliance scans before formal testing.

Choosing an IoT link (BLE, Thread, LoRaWAN, NB-IoT) and EU 868 MHz duty-cycle limits: see `iot-connectivity`.
For receiving, recording, and decoding real signals with SDR hardware (and the legal limits on transmitting), see `software-defined-radio`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Link budget with fade margin closes at the required range; the antenna match is measured
in the final enclosure (S11 ≤ −10 dB across the band, or per the vendor); conducted output
power, harmonics, and spurs meet the regulatory limits with margin; desense with all
on-board noise sources active is measured and within budget; and frequency error over
temperature is within the radio standard's tolerance.
