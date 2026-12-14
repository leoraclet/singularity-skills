---
name: drones-uav
description: Building, configuring and flying multirotor and fixed-wing drones (UAV) — frame, motor, propeller, ESC and battery matching, flight controllers and firmware (Betaflight, INAV, ArduPilot, PX4), PID and filter tuning with Blackbox, GPS and compass setup, radio links and telemetry (ExpressLRS, EdgeTX, MAVLink), FPV video, LiPo safety, failsafes, and EU/France rules (EU 2019/947, C-class labels, AlphaTango, signalement électronique, remote ID, Géoportail no-fly map). Use when designing or building a drone or FPV quad, choosing parts, configuring flight-controller firmware, tuning a quad that oscillates or drifts, setting up return-to-home or failsafe, planning a mission, LiPo handling, or checking if a flight is legal in France. Mots-clés FR — drone, quadricoptère, multirotor, aile volante, drone FPV, contrôleur de vol, réglage PID, batterie LiPo, retour automatique à la maison, panne de liaison radio, réglementation drone France, AlphaTango, signalement électronique, catégorie ouverte
license: MIT
---

# Drones and UAV

**Props off for any bench work, USB connection, firmware flash, or config change.** Most
drone injuries happen on the bench, not in the air. Every flight must be legal (§7): check
the category, registration, and the no-fly map before arming. Mechanical/actuator basics:
`robotics-mechatronics`; control theory behind PIDs and filters: `control-systems`; pack
design: `battery-systems`.

## 1. Pick the platform and firmware

| Goal | Platform | Firmware |
|---|---|---|
| Freestyle / racing FPV (acro, manual) | 5" quad (3-3.5" for cinewhoop/sub-250 g) | Betaflight |
| Long-range FPV with GPS rescue, fixed-wing FPV | 7-10" quad or flying wing | INAV (or Betaflight GPS rescue for quads) |
| Autonomous missions, mapping, payloads, VTOL, boats/rovers | Any frame | ArduPilot (largest feature set) or PX4 (research, ROS 2 / uXRCE-DDS) |

Current lines (check current): Betaflight 2026.x (calendar versions, web configurator),
INAV 9.x, ArduPilot 4.7.x, PX4 1.18, ExpressLRS 4.x, EdgeTX 2.12. Match configurator and
firmware versions; read the release notes' breaking changes before upgrading, and dump/
back up the config (`diff all` in Betaflight CLI, parameter file in ArduPilot) first.

## 2. Power system matching

1. **All-up weight (AUW)** estimate: frame + electronics + camera + battery + payload.
2. **Thrust-to-weight** (total max static thrust / AUW): ≥ 2:1 minimum for camera/mapping
   (hover ~50 % throttle, poor wind margin below that), 3-4:1 cruising/long range,
   5-8:1+ freestyle, 10:1+ racing. Target hover throttle 20-40 % for agile quads.
3. **Prop first, then motor**: frame size sets max prop; motor stator size matches prop
   (5" → 2207/2306-class; 7" → 2806.5-2809). KV × cell voltage sets RPM: 5" 6S ~1700-1950 KV,
   5" 4S ~2300-2600 KV; big props need low KV. Use the motor's thrust table at your voltage
   and prop, not marketing max thrust.
4. **ESC**: continuous rating ≥ 1.2-1.5 × motor peak current from the thrust table; BLHeli_32
   is discontinued, so prefer AM32 or Bluejay (BLHeli_S) firmware; enable bidirectional
   DShot for RPM filtering.
5. **Battery**: capacity for flight time (multirotor efficiency ~ 4-8 g/W at hover for long-
   range builds, much worse for freestyle); max current = C × Ah — real LiPo C ratings are
   inflated, plan on ~half the label. Li-ion (21700) packs for long range at low current.
6. Use eCalc or the motor maker's data to check hover current, flight time and motor temps
   before buying; after building, log current and check motor temperature after a hard flight
   (warm to touch is fine, too hot to hold = overpropped or bad tune).

## 3. Build and setup checklist

1. Soft-mount the FC; route signal wires away from battery leads and ESC; low-ESR capacitor
   (e.g. 35 V 1000 µF for 6S) at the ESC power pads.
2. Flash firmware with the correct target; configure UARTs (receiver, GPS, VTX, telemetry).
3. Verify in the configurator, props off: board orientation matches the 3D model, motor
   order and direction (motor test tab), receiver channel map and endpoints, arm switch on a
   switch (never stick arming for FPV), beeper/lost-model alarm.
4. Calibrate accelerometer on a level surface; ArduPilot/PX4: accel, compass, radio and ESC
   calibration in Mission Planner/QGroundControl.
5. **GPS/compass**: mount compass high and away from power wires and ESCs; run compass-motor
   interference (compassmot) on ArduPilot; wait for a 3D fix with ≥ 8-10 satellites and set
   home before take-off; for INAV/Betaflight GPS rescue require minimum satellites.
6. First hover in an open field, low, line of sight, in a stabilised mode (angle/stabilize).

## 4. Tuning (PIDs and filters)

- **Filters before PIDs**: noise feeds the D-term and heats motors. Enable RPM filtering
  (bidirectional DShot); check the Blackbox spectrum (gyro raw vs filtered) for frame
  resonance and prop-wash peaks; lower filter cutoffs only as far as noise requires (each
  filter adds delay).
- Betaflight: start from defaults or the slider tuning, change one slider at a time; record
  Blackbox (debug mode GYRO_SCALED, 1-2 kHz logging), review in Blackbox Explorer: step
  response overshoot under ~10-15 %, no oscillation on throttle punch, D-term noise low.
- Symptoms: fast oscillation = too much P or D / noise; slow wobble or bounce-back on flips =
  too little D or I imbalance; prop-wash oscillation on descent = filter delay or low D;
  hot motors = D-term noise.
