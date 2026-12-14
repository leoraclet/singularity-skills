---
name: solar-energy-systems
description: Residential and off-grid solar PV — sizing, choosing panels, inverters, string design (cold Voc, MPPT window), LiFePO4 batteries and BMS, off-grid MPPT charge controllers, DC/AC protection, plug-in balcony kits, monitoring, and the French framework (autoconsommation, Enedis connection and CACSI, EDF OA tariff, TVA, déclaration préalable, NF C 15-100, UTE C 15-712). Use when sizing or designing a solar installation, checking a string against an inverter, choosing a battery or charge controller, reviewing an installer quote, wiring an off-grid van or cabin system, connecting PV to the grid in France, or monitoring production. Mots-clés FR — panneaux solaires, photovoltaïque, onduleur, autoconsommation, vente du surplus, raccordement Enedis, kit plug-and-play, installation autonome (site isolé), régulateur MPPT, dimensionnement, devis d'installateur, batterie solaire, production d'électricité
license: MIT
---

# Solar Energy Systems

**DC from PV cannot be switched off in daylight and DC arcs do not self-extinguish.** Grid-
connected AC work, the AC connection to the consumer unit, and any install that needs a
Consuel certificate belong to a qualified electrician; roof work needs fall protection. The
user can do the design, quote review, low-voltage (≤ 48 V) off-grid wiring, and monitoring.
Battery cell-level design: `battery-systems`. Converter design: `power-supply-design`.

## 1. Sizing (grid-tied, self-consumption)

1. **Consumption data first**: download the Linky load curve (30-min, from the Enedis customer
   account) for ≥ 12 months. Extract the daytime base load (kW between 10 h and 16 h), annual
   kWh, and shiftable loads (water heater, EV, heat pump, washing).
2. **Yield**: PVGIS (EU JRC) for the exact site, tilt, azimuth, horizon; it gives kWh/kWp per
   month. France orders of magnitude: ~1000-1150 kWh/kWp/yr north, ~1300-1500 south (check
   PVGIS, not this).
3. **Size to self-consume**: with near-zero surplus value (§6), size so that midday summer
   production roughly matches daytime load + what can be shifted. Self-consumption rate
   without control ~25-40 %; with a hot-water diverter/router, timers, EV charging on surplus
   50-70 %. Simulate hour by hour (PVGIS hourly + load curve) rather than guessing.
4. **Battery** only if the simulation shows evening load the battery can absorb daily;
   value it on kWh shifted/yr × (import price) vs cost per cycle. Usually a water-heater
   diverter pays before a battery.
5. Off-grid / van / cabin: size for the **worst month** (December PVGIS), daily load × days
   of autonomy (2-5) / usable DoD (LFP 0.8-0.9) = battery kWh; array kWp = daily kWh /
   (worst-month peak sun hours × 0.7-0.8 system factor). Add a generator or accept winter
   deficits rather than tripling the array.

## 2. Architecture choice

| Situation | Choice |
|---|---|
| Shading, several roof faces, small system, DIY-friendly | Micro-inverters (one per 1-2 panels; AC on roof) |
| One clean roof face, cheapest per kWp | String inverter (1-2 MPPTs) |
| Partial shading on a string system | Optimisers (or split strings per MPPT) |
| Battery planned now or later | Hybrid inverter (check battery voltage class: HV 100-500 V vs LV 48 V) |
| Off-grid ≤ ~1.5 kW load | 12/24 V with MPPT charge controller + inverter-charger |
| Off-grid larger | 48 V system (lower current, smaller cables, fuses) |

DC/AC ratio 1.1-1.3 is normal (clipping losses small). Same orientation and tilt on each MPPT
input; never mix panel models in a string.

## 3. String design (check against the inverter or charge controller)

Use datasheet values: Voc, Vmp, Isc, Imp at STC, temperature coefficients (β_Voc ≈ −0.25 to
−0.30 %/K for modern cells).

1. **Max voltage (cold)**: `Voc_max = N × Voc × (1 + β_Voc × (T_min − 25))`, T_min = site
   record low (lowland France often −10 °C; mountains −20 °C or lower). Must be under inverter/
   controller **max DC input** and under module max system voltage. This is the failure that
   destroys controllers on the first frosty sunny morning.
