---
name: battery-systems
description: Designing safe battery-powered products — choosing chemistry (Li-ion, LiFePO4, NiMH, primary cells), pack configuration, charging profiles and temperature limits, protection circuits and BMS, cell balancing, fuel gauging, power-path design, inrush and precharge, and transport and safety certification (UN 38.3, IEC 62133). Use when designing a battery-powered device or pack, selecting a charger, BMS, or fuel-gauge IC, estimating runtime, or debugging charging, capacity, or shutdown problems. Also for how long a device lasts on batteries, cells in series or parallel (18650, AA), mAh and average current. Mots-clés FR — batterie, accumulateur, pack de batteries, chargeur, gestion de batterie (BMS), équilibrage des cellules, jauge de charge, autonomie, lithium-ion, protection, certification transport, circuit de charge, piles, pile 18650, cellules en série, combien de temps tient l'appareil, durée de fonctionnement, capacité en mAh, consommation moyenne
license: MIT
---

# Battery Systems

Lithium cells store enough energy to start fires: protection is not optional, and the cell
datasheet is the authority for every limit below (`datasheet-component-selection`).

## 1. Chemistry

| Chemistry | Nominal / charge voltage | Notes |
|---|---|---|
| Li-ion (NMC/NCA/LCO) | 3.6-3.7 V / 4.2 V (some 4.35-4.4 V) | High energy; strict voltage limits |
| LiFePO4 (LFP) | 3.2 V / 3.6-3.65 V | Safer, long cycle life, flat curve (hard to gauge by voltage) |
| NiMH | 1.2 V | Charge termination by −ΔV/dT/dt, tolerant |
| Primary (alkaline, Li-SOCl2, CR2032) | various | Not rechargeable; coin cells sag under pulse loads (add a buffer capacitor) |

## 2. Charging Li-ion / LFP

- CC/CV: constant current (often 0.5-1 C, per datasheet) to the charge voltage, then constant
  voltage until current falls to the termination level (~C/10-C/20).
- **Temperature**: typically no charging below 0 °C (lithium plating) or above ~45 °C, and
  reduced current/voltage in the cool (~0-10 °C) and warm (~45 °C) bands per JEITA; use an
  NTC on the cell (not on the PCB near the charger) and a charger with JEITA support.
  Discharge range is wider, but capacity and pulse capability collapse below ~0 °C.
- Charge-voltage accuracy matters: ≤ ±0.5% (≈ ±20 mV at 4.2 V) over temperature; +50 mV
  per cell measurably shortens life and eats into the protector's OV margin.
- Lower charge voltage (e.g. 4.1 V) trades capacity for cycle life.
- Power path: system load runs from input while charging (charger IC with power-path, or ideal-diode ORing) so a dead battery doesn't block boot.

## 3. Protection and BMS

- Every pack: overvoltage, undervoltage, overcurrent and short-circuit protection (protector IC +
  back-to-back MOSFETs), plus a fuse or PTC as a last resort.
- Protection layers are independent: charger regulation → primary protector → (multi-cell or
  high-energy packs) a **secondary OV protector** that blows a three-terminal chemical fuse.
  Thresholds nest: charge voltage < protector OV < cell abs max; protector UV ≥ cell minimum.
- Short-circuit trip must clear before the MOSFETs exceed SOA (µs-range delay) and at the
  lowest cell temperature's higher internal resistance.
- Series packs: per-cell voltage monitoring and **balancing** (passive bleed is standard);
  only combine matched cells at the same state of charge.
- Large packs: precharge resistor before closing the main contactor to limit inrush into bus
  capacitors; contactors/MOSFETs rated for the DC break current.
- Thermal: sensors on cells, derate or cut off on temperature; spacing and venting in the enclosure.

## 4. Runtime and gauging

- Runtime ≈ usable capacity / average current, derated for temperature, discharge rate, aging
  (plan for ~80% capacity at end of life), and the cutoff voltage your regulator needs.
- Measure average current with a real profile (sleep + bursts) using a power analyzer or shunt
  logger, not datasheet typicals (`low-power-embedded`).
- Gauging: voltage-only is crude (useless for LFP's flat curve); coulomb counting + OCV
  correction (fuel-gauge ICs) for accurate percent.

## 5. Certification and handling

Facts below move yearly: verify against the current edition before relying on them.

- **Transport**: UN 38.3 testing for every cell and pack design, and a UN 38.3 **test summary**
  available through the supply chain. Air (IATA DGR): Li-ion shipped alone (PI 965) at ≤ 30%
  state of charge; from 1 Jan 2026 also Li-ion packed with equipment (PI 966) above 2.7 Wh;
  recommended for batteries contained in equipment (PI 967). Plan firmware/factory steps to
  ship at the required SoC.
- **Safety**: IEC 62133-2 for portable Li cells/packs; IEC 62368-1 (Annex M) for batteries in
  ICT/AV equipment; IEC 62619 for industrial; UL 2054/UL 1642/UL 2271 for US markets.
- **EU Batteries Regulation (EU) 2023/1542**: portable batteries in products must be
  removable and replaceable by the end user with commercially available tools from
  18 Feb 2027 (Article 11, with derogations; see the Commission guidelines); general labelling
  from 18 Aug 2026, QR code and battery passport (EV, LMT, industrial > 2 kWh) from 18 Feb 2027. Decide
  enclosure and cell attachment (no glue-only fixing) early.
- Use cells from reputable makers with datasheets and test reports; buy from authorized
  channels (counterfeit cells overstate capacity and lack protection).
- Store at ~30-50% charge; never ship damaged or swollen cells.

## Debugging

| Symptom | Check |
|---|---|
| Shuts down under load at mid charge | Voltage sag from internal resistance; cold; protector overcurrent threshold too low |
| Never reaches full | Termination current too high, charge voltage set low, thermal throttling |
| Won't charge | NTC out of range (cold/hot or missing), protector latched after deep discharge (needs wake-up) |
| Capacity drops fast | High charge voltage, heat, high C-rate, deep cycles |
| Gauge % jumps or wrong | Gauge not learned (needs a full charge/discharge cycle), wrong chemistry ID/profile, sense resistor tolerance |

For lab safety when building and testing packs, and product safety classes, see `electrical-safety`.
For Batteries Regulation dates, CE/DoC and French battery EPR, see `product-compliance-eu`.
For LiFePO4 banks in solar and off-grid installations (sizing, BMS integration, fusing), see `solar-energy-systems`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Chemistry limits from the cell datasheet are enforced in hardware (voltage, current, temperature),
charging is temperature-qualified (verified with the NTC at cold and hot limits), protection
thresholds nest correctly and trip in a fault-injection test (OV, UV, short), runtime is
measured with a real load profile, and the shipping (UN 38.3, air SoC) and safety
certifications for the target markets are identified with their current editions.
