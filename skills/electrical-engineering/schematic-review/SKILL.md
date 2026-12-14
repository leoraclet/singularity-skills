---
name: schematic-review
description: Systematic review of electronic schematics before layout or fabrication — power tree, protection, decoupling, part ratings and derating, interfaces, MCU/FPGA pin usage, reset/boot/debug, and firmware-facing concerns. Use when reviewing or designing a schematic, netlist, KiCad/Altium/EasyEDA project, BOM, or reference design adaptation, or before ordering a PCB. Mots-clés FR — revue de schéma, relecture de schéma électronique, vérification avant routage, arbre d'alimentation, découplage, déclassement, protection, brochage du microcontrôleur, nomenclature (BOM), vérification avant fabrication, erreurs de conception
license: MIT
---

# Schematic Review

Most respins come from a handful of mistakes: wrong pinout/footprint, unstable or underrated
power parts, missing pull-ups/resets, and swapped interface signals. Review in passes, one
concern per pass, and record every finding with the net/refdes and the datasheet line it
depends on.

## Inputs to gather first

Schematic (PDF + netlist if possible), BOM with exact MPNs, datasheets **and errata** for every
IC, the requirements (input voltage range, load currents, environment, interfaces), and the
reference design each block was adapted from.

## Pass 1: power tree

1. Draw the tree: source → protection → each regulator → loads. For each rail, list max load
   current, sequencing needs, and tolerance needs.
2. For each regulator: input range at **min and max** source voltage; LDO dropout at min Vin and
   max temperature; LDO dissipation `(Vin_max − Vout)·I_max` vs. package thermal limit; switcher
   inductor/caps against the datasheet's design equations (see `power-supply-design`).
3. Output-cap stability: LDOs and references with an ESR/capacitance stability window; ceramic
   caps may be *too low* ESR for older LDOs.
4. Sequencing/power-good per IC datasheets (FPGA, SoC, DDR). Check no IO is driven into an
   unpowered device (back-powering through ESD diodes).
5. Power entry: fuse/eFuse, reverse-polarity protection, TVS sized for the source's transients,
   inrush limiting when bulk capacitance is large, hot-plug behavior.

## Pass 2: ratings and derating

| Part | Rule |
|---|---|
| Resistor | Dissipation ≤ 50% of rating; check voltage rating for high-voltage dividers |
| Ceramic cap | Voltage rating ≥ 1.5-2× applied; **DC-bias derating**: a 10 µF 6.3 V X5R at 5 V may give only ~3-4 µF. Use the vendor's curve |
| Electrolytic/polymer | Ripple-current rating at the actual frequency/temperature; lifetime vs. temperature |
| Inductor | I_sat ≥ 1.3× peak current (not average); I_rms rating for heating |
| MOSFET | V_DS margin ≥ 20-30% above worst-case incl. ringing; R_DS(on) at actual V_GS and hot (×1.5 at 100 °C); SOA for linear/hot-swap use |
| Diode/TVS | Reverse voltage margin; TVS standoff ≥ max normal voltage, clamp ≤ downstream abs max |
| Zener | Current at max Vin and min load; power at that current |
| Everything | Temperature range of every part ≥ product range |

## Pass 3: every IC, pin by pin

- Symbol pin numbers match **this package's** datasheet pinout (the top error source). Same for
  footprint pad numbering; check exposed/thermal pad net (not always GND).
- No floating inputs: unused pins per datasheet (tie, pull, or leave NC as specified).
  Enable/mode/address/strap pins in the intended state at power-up.
- Open-drain outputs have pull-ups; I2C pull-ups sized for bus capacitance and speed (typ.
  2.2-4.7 kΩ at 100-400 kHz; compute `t_r ≈ 0.85·R·C_bus` against the spec).
- Decoupling per datasheet at each supply pin, plus bulk per rail. Analog supplies filtered.
- Errata workarounds applied.

## Pass 4: interfaces and connectors

- Crossovers: UART TX→RX, RTS→CTS (vendors name these from either end); SPI MOSI/MISO
  (or COPI/CIPO); differential pair polarity (P/N) and lane order; USB D+/D−.
- **Connector pinout vs. the mating connector/cable**, including mirror image when the board
  flips or the connector is on the bottom.
- Level compatibility at every inter-chip net (V_OH/V_IH, V_OL/V_IL, 5 V tolerance). Auto-direction
  level shifters fail with strong external pull-ups.
- AC-coupling caps where the standard needs them (PCIe/SATA/high-speed SerDes TX); termination
  where required (CAN 120 Ω at both ends, RS-485, LVDS 100 Ω).
- ESD protection at every external connector, low capacitance on high-speed lines.

## Pass 5: MCU/FPGA and firmware-facing

- **GPIO map**: pin → function → reset-state → intended state → notes. Check no peripheral, DMA
  channel, or timer is double-booked, and that alternate functions are actually available on
  the chosen pins (check the pin-mux table, not just the pin name).
- Boot/strap pins (e.g. ESP32 GPIO0/2/12/15; STM32 BOOT0) in the right state at reset and not
  loaded by attached circuits.
- While the MCU is held in reset, its pins float or take reset defaults. Are motors, heaters,
  radios, and power switches held in a **safe state** by pulls? Reset line has the specified
  pull and capacitor.
- Debug port (SWD/JTAG + UART console) accessible without soldering, not power-gated in sleep;
  spare GPIOs/test points for scope timing.
- I2C addresses unique per bus (7-bit vs 8-bit notation!); bus recovery possible if a device
  holds SDA low after an MCU reset mid-transfer.
- Firmware can measure what it must manage (battery voltage, temperatures, rail power-good)
  and can turn off what it must turn off.
- FPGA: bank VCCIO matches the IO standards used; config pins and clock inputs on
  clock-capable pins.

## Pass 6: hygiene

Net names on all important nets; no single-pin nets or unintended net merges (check ERC, then
read every ERC warning; don't blanket-suppress). Values have units, tolerances, voltage ratings,
and dielectric (X7R, C0G) where it matters. DNP parts marked. Test points on rails and key
signals.

Full itemized checklist (open when doing a sign-off review):
[references/checklist.md](references/checklist.md).

## Reporting

Per finding: severity (**critical** = board won't work / damage / safety; **major** = spec
miss or reliability; **minor**), refdes/net, issue, evidence (datasheet section/page), fix.
State what you couldn't verify (e.g. "no datasheet for U7 provided"). Never assert a pinout
or rating from memory. Read it from the datasheet or mark it unverified.

Running ERC, exporting netlists/BOMs, and tool-side fixes: `kicad` (kicad-cli `sch erc`), `altium-designer` (Validate Project, ActiveBOM).

For logic thresholds, level shifters, pull-up sizing, crystals and reset supervisors, see `digital-logic-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

All six passes are recorded with every finding as severity + refdes/net + datasheet evidence +
fix; every IC's pinout was checked against the datasheet of the exact orderable part; ERC
warnings are resolved or justified one by one; and the report lists what could not be
verified. Critical findings are fixed or explicitly accepted before layout/fab release.