2. **MPPT window, hot**: `Vmp_hot = N × Vmp × (1 + β_Vmp × (T_cell_hot − 25))`, T_cell_hot
   ≈ ambient max + 30-35 K (≈ 70 °C). Must stay above MPPT min (and above battery voltage +
   margin for a buck MPPT controller; ~ +5 V or per datasheet).
3. **MPPT window, cold**: Vmp_cold below MPPT max for full tracking.
4. **Current**: Isc × parallel strings ≤ MPPT max short-circuit input; bifacial panels add
   rear gain to Isc.
5. **Parallel strings**: string protection is required when Nc > 1 + I_RM / Isc_STC (Nc =
   parallel strings, I_RM = module max series fuse rating; usually from 3 strings up). Then
   fit gPV fuses (IEC 60269-6) in both poles, 1.4 × Isc_STC ≤ In ≤ I_RM in France (UTE C 15-712-1);
   IEC 62548-1 is paraphrased by fuse makers as 1.5 × Isc_STC ≤ In ≤ 2.4 × Isc_STC and ≤ I_RM.
   Check the edition in force and the inverter maker's string-fusing note.
6. Cables: PV1-F / H1Z2Z2-K, sized for 1.25 × Isc and ≤ 1-3 % voltage drop; MC4-type
   connectors of the **same make on both halves** (cross-mated connectors are a top fire
   cause); keep + and − runs together to limit loop area (lightning induction).

## 4. Batteries (LiFePO4) and BMS

- LFP: 3.2 V nominal, charge 3.45-3.6 V/cell (absorb low, ~3.45-3.5 V, for longevity), float
  ~3.35-3.4 V or none, cutoff ~2.8-3.0 V. 16S = 51.2 V nominal ("48 V").
- BMS must cut **charge below 0 °C** (lithium plating) and on over-voltage, under-voltage,
  over-current, over-temperature; prefer a BMS that talks CAN/RS485 to the inverter (closed-
  loop) over voltage-only control. Check the inverter's battery compatibility list.
- Main fuse at the battery positive, rated for the battery's **short-circuit current** (class
  T or NH for large LFP banks; ANL/MEGA fuses can't interrupt tens of kA), plus a battery
  isolator. Precharge capacitive inverter inputs before closing the isolator.
- Location: fire-resistant surface, not in a bedroom or escape route, within the temperature
  range; tell the home insurer. Large lead-acid banks need ventilation (hydrogen).
- DIY cell packs: grade-A matched cells, compression fixture per cell maker, top-balance
  before assembly; otherwise buy a certified rack battery (IEC 62619).

## 5. Protection and earthing (grid-tied, per UTE C 15-712 guides)

| Item | Rule |
|---|---|
| DC isolator | DC-rated switch-disconnector (DC-PV2), ≥ Voc_max and ≥ 1.25 Isc, accessible near the inverter |
| AC side | Dedicated circuit, breaker per inverter max current, RCD type as the inverter manual requires (type A typical; type B if the inverter can inject DC fault current without isolation) |
| Surge protection | Type 2 SPD on DC (near inverter, and near panels if cable long) and on AC; required/recommended per lightning density and cable length criteria in the guide |
| Earthing | Bond module frames and rails with a dedicated equipotential conductor to the main earth terminal (size per guide, typically ≥ 6 mm² Cu); keep it close to DC cables |
| Labelling | Dual-supply warning at the consumer unit and meter, DC warning at the isolator, schematic posted |
| Anti-islanding | Inverter certified to the grid code (VDE-AR-N 4105 / EN 50549-1 settings for France) |

Off-grid 12-48 V: fuse every conductor leaving the battery bus, size cable for current and
≤ 3 % drop, separate PV breaker before the controller, earth per UTE C 15-712-2.

## 6. France: regulation and money (information, not legal/tax advice; verify current)

- **Two modes**: (a) self-consumption **without injection** — sign a CACSI with Enedis
  (declaration required even without injection, whatever the power; Linky meter needed);
  (b) self-consumption **with surplus sale** — Enedis connection request (≤ 36 kVA portal),
  then purchase contract with EDF OA (or a market buyer).
