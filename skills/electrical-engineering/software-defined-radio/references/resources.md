# Software-Defined Radio: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [GNU Radio wiki and tutorials](https://wiki.gnuradio.org/) — flowgraph tutorials, block docs, OOT module guide.
- [SigMF specification](https://github.com/sigmf/SigMF) — metadata format for IQ recordings.
- [ANFR: radioamateurs](https://www.anfr.fr/gerer/radioamateurs) — French amateur exam, call signs, regulations.
- [ERC Recommendation 70-03 (CEPT ECO docdb)](https://docdb.cept.org/document/845) — EU short-range device bands, power, duty cycle (amended 9 Oct 2026; Annex 1 non-specific SRD, Annex 3 wideband data).
- [CEPT T/R 61-02 (HAREC)](https://docdb.cept.org/download/4424) — harmonised amateur exam certificate.
- [Code pénal art. 226-15 (Légifrance)](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042193573) — secrecy of correspondence.
- [NOAA POES decommissioning notice](https://www.nesdis.noaa.gov/news/legacy-orbit-noaa-decommissions-the-poes-satellite-constellation) — why NOAA APT tutorials no longer work.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| General receiver | [SDR++](https://github.com/AlexandreRouma/SDRPlusPlus) | GPL-3; cross-platform, most hardware |
| Receiver (Linux/macOS) | [GQRX](https://github.com/gqrx-sdr/gqrx) | GPL-3; GNU Radio based |
| DSP flowgraphs | [GNU Radio](https://github.com/gnuradio/gnuradio) | GPL-3; 3.10 stable line |
| RTL-SDR V4 drivers | [rtl-sdr-blog](https://github.com/rtlsdrblog/rtl-sdr-blog) | GPL-2; needed for V4 tuner support |
| HackRF tools/firmware | [hackrf](https://github.com/greatscottgadgets/hackrf) | GPL-2; One and Pro |
| ADS-B | [readsb](https://github.com/wiedehopf/readsb) + [tar1090](https://github.com/wiedehopf/tar1090) | GPL; decoder + web map |
| AIS | [AIS-catcher](https://github.com/jvde-github/AIS-catcher) | GPL-3; multi-SDR, web UI |
| APRS / packet | [Direwolf](https://github.com/wb2osz/direwolf) | GPL-2; soundcard/SDR TNC |
| ISM sensors | [rtl_433](https://github.com/merbanan/rtl_433) | GPL-2; 250+ protocols, JSON/MQTT |
| Weather satellites | [SatDump](https://github.com/SatDump/SatDump) | GPL-3; LRPT, HRPT, GOES etc. |
| LoRa PHY | [gr-lora_sdr](https://github.com/tapparelj/gr-lora_sdr) | GPL-3; GNU Radio OOT (EPFL) |
| IQ inspection | [inspectrum](https://github.com/miek/inspectrum) | GPL-3; offline signal analysis |
| SDRplay receiver | [SDRconnect](https://www.sdrplay.com/sdrconnect/) | Free, closed source; official SDRplay app |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server for SDR hardware or GNU Radio (only zero-star experiments); drive rtl_433, readsb, SatDump and GNU Radio Python flowgraphs from the shell.

## Learning (books, courses, guides)
- [PySDR](https://pysdr.org/) — free textbook: IQ, filters, demodulation in Python.
- [GNU Radio beginner tutorials](https://wiki.gnuradio.org/index.php/Tutorials) — official step-by-step flowgraphs.
- [RTL-SDR Blog V4 quick start](https://www.rtl-sdr.com/V4/) — drivers, bias-tee, HF setup.
- [Signal Identification Wiki](https://www.sigidwiki.com/) — waterfall examples to identify signals.
- [Great Scott Gadgets SDR course](https://greatscottgadgets.com/sdr/) — free video course (HackRF).

## Quick references and cheat sheets
- [rtl_433 supported devices](https://github.com/merbanan/rtl_433#supported-device-protocols) — protocol list and flags.
- [HackRF docs](https://hackrf.readthedocs.io/) — specs, gain stages, TX cautions.

## Communities / where experts answer
- [r/RTLSDR](https://www.reddit.com/r/RTLSDR/) — hardware, reception, decoding help.
- [GNU Radio chat and mailing list](https://wiki.gnuradio.org/index.php/Chat) — developer help.
- [REF (Réseau des Émetteurs Français)](https://www.r-e-f.org/) — French amateur association, exam prep.
