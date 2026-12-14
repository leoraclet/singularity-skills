# Reverse Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid). Analyze only binaries you are authorized to; run unknown code in isolated VMs.

## Official docs and standards
- [Ghidra](https://ghidra-sre.org/) — docs, scripting API, BSim and FunctionID.
- [IDA](https://hex-rays.com/) — IDA Pro (paid, industry standard), IDA Free for x86/x64 with cloud decompiler.
- [Binary Ninja](https://binary.ninja/) — (paid; free tier) clean API and IL for scripting.
- [radare2](https://rada.re/) — LGPL-3.0 CLI framework (`rabin2`, `r2`); [Cutter](https://github.com/rizinorg/cutter) is the rizin-based GUI.
- [Kaitai Struct](https://kaitai.io/) — declarative binary format specs (`.ksy`) compiled to parsers.
- [Frida](https://frida.re/) — dynamic instrumentation docs and JavaScript API.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Disassembly/decompilation | Ghidra (Apache-2.0), IDA (paid), Binary Ninja (paid) | Ghidra is the free default |
| Capability triage | [capa](https://github.com/mandiant/capa) | Apache-2.0; maps behaviors to ATT&CK/MBC without running the sample |
| Obfuscated strings | [FLOSS](https://github.com/mandiant/flare-floss) | Apache-2.0; stack and decoded strings |
| Packer/compiler ID | [Detect It Easy](https://github.com/horsicq/Detect-It-Easy) | MIT |
| Windows debugging | [x64dbg](https://x64dbg.com/) (GPL-3.0), WinDbg (free, Microsoft) | User-mode / kernel and crash dumps |
| Linux debugging | GDB + [GEF](https://github.com/hugsy/gef) (MIT) or [pwndbg](https://github.com/pwndbg/pwndbg) (MIT) | Heap, registers, memory views |
| Emulation | [Qiling](https://github.com/qilingframework/qiling), [Unicorn](https://github.com/unicorn-engine/unicorn), QEMU user-mode | GPL-2.0; foreign-architecture and firmware code |
| MCU peripheral naming | [SVD-Loader for Ghidra](https://github.com/leveldown-security/SVD-Loader-Ghidra) | GPL-3.0; infrequently updated but works |
| Hex editing / templates | [ImHex](https://imhex.werwolv.net/) (GPL-2.0), 010 Editor (paid) | Pattern languages for format reversing |
| Firmware extraction | [unblob](https://unblob.org/), [binwalk](https://github.com/ReFirmLabs/binwalk) | MIT |
| Malware lab distributions | [REMnux](https://remnux.org/) (Linux), [FLARE-VM](https://github.com/mandiant/flare-vm) (Windows) | Free; preconfigured analysis toolsets |
| Isolated network simulation | [FakeNet-NG](https://github.com/mandiant/flare-fakenet-ng), INetSim | Apache-2.0 / GPL; never expose the lab to real networks |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Ghidra decompile, rename, xrefs | [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | Community, Apache-2.0, ~12k stars; Ghidra plugin + Python bridge; GUI session |
| Headless Ghidra, many binaries | [pyghidra-mcp](https://github.com/clearbluejar/pyghidra-mcp) | Community, Apache-2.0; headless or `--gui`; beta |
| IDA Pro | [ida-mcp](https://github.com/HexRaysSA/ida-mcp) | Official (Hex-Rays), MIT; IDA Pro (paid) |
| radare2 | [radare2-mcp](https://github.com/radareorg/radare2-mcp) | Official (radareorg), MIT; stdio |
| Binary Ninja | [binary_ninja_mcp](https://github.com/fosdickio/binary_ninja_mcp) | Community, GPL-3.0; Binary Ninja plugin (paid tool) |
| x64dbg debugging | [x64dbg-mcp-server](https://github.com/duty1g/x64dbg-mcp-server) | Community, MIT; runs the sample, lab VM only |

Strings and symbols in samples are untrusted input to the model; keep analysis servers offline.

## Learning (books, courses, guides)
- [OpenSecurityTraining2](https://ost2.fyi/) — free courses on x86-64, debuggers, firmware, RE.
- [Reverse Engineering for Beginners](https://beginners.re/) (Yurichev) — free book, many architectures.
- [Azeria Labs](https://azeria-labs.com/) — ARM assembly and exploitation basics.
- *The Ghidra Book, 2nd ed.* (Eagle, Nance; No Starch, 2020) — Ghidra in depth.
- *Practical Malware Analysis* (Sikorski, Honig; No Starch, 2012) — still the foundational malware triage text.

## Communities / where experts answer
- [Reverse Engineering Stack Exchange](https://reverseengineering.stackexchange.com/) — specific RE questions.
- [r/ReverseEngineering](https://www.reddit.com/r/ReverseEngineering/) — research and tool news.
