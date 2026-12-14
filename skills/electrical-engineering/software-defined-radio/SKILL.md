---
name: software-defined-radio
description: Software-defined radio (SDR) for receiving and analysing signals — choosing hardware (RTL-SDR Blog V4, Airspy, SDRplay, HackRF, PlutoSDR, LimeSDR, USRP), receiver software (SDR++, SDR#, GQRX, SDRconnect), IQ data, sample rate and gain, GNU Radio flowgraphs and OOT blocks, decoding ADS-B, AIS, APRS, weather satellites (Meteor LRPT, NOAA APT status), LoRa and rtl_433 sensors, antennas, filters and LNAs, and the legal limits on listening and transmitting in France and the EU (ANFR amateur licence, HAREC, SRD/ISM bands). Use when buying or setting up an SDR dongle, building a GNU Radio flowgraph, decoding a radio signal, recording or analysing IQ files, improving reception, or asking whether listening to or transmitting on a frequency is legal. Mots-clés FR — radio logicielle, SDR, clé RTL-SDR, récepteur, décodage ADS-B, satellites météo, radioamateur, licence ANFR, données IQ, GNU Radio, antenne, réception radio, écoute, fréquences, réglementation
license: MIT
---

# Software-Defined Radio

**Receive is the default. Never transmit with an SDR unless the user holds the right licence
for that band, or the emission fits a licence-exempt SRD/ISM class (power, duty cycle,
bandwidth) and the hardware is filtered.** Never help jam, spoof (GNSS, ADS-B, AIS, key fobs
you don't own), or replay signals on systems the user doesn't own: illegal in France/EU and
dangerous (aviation, maritime, emergency services). For RF circuit/antenna design see
`rf-design`; for the DSP theory (filters, FFT, decimation) see `signal-processing`.

## 1. Hardware choice

| Need | Pick | Notes |
|---|---|---|
| First SDR, ADS-B/AIS/APRS/sensors, budget | RTL-SDR Blog V4 | ~500 kHz-1.766 GHz, 8-bit, ~2.4 MS/s stable (3.2 drops samples), TCXO, bias-tee; HF via built-in upconverter (weak on HF) |
| Better dynamic range, VHF/UHF | Airspy R2 / Mini | 12-bit, 10/6 MS/s; HF+ Discovery for HF/VHF listening |
| Wide coverage HF-2 GHz, best value 14-bit | SDRplay RSP1B, RSPdx-R2, RSPduo (dual tuner) | Closed API, free SDRconnect software; good HF |
| Transmit + receive experiments to 6 GHz | HackRF One (1 MHz-6 GHz) or HackRF Pro (100 kHz-6 GHz, TCXO, USB-C) | Half-duplex, 8-bit, 20 MS/s; **no output filtering: harmonics everywhere without an external filter** |
| Full-duplex learning, 2x2 MIMO | ADALM-Pluto (AD9363, 325 MHz-3.8 GHz official), LimeSDR Mini 2.0 | Pluto "range hack" is unofficial and out of spec |
| Research/lab, phase-coherent, 56 MHz BW | USRP B200/B210 (70 MHz-6 GHz), X-series | UHD driver; industry standard for GNU Radio |

Decide on: frequency range, instantaneous bandwidth (= complex sample rate), ADC bits (dynamic
range ~6 dB/bit, less in practice), receive-only vs TX, driver support (SoapySDR covers most).

## 2. Receiving software

| OS / task | Default | Alternatives |
|---|---|---|
| General listening, all OSes | SDR++ (GPL-3, nightly builds) | GQRX (Linux/macOS), SDR# (Windows, Airspy), SDRconnect (SDRplay) |
| Signal identification | Spectrum + waterfall; compare to the Signal Identification Wiki | inspectrum for IQ files |
| Unknown digital protocols | inspectrum + GNU Radio | URH is archived (Dec 2025): fine for offline analysis, no fixes |

Older notes: CubicSDR has had no release since 2022; prefer SDR++.

## 3. IQ basics that bite

1. Complex IQ at sample rate Fs shows Fs of bandwidth centred on the tuned frequency
   (real sampling shows only Fs/2). Pick Fs ≥ signal bandwidth + margin, then decimate.
2. **DC spike** at centre: tune offset (signal at ±Fs/4) instead of dead centre.
3. **Gain**: raise until the noise floor lifts ~5-10 dB above the no-antenna floor, then
   stop. Too much gain = overload, spurs, images, ghost signals across the band. Disable AGC
   for decoding.
4. Frequency error: TCXO dongles (V3/V4) are ~1-2 ppm; old dongles need PPM correction
   (calibrate on a GSM/LTE or known beacon carrier).
5. Dropped samples (USB, CPU) corrupt decodes silently: lower Fs, use USB 2/3 directly (no
   hub), check software overrun counters.
6. IQ file formats: `cu8` (RTL, unsigned 8-bit), `cs8` (HackRF), `cs16`, `cf32` (GNU Radio
   complex float). Record with **SigMF** metadata (centre frequency, Fs, datatype, gain,
   time) or the file is unusable later.

## 4. GNU Radio

- Version: 3.10.x is the stable line (3.10.12 latest release as of Nov 2026; 3.11/4.0 in development); install from distro packages, radioconda,
  or PyBOMBS-free conda envs; don't mix pip and system installs.
- Flowgraph pattern: Source (osmosdr/Soapy/UHD) → Frequency Xlating FIR Filter (tune+filter+
  decimate) → demod (Quadrature Demod, PLL, Costas) → clock recovery (Symbol Sync) → slicer →
  framing/decoder. Add a QT GUI Frequency/Waterfall/Constellation sink at each stage while
  debugging.
- Keep the sample rate consistent: every block's rate must match; a Throttle block only in
  file-source flowgraphs without hardware.
- OOT modules: `gr_modtool newmod NAME`, `gr_modtool add` (Python block for prototyping, C++
  for speed), build with CMake, check the module targets the same GNU Radio minor version.
- Embedded Python blocks for quick one-offs; promote to an OOT once reused.

## 5. Common signals (Europe)

| Signal | Frequency | Tool | Antenna / tip |
|---|---|---|---|
| ADS-B (aircraft) | 1090 MHz | readsb + tar1090 (dump1090-fa) | 1090 collinear or 69 mm ground plane; FM-notch or 1090 SAW-filtered LNA; feed sites optional |
| AIS (ships) | 161.975 / 162.025 MHz | AIS-catcher | Vertical VHF marine, height beats gain |
| APRS (ham packet) | 144.800 MHz (EU) | Direwolf | 2 m vertical; receive only without a licence |
| 433/868 MHz sensors, weather stations, meters | 433.92, 868.x MHz | rtl_433 (`-F json`, MQTT out) | 17 cm / 8.6 cm quarter-wave; feeds Home Assistant via MQTT |
| Weather satellites LRPT | ~137 MHz (Meteor-M N2-x) | SatDump | QFH or V-dipole (120°, 53 cm arms); check active satellites and frequencies first |
| NOAA APT | 137 MHz | — | **NOAA-15/18/19 decommissioned (June-Aug 2025)**: no APT; old tutorials are obsolete |
| Metop / Meteor HRPT, GOES/Meteosat | L-band 1.7 GHz | SatDump | Dish + tracking (HRPT) or fixed dish; a project, not a dongle-and-whip job |
| LoRa analysis | 868 MHz (EU) | gr-lora_sdr | Decodes PHY; payloads are usually encrypted (LoRaWAN AES): metadata only |
| FM/RDS, DAB+, airband AM | 87.5-108, 174-240, 118-137 MHz | SDR++, welle.io | Airband is AM; listening allowed, disclosure is not (see §7) |

For tracking passes use Gpredict or SatDump's scheduler with current TLEs.

## 6. Antennas, filters, LNAs

- Antenna and location dominate: outdoors, high, clear horizon; short low-loss coax (loss at
  1 GHz in RG-58 ~0.6-0.7 dB/m: use LMR-400-class or put the LNA at the antenna).
- Quarter-wave length = 75 / f(MHz) m in free space, ~5% shorter for a real element (≈ 71 / f); tune with a NanoVNA (`rf-design`).
- Strong FM/DVB-T/cellular nearby overloads 8-bit dongles: add a band-pass or FM band-stop
  filter **before** the LNA, then LNA at the antenna powered by bias-tee (check the LNA
  current vs the dongle's bias-tee limit).
- Lightning and static: ground the mast and coax shield at entry, use a surge arrestor;
  disconnect outdoor antennas in storms.

## 7. Legal limits (France / EU) — information, not legal advice

- **Listening**: receiving broadcast, amateur, aviation, maritime, satellite telemetry signals
  is generally tolerated. **Intercepting, recording to exploit, or disclosing private
  correspondence** (phones, pagers, private mobile radio, police/emergency, encrypted links)
  is an offence (Code pénal art. 226-15); possessing or selling interception devices outside
  consumer scanners is regulated (art. 226-3, R226 regime, ANSSI). Never decrypt or publish
  contents.
- **Transmitting** needs either:
  1. Licence-exempt SRD use within ERC Rec 70-03 / ANFR-ARCEP limits, with CE-conformant
     equipment (an SDR + amplifier is not a certified device), e.g. 433.05-434.79 MHz ~10 mW
     ERP with duty-cycle limits, 868 MHz sub-bands 25 mW at 0.1-1 % duty (one at 500 mW/10 %),
     2.4 GHz 10 mW EIRP for non-specific SRD (100 mW EIRP only for wideband data systems meeting
     EN 300 328). Verify the sub-band table before any TX.
  2. An **amateur radio certificate**: ANFR exam (regulation + technical, HAREC-level,
     CEPT T/R 61-02 recognised), then a personal call sign from ANFR; only on amateur
     allocations, with the licence's power limits, no encryption, no commercial traffic.
     Check fees and exam booking on anfr.fr. Foreign HAREC holders: CEPT T/R 61-01 visits.
- **Never**: transmit on aviation, maritime, GNSS, cellular, emergency, or broadcast bands;
  jamming (even "testing") is a criminal offence (Code des postes et des communications
  électroniques, L.33-3-1 and penal provisions); replaying car or garage fobs you don't own.
- Before any TX test: terminate into a dummy load or shielded box with attenuators, use a
  band-pass filter on the output, check the spectrum for harmonics.

## Traps

| Symptom | Likely cause |
|---|---|
| Signals appear everywhere / "mirrors" | Overload: reduce gain, add filter |
| Decoder sees nothing but waterfall shows the signal | Wrong Fs/decimation, AGC on, frequency offset, inverted IQ |
| ADS-B range under 50 km | Indoor antenna, long thin coax, no 1090 filter |
| Satellite image torn/noisy | Pass too low (under 20° elevation), Doppler not tracked, wrong antenna polarisation |
| GNU Radio "U"/"O" in console | Underrun/overrun: CPU or USB can't keep up; lower Fs |
| HackRF TX shows up on harmonics | No filter: never TX unfiltered on air |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The hardware matches the frequency range, bandwidth and RX/TX need; gain is set by the noise-
floor rule and no overload spurs remain; the target signal decodes reliably (repeatable on
several captures or passes); IQ recordings carry SigMF metadata; any transmission has been
confirmed against the user's licence or the SRD table, with a filter and spectrum check, and
nothing private was decoded, kept, or shared.
