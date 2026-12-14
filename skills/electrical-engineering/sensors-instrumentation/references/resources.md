# Sensors and Instrumentation: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [JCGM 100:2008 (GUM)](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf): Guide to the expression of uncertainty in measurement, free PDF.
- [JCGM publications (BIPM)](https://www.bipm.org/en/committees/jc/jcgm/publications): GUMsuite:2026, JCGM 100 Amd.1:2026, GUM-1:2023, GUM-6:2020, supplements (JCGM 101 Monte Carlo), JCGM 106 (conformity) and the VIM vocabulary.
- [NIST Technical Note 1297](https://www.nist.gov/pml/nist-technical-note-1297): short, practical guide to evaluating and expressing uncertainty.
- [NIST ITS-90 Thermocouple Database](https://srdata.nist.gov/its90/main/): reference tables and polynomial coefficients for all letter types.
- IEC 60751 (industrial platinum RTDs) and IEC 60584 (thermocouples), via the IEC webstore (paid): tolerance classes and reference functions.
- [COFRAC](https://www.cofrac.fr/): French accreditation body; search ISO/IEC 17025 accredited calibration labs.
- [LNE](https://www.lne.fr/): French national metrology institute.
- [NAMUR](https://www.namur.net/): NE 43 signal levels for 4-20 mA fault detection.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| NI DAQ hardware from Python | [nidaqmx-python](https://github.com/ni/nidaqmx-python) | NI's official API over the [NI-DAQmx driver](https://www.ni.com/en/support/downloads/drivers/download.ni-daq-mx.html) (driver free, hardware paid) |
| LabJack T4/T7/T8 | [labjack-ljm-python](https://github.com/labjack/labjack-ljm-python) | MIT; [LabJack support](https://labjack.com/pages/support) has examples |
| MCC DAQ on Linux | [uldaq](https://github.com/mccdaq/uldaq) | MIT; Universal Library for Linux |
| Instrument control over VISA/SCPI | [PyVISA](https://pyvisa.readthedocs.io/) | MIT; works with pyvisa-py (pure Python) backend |
| Measurement procedures and GUI | [PyMeasure](https://pymeasure.readthedocs.io/) | MIT; instrument drivers, experiment runner |
| Uncertainty propagation in code | [uncertainties](https://uncertainties.readthedocs.io/) | Revised BSD; linear propagation with correlations |
| Monte Carlo uncertainty | [NIST Uncertainty Machine](https://uncertainty.nist.gov/) | Free web tool; GUM and JCGM 101 methods |
| High-channel industrial DAQ | [Dewesoft](https://www.dewesoft.com/) | Paid hardware; DewesoftX software |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Bench DMM, PSU, scope, generic SCPI over VISA | [LabMCP](https://github.com/K-Dense-AI/lab-instrument-mcps) | Small community project, Apache-2.0; SCPI allow/deny lists and query-only path; runs on the instrument PC |
| Keysight DMMs, SMUs, scopes, analyzers | Keysight MCP Server for Instrument Control (keysight.com software releases) | Official (Keysight); local; check write actions before enabling. Site blocks scripted link checks |

No mature MCP server as of Nov 2026 for NI-DAQmx or LabJack; script them via their Python APIs.

## Learning (books, courses, guides)
- [TI Precision Labs](https://www.ti.com/precisionlabs): free video series on ADCs, op-amps, noise, and sensor front-ends.
- [TI SBAA275: RTD measurement guide](https://www.ti.com/lit/an/sbaa275/sbaa275.pdf): Callendar-Van Dusen, 2/3/4-wire circuits, ratiometric excitation.
- [Fraden, Handbook of Modern Sensors (Springer)](https://link.springer.com/book/10.1007/978-3-030-41188-6): physics and interfacing of nearly every sensor type.
- Kirkup and Frenkel, An Introduction to Uncertainty in Measurement (Cambridge): worked GUM budgets.

## Quick references
- Rectangular a/√3, triangular a/√6, resolution d/√12, certificate U/k.
- Pt100: 0.385 Ω/°C; type K: ~41 µV/°C near room temperature.
- 4-20 mA into 250 Ω = 1-5 V; ≤ 3.6 mA or ≥ 21 mA signals a fault (NE 43).
- ENOB = (SINAD − 1.76)/6.02.

## Communities / where experts answer
- [EEVblog forum, Metrology section](https://www.eevblog.com/forum/): voltage references, calibration, and DMM accuracy.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/): sensor interfacing with schematics.
- [ISA](https://www.isa.org/): industrial instrumentation society, standards and training.
