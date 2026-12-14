# Motor Control and Drives: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEC 61800 series (adjustable speed drives)](https://webstore.iec.ch/) — drive safety (61800-5-1), EMC (61800-3), functional safety STO (61800-5-2) (paid).
- [European Commission: electric motors and VSDs (Ecodesign summary)](https://energy-efficient-products.ec.europa.eu/product-list/electric-motors_en) — which IE class applies to which power range and date.
- [TI C2000 MotorControl SDK](https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK) — FOC, InstaSPIN sensorless, and tuning guides with reference hardware.
- [ST Motor Control SDK (X-CUBE-MCSDK)](https://www.st.com/en/embedded-software/x-cube-mcsdk.html) — FOC for STM32 with Motor Pilot tuning GUI.
- [Analog Devices Trinamic motor control](https://www.analog.com/en/product-category/motor-and-motion-control.html) — stepper drivers (StealthChop/SpreadCycle) datasheets and tuning notes.
- [Ecodesign Regulation (EU) 2019/1781 for motors and drives](https://eur-lex.europa.eu/eli/reg/2019/1781/oj) — minimum IE classes for motors and VSDs placed on the EU market.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| FOC on Arduino-class MCUs | [SimpleFOC](https://docs.simplefoc.com/) | MIT; readable FOC library, good for learning and small BLDC/gimbal motors |
| High-power BLDC ESC | [VESC](https://vesc-project.com/) | GPL-3; firmware + VESC Tool for detection, FOC, observers |
| Servo-grade BLDC controller | [moteus](https://github.com/mjbots/moteus) | Apache-2.0 firmware; legged-robot actuators |
| BLDC servo controller | [ODrive](https://docs.odriverobotics.com/) | Current products closed firmware; ODrive v3.x firmware is MIT (older) |
| Drive simulation | [Xcos / Scilab](https://www.scilab.org/) | GPL-2; free alternative to Simulink for loop studies |
| Drive simulation | [MATLAB/Simulink Motor Control Blockset](https://www.mathworks.com/products/motor-control.html) | Paid; industry standard for model-based FOC |
| Switch-node / phase current capture | Differential probe + current probe | See `hardware-debugging` for probing |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Run MATLAB/Simulink code, check code | [MATLAB MCP Server](https://github.com/matlab/matlab-mcp-server) | Official (MathWorks), MathWorks license; needs a licensed local MATLAB R2021a+; single user only; stdio |

No mature MCP server for VESC, ODrive, moteus or SimpleFOC; use their Python/CLI tools (`odrivetool`, `moteus_tool`).

## Learning (books, courses, guides)
- [TI motor control training](https://www.ti.com/motor-drivers/overview.html) — vendor video series on FOC, current sensing, and gate drive.
- [SimpleFOC theory docs](https://docs.simplefoc.com/) — clear Clarke/Park and SVPWM explanations.
- [Jason Sachs articles on EmbeddedRelated](https://www.embeddedrelated.com/blogs-1/nf/Jason_Sachs.php) — practical motor-drive firmware and current sensing.
- Hughes & Drury, Electric Motors and Drives (Elsevier) — motor types, sizing, and drives without heavy math.
- [TI BPRA073: Field Orientated Control of 3-Phase AC-Motors](https://www.ti.com/lit/an/bpra073/bpra073.pdf) — compact derivation of Clarke/Park, SVPWM, and the FOC loop structure.
- [Microchip AN1078: Sensorless FOC of a PMSM](https://ww1.microchip.com/downloads/en/AppNotes/01078B.pdf) — sliding-mode observer, open-loop start, and current-sampling details.
- [TI SLUA887: Bootstrap Circuitry Selection for Half-Bridge Configurations](https://www.ti.com/lit/an/slua887/slua887.pdf) — bootstrap capacitor, diode, and resistor sizing.

## Communities / where experts answer
- [SimpleFOC community](https://community.simplefoc.com/) — BLDC/FOC tuning help.
- [VESC forum](https://vesc-project.com/forum) — ESC configuration and high-power drives.
- [TI E2E motor drivers forum](https://e2e.ti.com/) — gate drivers and InstaSPIN answers from TI.
