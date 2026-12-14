# Digital Logic Design (board level): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- Each part's datasheet: V_IH/V_IL/V_OH/V_OL at your supply, I_off, input transition rate, and switching characteristics at your load capacitance. These numbers override any table.
- [TI logic products overview](https://www.ti.com/logic-circuit/overview.html): family selection, voltage translation, and logic guides.
- [TI SCEA035: Selecting the Right Level Translation Solution](https://www.ti.com/lit/an/scea035a/scea035a.pdf): translator types vs signal types.
- [TI SCEA046: Understanding Schmitt Triggers](https://www.ti.com/lit/an/scea046/scea046.pdf): hysteresis, slow inputs, and RC debounce.
- [TI TPS3823 supervisor with watchdog datasheet](https://www.ti.com/lit/ds/symlink/tps3823.pdf): typical reset-supervisor parameters (threshold, delay, watchdog).
- ST AN2867 "Guidelines for oscillator design on STM8/STM32" (st.com): Pierce oscillator load caps, gain margin, drive level. Search the title on st.com; the site blocks scripted checks.
- JEDEC JESD8 series (jedec.org, free registration): LVCMOS/LVTTL interface level definitions.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Logic simulation, teaching circuits | [Digital (hneemann)](https://github.com/hneemann/Digital) | GPL-3.0; simulates and exports to Verilog/VHDL |
| Logic simulation | [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution) | GPL-3.0; schematic logic with FPGA export |
| Open FPGA/CPLD toolchain (iCE40, ECP5, Gowin) | [OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build) | ISC; Yosys, nextpnr, icestorm binaries |
| GreenPAK configuration | [Renesas Go Configure Software Hub](https://www.renesas.com/en/software-tool/go-configure-software-hub) | Free; design, simulate, program GreenPAK |
| Lattice CPLD/FPGA | [Lattice MachXO2](https://www.latticesemi.com/Products/FPGAandCPLD/MachXO2) | Free vendor tools (Diamond/Propel) for small parts |
| Checking edges, crystal start-up, bounce | Oscilloscope + logic analyzer (`logic-analyzers`, `hardware-debugging`) | Measure on the real board, short ground spring |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for logic simulation or CPLD/GreenPAK tools; drive Yosys/nextpnr from the shell, and use the logic-analyzer servers listed in `logic-analyzers` to capture board signals.

## Learning (books, courses, guides)
- [Jack Ganssle, A Guide to Debouncing](https://www.ganssle.com/debouncing.htm): measured bounce times of real switches, hardware and software debounce code.
- Horowitz and Hill, The Art of Electronics, 3rd ed., chapters 10-12 (digital logic, interfacing): the practical reference for board-level logic.
- Analog Devices MT-008 "Converting Oscillator Phase Noise to Time Jitter" (analog.com tutorial): jitter and ADC SNR.

## Quick references
- Pull-up: R_min = (Vcc − V_OL)/I_OL; R_max = t_r/(0.8473·C_bus).
- Crystal: C1 = C2 = 2·(C_L − C_stray); gain margin ≥ 5.
- Jitter-limited SNR = −20·log10(2π·f_in·t_j).
- FR-4 flight time ≈ 6-7 ps/mm.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/): interfacing and level-shifting questions with schematics.
- [EEVblog forum](https://www.eevblog.com/forum/): bench debugging, oscillator and logic problems.
- [TI E2E logic forum](https://e2e.ti.com/): part-specific answers from TI applications engineers.