- **Tariff (S21 order, amended 1 June 2026, for requests from 5 June 2026)**: surplus
  purchase 1.1 c€/kWh for ≤ 100 kWc over 20 years, paid only in hours with spot price ≥ 0;
  the **prime à l'autoconsommation is abolished** for new requests; total sale is no longer
  supported (surplus sale only). Consequence: design
  for self-consumption; surplus sale is near-symbolic. Check photovoltaique.info and EDF OA.
- Connection with injection: Enedis sends a proposition de raccordement (PDR) and an access/
  operation contract (CAE); EDF OA contract is optional (20 years, annual invoicing on its
  portal); producers pay a TURPE injection component. Tariff eligibility requires an installer
  with a valid qualification/certification (RGE QualiPV recommended); DIY installs can still
  self-consume via CACSI.
- Civil liability insurance covering the installation is mandatory per service-public; update
  the home policy. Surplus income is income-tax exempt only for ≤ 3 kWc (and other conditions).
- **TVA**: 5.5 % for ≤ 9 kWc residential since 1 Oct 2025 only if modules meet the carbon and
  other criteria of the arrêté of 8 Sept 2025 (CGI ann. IV art. 30-0 E: module carbon
  footprint < 530 kgCO₂eq/kWc, cell silver < 14 mg/W, lead < 0.1 %, cadmium < 0.01 %; few
  products qualify); otherwise the standard rate; a battery in the same job (not accessory)
  puts the whole quote at 20 %. Check the installer's justification
  (BOFiP BOI-TVA-LIQ-30-20-97).
- **Urbanisme**: roof panels change the exterior → **déclaration préalable** at the mairie
  (stricter near monuments historiques / protected sites: ABF opinion). Ground-mounted: low
  height and under 3 kWc is generally formality-free; ≥ 3 kWc needs a DP. Check the PLU first.
- **Consuel** attestation of conformity is generally needed before Enedis commissions an
  injecting install or a new circuit; confirm with the installer and Consuel.
- **Standards**: NF C 15-100 (2024 edition, in force since Sept 2025) + UTE C 15-712-1 (grid-
  tied), -2 (off-grid with storage), -3 (grid-tied with storage).
- **Plug-in / balcony kits**: contested. The 2024 NF C 15-100 tightens rules on generators on
  socket circuits; a ministerial answer (26 May 2026) announced no derogation and points to the
  ADEME plug & play guide. Safe practice: dedicated circuit and dedicated outlet with its own
  breaker and 30 mA RCD, never a power strip, respect the guide's power limit, declare to
  Enedis (CACSI), tell the insurer.

## 7. Monitoring and Home Assistant

- Prefer local APIs: SunSpec Modbus TCP (Fronius, SMA, many hybrids), Enphase Envoy local
  token API, OpenDTU/AhoyDTU for Hoymiles micro-inverters, Victron Venus OS (MQTT/Modbus),
  BMS via ESPHome or vendor integration. Avoid cloud-only gear.
- Linky TIC (téléinfo) via an ESPHome/TIC dongle gives real-time import/export for diverters.
- Home Assistant Energy dashboard (grid import/export, solar, battery) + automations for
  surplus (water heater, EV via evcc). Alert on zero production on a sunny day (string fault).
- Yearly: compare kWh/kWp with PVGIS; over 10-15 % shortfall → inspect shading, soiling,
  failed strings, inverter errors; thermal camera on connectors.

## Traps

| Trap | Fix |
|---|---|
| String Voc computed at 25 °C | Recompute at record low; controller dies on cold mornings |
| Sizing to annual kWh with no surplus value | Size to daytime load; hourly simulation |
| Mixed MC4 brands | Same-brand pairs, proper crimp tool |
| Undersized battery fuse / cable | Fuse for battery short-circuit current; cable to fuse rating |
| Charging LFP below 0 °C | BMS low-temp charge cutoff or heated battery |
| Quote assumes old prime/tariff | Recheck with current S21 order and TVA criteria |
| Cloud-only monitoring | Pick inverters with a local API |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Sizing rests on real load data and PVGIS for the site; each string passes Voc_max at record
low, MPPT window hot and cold, and current limits; battery has BMS low-temperature cutoff and a
correctly rated main fuse; protection list (§5) is complete; the French path (CACSI or surplus
contract, DP, Consuel, installer qualification, TVA rate) is confirmed against current official
sources; and monitoring shows production within ~10 % of PVGIS after the first months.
