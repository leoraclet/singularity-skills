# Schematic Sign-off Checklist

Itemized companion to `SKILL.md`. Tick each item or mark N/A with a reason. Distilled in part
from azonenberg/pcb-checklist (BSD-3-Clause) and the Memfault "Schematic Review Checklist for
Firmware Engineers"; rewritten and extended.

## Contents

- General
- Power entry and protection
- Regulators and rails
- Decoupling and analog supplies
- Clocks
- Digital interfaces
- High-speed / SerDes
- Analog signal chain
- MCU / SoC / FPGA
- Connectors and external world
- Manufacturing and test

## General

- [ ] Every IC's datasheet **and errata** read; errata workarounds applied
- [ ] Symbol pinout verified against the datasheet for the exact package/suffix
- [ ] Footprint pad numbering and exposed-pad net verified
- [ ] All parts available (not EOL/NRND), second source noted for critical parts
- [ ] Every part's temperature range ≥ product range
- [ ] Values include units, tolerance, voltage rating, dielectric/package where relevant
- [ ] ERC run; every warning read and resolved or justified
- [ ] No unintended net merges from duplicate labels; no single-node nets

## Power entry and protection

- [ ] Fuse/PTC/eFuse sized for normal max and fault current
- [ ] Reverse-polarity protection (series diode, P-FET ideal diode, or controller)
- [ ] TVS: standoff ≥ max normal input; clamp voltage ≤ downstream abs max at expected surge current
- [ ] Inrush limiting if large bulk capacitance (soft-start, hot-swap controller)
- [ ] Input capacitor ripple current and voltage rating checked
- [ ] Mains/HV: parts crossing the isolation barrier (transformer, optocoupler/isolator, Y-capacitors)
      safety-certified for the insulation grade the product standard (e.g. IEC 62368-1) requires;
      creepage/clearance noted for layout
- [ ] Automotive/industrial: load dump, cold crank, ISO 7637/IEC 61000-4-5 levels if applicable

## Regulators and rails

- [ ] Each rail: max load current with ≥ 20-30% margin
- [ ] Regulator input range covers min/max source incl. transients
- [ ] LDO dropout at min Vin, max current, max temperature
- [ ] LDO dissipation within package limit at max ambient
- [ ] Switcher: inductor value/I_sat/I_rms, output caps (effective C after DC bias), compensation per datasheet
- [ ] Output cap ESR within LDO/reference stability window
- [ ] Feedback divider: values give correct Vout incl. reference tolerance; current through divider ≫ FB pin bias
- [ ] Sequencing and power-good requirements of SoC/FPGA/DDR met
- [ ] No back-powering of unpowered ICs through IO/ESD diodes
- [ ] Load-monitoring current-sense resistors after the output caps; controller current-sense resistors exactly where the datasheet requires (often in the switch loop), Kelvin-routed
- [ ] Enable pins have a defined state (not floating)

## Decoupling and analog supplies

- [ ] Datasheet-recommended decoupling at every supply pin
- [ ] Bulk capacitance per rail and near connectors/loads with pulsed current
- [ ] Analog supply (AVDD, VREF) filtered (ferrite/RC) per datasheet
- [ ] Ferrites sized for DC current (impedance drops with DC bias) and not resonating with caps

## Clocks

- [ ] Crystal load caps computed: `C_L = (C1·C2)/(C1+C2) + C_stray` (C_stray ≈ 2-5 pF)
- [ ] Crystal drive level and ESR compatible with the oscillator: oscillator gain margin
      `gm / gm_crit ≥ 5` with `gm_crit = 4·ESR·(2πf)²·(C0 + C_L)²` (ST AN2867), using max ESR
- [ ] Oscillator jitter adequate for the use (MEMS oscillators have higher jitter. Check for SerDes/ADC clocks)
- [ ] Clock inputs on clock-capable pins (FPGA)

## Digital interfaces

- [ ] Pull-ups on all open-drain nets (I2C, interrupts, resets); value checked against rise time
- [ ] I2C addresses unique per bus; address pins strapped
- [ ] Bus recovery strategy if a slave holds SDA low
- [ ] UART TX/RX and RTS/CTS crossed correctly
- [ ] SPI mode and chip-select polarity; CS pulled inactive during reset
- [ ] Voltage levels compatible at every inter-IC net
- [ ] Series termination on fast edges / long traces where needed
- [ ] CAN: transceiver, 120 Ω termination at bus ends (split termination option), common-mode choke if EMC requires
- [ ] RS-485: termination, fail-safe biasing

## High-speed / SerDes

- [ ] Differential pair polarity and lane order (or polarity/lane swapping supported and planned)
- [ ] AC coupling caps where required by the standard, correct value
- [ ] Reference clock type/standard (HCSL, LVDS) matches receiver
- [ ] USB: correct D+/D−, VBUS detection, CC resistors (Type-C: 5.1 kΩ Rd for sink), ESD low-cap

## Analog signal chain

- [ ] Op-amp input common-mode range and output swing cover the signal (check "rail-to-rail" claims)
- [ ] GBW ≥ ~10-20× (noise gain × signal bandwidth); slew rate adequate
- [ ] Stable at the configured gain (decompensated parts) and capacitive load (isolation resistor)
- [ ] ADC driver can settle the sampling cap within acquisition time; anti-alias filter present
- [ ] Reference voltage source, accuracy and noise adequate; ratiometric where possible
- [ ] Input protection for signals from the outside world

## MCU / SoC / FPGA

- [ ] GPIO map: function, reset state, intended state; no double-booked peripherals/DMA/timers
- [ ] Alternate functions available on chosen pins (pin-mux table)
- [ ] Boot/strap pins correct and not disturbed by attached loads
- [ ] Reset circuit (pull, cap, supervisor) per datasheet; external devices safe while in reset
- [ ] Debug port (SWD/JTAG) accessible, not power-gated; UART console available
- [ ] Spare GPIOs broken out as test points
- [ ] Firmware can measure battery/rails/temperature it must manage
- [ ] Watchdog/brown-out strategy; crash logs can survive a reset (retained RAM/flash)
- [ ] Do not reuse JTAG/debug pins as GPIO unless the debug strategy allows it
- [ ] FPGA bank VCCIO vs. IO standards; configuration mode pins; unused-bank power per datasheet

## Connectors and external world

- [ ] Pinout matches the mating connector/cable (check mirroring, pin-1 orientation)
- [ ] ESD/TVS on every externally accessible signal; TVS working voltage ≥ max signal swing,
      capacitance within the interface budget (USB 2.0 HS, HDMI, Ethernet: sub-pF to few-pF parts)
- [ ] Connector current rating per pin with margin; enough ground pins
- [ ] Keying/polarization prevents mis-insertion or mis-insertion is survivable
- [ ] Shield connection strategy (chassis via RC/direct) decided

## Manufacturing and test

- [ ] Test points on every rail and key signals; programming/test fixture access
- [ ] DNP options marked; assembly variants documented
- [ ] Fiducials (asymmetric) and polarity markings planned for layout
- [ ] Board ID / revision readable by firmware (resistor strap or EEPROM)
