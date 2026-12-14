# Signal and Power Integrity: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IBIS Open Forum](https://ibis.org/) — IBIS and IBIS-AMI specs; Touchstone S-parameter format.
- [JEDEC](https://www.jedec.org/) — DDR4/DDR5/LPDDR standards (free registration for many).
- [PCI-SIG](https://pcisig.com/) — PCIe specs and compliance (members).
- [USB-IF documents](https://www.usb.org/documents) — USB 2.0/3.x/USB4 specs and compliance test specs.
- The SoC/FPGA vendor's PCB design guide for each interface — follow first (e.g. AMD/Xilinx UG583, Intel PDN tools, NXP/TI hardware design guides).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| S-parameters, TDR from S-params | [scikit-rf](https://scikit-rf.org/) | BSD-3; Python channel analysis |
| SI/PI simulation | [SignalIntegrity](https://github.com/Nubis-Communications/SignalIntegrity) | GPL-3; Python S-parameter/TDR/eye tool (Peter Pupalaikis) |
| 3D EM of vias/transitions | [openEMS](https://www.openems.de/) | GPL-3; FDTD |
| IBIS/SPICE circuit sims | [Qucs-S](https://ra3xdh.github.io/) + [ngspice](https://ngspice.sourceforge.io/) | GPL/BSD; topology and termination studies |
| Stackup impedance | [Saturn PCB Toolkit](https://saturnpcb.com/saturn-pcb-toolkit/) | Free; quick impedance and crosstalk estimates |
| Stackup field solver | [Polar Si9000](https://www.polarinstruments.com/) | Paid; fab-standard impedance solver |
| Board-level SI/PI | [Siemens HyperLynx](https://eda.sw.siemens.com/en-US/pcb/hyperlynx/) | Paid; industry standard post-layout SI/PI |
| Channel/EM simulation | [Keysight ADS](https://www.keysight.com/us/en/products/software/pathwave-design-software/pathwave-advanced-design-system.html) | Paid; SerDes channel and IBIS-AMI |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Keysight scopes, PSUs, SMUs, VNAs, analyzers | [Keysight MCP Server for Instrument Control](https://www.keysight.com/us/en/lib/resources/software-releases/keysight-mcp-server-for-instrument-control.html) | Official (Keysight); local, drives instruments it can reach; check write actions before enabling |

No mature MCP server for SI simulation; drive scikit-rf, SignalIntegrity and openEMS from Python.

## Learning (books, courses, guides)
- Eric Bogatin, Signal and Power Integrity, Simplified (Pearson) — the intuitive reference for return paths, crosstalk, PDN.
- [Signal Integrity Journal](https://www.signalintegrityjournal.com/) — free articles by Bogatin, Novak, and others.
- [Howard Johnson, High-Speed Digital Design (SigCon)](https://www.sigcon.com/) — classic text plus free articles on terminations and probing.
- Larry Smith & Eric Bogatin, Principles of Power Integrity for PDN Design (Pearson) — target impedance and decoupling.
- [TI SPRAAR7: High-Speed Interface Layout Guidelines](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf) — USB/PCIe/HDMI/SATA rules: fiber weave, stitching vias, stub limits, AC-cap and ESD placement.

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — high-speed layout and probing threads.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — termination and routing questions.
- Vendor forums (AMD/Xilinx, Intel, NXP, TI E2E) — interface-specific layout rules.