- ArduPilot: set up the harmonic notch from a log (FFT/FilterReview web tool), then AutoTune
  in calm air; PX4: use Flight Review (logs.px4.io) and the autotune module.
- Fixed wing (INAV/ArduPilot): set CG and control-surface throws mechanically first, then
  autotune/autolaunch; check servo direction before the first hand launch.

## 5. Radio, telemetry, video

- Control link: ExpressLRS (2.4 GHz default; 868 MHz for range, EU duty/power limits) over
  CRSF to the FC; bind phrase, match major versions TX/RX; use the **EU/LBT regulatory build**
  in Europe and keep TX power within the band limit (100 mW EIRP at 2.4 GHz).
- Telemetry: CRSF telemetry for RSSI/LQ/battery on the radio; MAVLink (ArduPilot/PX4) via
  ELRS MAVLink mode or SiK 433/868 MHz radios to Mission Planner / QGroundControl.
- FPV video: analog 5.8 GHz (low latency, cheap, poor image) vs digital (DJI O4/Walksnail/
  HDZero/OpenIPC: better image, more weight/cost). **France/EU licence-exempt 5.8 GHz video is
  25 mW EIRP**; higher VTX power requires an amateur licence on amateur frequencies (see
  `software-defined-radio` §7), and amateur privileges never cover commercial flights.
- Use an EU-legal channel plan (no 5.9 GHz "raceband" channels outside the allowed band).

## 6. Failsafes and LiPo safety

- Failsafe on signal loss: Betaflight stage 2 drop or GPS rescue; INAV/ArduPilot RTH/RTL with
  safe RTL altitude above obstacles; test by switching the radio off with props off, then in
  the field at low altitude.
- Battery failsafe (voltage/capacity) → RTL or land; geofence (max altitude ≤ 120 m, radius);
  pre-arm checks left enabled.
- LiPo: 3.7 V nominal, 4.20 V full (LiHV 4.35 V), land at ~3.5 V/cell under load, rest
  ≥ 3.6-3.7 V; **storage 3.8-3.85 V/cell** if unused over 2-3 days; balance charge at ≤ 1 C in a
  LiPo bag/ammo box on a non-flammable surface, never unattended; discard puffed or damaged
  packs (discharge to ~0 V in a salt-free resistive way, then battery recycling point); no
  LiPo in checked luggage, carry-on limits per airline (≤ 100 Wh typical).

## 7. EU / France rules (information, not legal advice; verify current on ecologie.gouv.fr / AlphaTango)

| Item | Rule |
|---|---|
| Framework | EU 2019/947 (operations) + 2019/945 (C-class products); open category ≤ 25 kg, VLOS, ≤ 120 m, no dangerous goods |
| Operator registration (AlphaTango) | Required if drone 250 g or more (MTOM), or any non-toy drone with a camera/microphone; operator number (FRA…) on every drone |
| Drone registration + French signalement électronique | Drones ≥ 800 g: register the aircraft and fit/enable electronic identification (French rule on top of EU remote ID); lighting for any authorised night flight |
| EU direct remote ID | Built in on C1, C2, C3 class drones and required in the specific category; broadcast your operator number |
| Training | A1/A3: online course + 40-question exam (≥ 75 %); A2: plus practical self-training and 30-question exam; min age 14 in France; old declaration-based BAPD invalid since 1 Jan 2026 |
| Subcategories | A1: C0 (under 250 g) / C1 (under 900 g), no flight over crowds; A2: C2 (under 4 kg) 30 m from people (5 m low-speed); A3: C2/C3/C4/home-built over 250 g, 150 m from residential/commercial areas, no people |
| Class-less / home-built | under 250 g → A1; otherwise A3 only |
| France specifics | No open-category flight in public space in built-up areas; night flight banned (prefect exemption ≥ 30 days ahead); ZICAD no-photo zones; aerial photography declaration abolished |
| Where | Géoportail "Restrictions UAS catégorie Ouverte et aéromodélisme" map; plus temporary restrictions (SIA NOTAMs/ZRT), private helipads and nesting bans not on the map |
| FPV goggles | VLOS still required: a UA observer next to the pilot keeps the drone in sight |
| Specific category | Anything outside open limits (BVLOS, heavy, over people): STS declaration (C5/C6) or DGAC operational authorisation (SORA/PDRA); model clubs (FFAM, UFOLEP) operate under their association authorisation |
| Insurance | Leisure: not mandatory per current official pages but strongly advised (check home RC covers drones); professional use: mandatory RC |
| Privacy | No filming identifiable people or private property without consent (Code civil art. 9, GDPR) |

## Traps

| Symptom | Likely cause |
|---|---|
| Flips on take-off | Wrong motor order/direction or board orientation; props on wrong motors |
| Hot motors, oscillation at hover | Gyro noise / filters too high, D too high, soft frame or loose arms |
| Toilet-bowling in GPS hold | Compass interference or wrong compass orientation |
| Video breaks up near you | VTX/antenna mismatch (LHCP vs RHCP), damaged antenna, too low power for range |
| Failsafe never triggers | Receiver set to "hold" instead of no-pulses; not tested |
| Short flight time, sagging voltage | Overrated C, worn pack, overpropped |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The power system checks out (thrust-to-weight for the mission, ESC and battery current
margins, motors not overheating); firmware config is backed up; props-off checks of motor
order, orientation, receiver and failsafe passed; tune verified on a Blackbox/log review;
failsafe and RTH tested; and the flight is legal: operator (and ≥ 800 g aircraft) registered,
pilot certificate matching the subcategory, remote ID/signalement on where required, site
checked on the Géoportail map and NOTAMs, insurance confirmed.
