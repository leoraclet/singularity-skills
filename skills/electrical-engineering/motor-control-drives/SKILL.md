---
name: motor-control-drives
description: Designing and tuning electric motor drives — choosing brushed DC, stepper, BLDC/PMSM, or servo; sizing motors from torque, speed, and thermal limits; H-bridge and three-phase inverter power stages, gate drivers and dead time; current sensing; field-oriented control (Clarke/Park, cascaded current-speed-position loops); sensorless and encoder feedback; stepper drivers; regenerative braking and bus protection. Use when selecting or sizing a motor, designing a motor driver board, implementing or tuning FOC or a servo loop, or debugging a drive that overheats, stalls, vibrates, or trips. Mots-clés FR — moteur électrique, commande de moteur, variateur, moteur pas à pas, moteur brushless, pont en H, onduleur triphasé, commande vectorielle (FOC), asservissement, driver de grille, dimensionnement du moteur, surchauffe, codeur
license: MIT
---

# Motor Control and Drives

Loop tuning theory is in `control-systems`; power-stage layout in `pcb-layout`; MOSFET/driver
selection from datasheets in `datasheet-component-selection`.

## 1. Pick the motor type

| Type | Use when | Watch |
|---|---|---|
| Brushed DC | Cheap, simple speed control | Brush wear, EMI; H-bridge PWM ≥ 20 kHz to stay inaudible |
| Stepper | Open-loop positioning at low speed, light loads | Torque falls with speed; missed steps are silent without an encoder; mid-band resonance |
| BLDC/PMSM | Efficiency, power density, speed | Needs commutation (Hall, encoder, or sensorless) |
| Integrated servo | Fastest path to a working closed-loop axis | Cost, vendor protocol |

## 2. Size from the load

- Torque budget: load + friction + acceleration (`T = J_total·α`) with margin (≥ 1.5-2×);
  speed at the load; duty cycle → **RMS torque** sets continuous thermal rating, peak torque
  sets the peak current rating.
- Gearing: reflected inertia `J_load/N²`; aim for load-to-motor inertia ratio ≲ 10:1 for
  responsive servo axes. More ratio = more torque, less speed, more backlash, less backdrivability.
- `T = Kt·I`; Kt and Kv are reciprocal in SI (`Kt ≈ 60/(2π·Kv)` with Kv in rpm/V), but datasheet
  conventions differ (RMS vs peak, line-line vs phase), so use the datasheet's Kt.
- Bus voltage ≥ back-EMF at top speed (`Ke·ω`) plus headroom for current control.

## 3. Power stage

- Half-bridges with gate driver (bootstrap needs a minimum low-side on-time; charge pump for 100% duty).
  Size bootstrap C_boot ≥ ~10× the MOSFET gate capacitance (from Q_g/V_GS) and the driver's
  VDD cap ≥ ~10× C_boot; check droop over the longest high-side on-time incl. leakage.
- Gate driver: Miller clamp or negative turn-off bias against dv/dt-induced turn-on (mandatory
  practice for SiC); separate gate resistors for turn-on/turn-off to trade EMI vs loss.
- **Dead time** to prevent shoot-through; too much distorts current at low speed. Measure the
  switch node with a proper probe (short ground spring).
- Current sensing: inline phase shunts (best) or low-side shunts (sample at PWM center, when low
  switches conduct); amplifier bandwidth and common-mode range per topology; Kelvin connections.
  Low-side shunts need a minimum low-side on-time (amp settling + ADC sample) that caps the
  modulation index: at high duty reconstruct the third phase from the other two (sum = 0) or
  use a single-shunt scheme with shifted PWM.
- Long motor cables: reflected waves can double the voltage at the motor terminals at fast
  dv/dt; add dv/dt or sine filters or slow the edges, and use motors rated for inverter duty.
- Protection: overcurrent comparator with hardware shutdown in µs (firmware is too slow),
  undervoltage lockout, overtemperature, bus overvoltage.
- **Regeneration**: decelerating motors pump energy into the DC bus. Batteries may absorb it
  (if the BMS allows charge current); power supplies can't: add a brake chopper/resistor or
  enough bulk capacitance, and limit deceleration.

## 4. Field-oriented control (BLDC/PMSM)

1. Measure phase currents synchronously with PWM → Clarke (abc→αβ) → Park (αβ→dq) with rotor angle.
2. PI on `Id` (target 0 below base speed; negative for field weakening) and `Iq` (torque).
3. Inverse Park → SVPWM.
4. Cascade: current loop fastest (bandwidth roughly PWM/10-20), speed loop ~5-10× slower,
   position loop slower still. Tune inner loops first, with the motor clamped or unloaded.
5. Angle: encoder offset calibrated (align to a d-axis current); sensorless observers fail near
   zero speed (open-loop start or high-frequency injection).

Open-source references: SimpleFOC, VESC, moteus, ODrive (older firmware).

## 5. Steppers

Set current to the motor rating (not higher), use microstepping for smoothness (it does not add
positional accuracy under load), choose decay mode / driver mode (e.g. Trinamic StealthChop for
quiet low speed, SpreadCycle for torque), ramp acceleration; add an encoder or stall detection
where missed steps matter.

## 6. Regulatory and safety (verify current editions)

Drives: IEC 61800-5-1 (electrical safety), IEC 61800-3 (EMC of power drive systems), IEC
61800-5-2 functional safety (Safe Torque Off is the common hardware feature: removes gate drive
through a path independent of firmware). EU motors: Ecodesign Regulation (EU) 2019/1781 (amended by (EU) 2021/341)
sets minimum IE classes: IE3 for most 0.75-1000 kW motors, IE4 for 75-200 kW since July 2023;
VSD losses must not exceed the IE2 level.
Mains-fed or > 60 V DC buses are lethal: bus capacitors stay charged after power-off (measure
before touching, bleed resistor), and the switch node needs differential or isolated probes.

## 7. Debugging

| Symptom | Check |
|---|---|
| Hot motor at light load | Wrong angle offset (current in d-axis), PWM too low (ripple), overly aggressive loop gains |
| Hot MOSFETs | Slow gate edges, shoot-through (dead time), insufficient copper, Rds(on) at temperature |
| Vibration/noise | Loop gains, encoder resolution/noise, resonance, current sampling misaligned with PWM |
| Trips on deceleration | Bus overvoltage from regen |
| Random resets | Ground bounce from the power stage into logic; separate return paths |
| Distorted current / torque ripple at low speed | Dead-time voltage error (compensate in firmware), shunt sample window too short |
| High-side won't stay on | Bootstrap droop: C_boot too small, refresh pulses missing at high duty |

For integrating drives with PLCs, fieldbuses and safety PLCs, see `industrial-automation-plc`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Motor and gearing meet RMS and peak torque with margin, overcurrent protection trips in
hardware within µs (verified by a shorted-phase or stalled-rotor test at reduced bus voltage),
inner loops are tuned before outer ones with measured current-loop step response, and the
drive passes a thermal run at worst-case duty and a deceleration test without bus overvoltage.
