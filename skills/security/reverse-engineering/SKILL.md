---
name: reverse-engineering
description: Methodical reverse engineering and binary analysis of executables, libraries, firmware images, and protocols — triage, static analysis with Ghidra, IDA, Binary Ninja, or radare2, dynamic analysis with debuggers and instrumentation, and documenting findings with evidence. Use when analyzing a binary without source, understanding malware behavior in a lab, auditing a closed-source component, recovering a file format or protocol, or doing CTF reversing challenges. Also to figure out what an unknown or suspicious exe does without running it on your machine. Mots-clés FR — rétro-ingénierie, ingénierie inverse, analyse de binaire, analyse de malware, analyse statique, analyse dynamique, désassemblage, décompilation, débogueur, analyse de protocole, format de fichier, défi CTF, exécutable inconnu, fichier suspect, sans l'exécuter, comprendre ce que fait un programme
license: MIT
---

# Reverse Engineering

Work only on binaries you're authorized to analyze; run unknown code only in an isolated VM
or sandbox with no access to production networks or credentials.

## 1. Triage (minutes, no execution)

```bash
file sample; sha256sum sample                 # identify and fingerprint
strings -a -n 6 sample | less                 # also: strings -el (UTF-16LE) for Windows
readelf -h -l -d sample / objdump -x          # ELF headers, segments, imports (dynamic section)
rabin2 -I -i -E -z sample                     # radare2: info, imports, exports, strings
checksec --file=sample                        # NX, PIE, RELRO, canaries
binwalk sample / unblob sample                # embedded files (firmware)
```

Capability triage: `capa sample` (ATT&CK/MBC-mapped capabilities with matched addresses) and
`floss sample` (decodes stack and obfuscated strings that `strings` misses).
Windows PE: `pefile`, Detect It Easy (packers/compilers), PE-bear. Entropy > ~7.2 in a section
suggests packing/encryption. Record hashes, format, architecture, compiler, packer, notable
strings/imports (network, crypto, process injection, anti-debug).

## 2. Static analysis

- Load in **Ghidra** (free), IDA, or Binary Ninja with the correct architecture, base address
  (firmware: from the vector table, a known string reference, or the bootloader), and
  memory map (peripheral regions for MCUs: import an SVD file with SVD-Loader).
- Start from **anchors**, not `main`: interesting strings → cross-references, imported APIs
  (socket/crypt/registry/file), error messages, protocol constants, magic numbers (crypto
  constants identify algorithms: e.g. AES S-box, SHA-256 K table; use FindCrypt/signsrch).
- Recover library code with signatures (FLIRT/FunctionID/Lumina-like databases, BSim) so you
  don't reverse `memcpy`.
- **Rename and retype as you go**: every function and variable you understand gets a name;
  define structs from access patterns. Notes in the database are your working memory.
- Decompiler output can be wrong (calling conventions, stack variables, switch tables, packed
  structs). Check disassembly for anything critical.

## 3. Dynamic analysis

- Debuggers: GDB (+ GEF/pwndbg), x64dbg/WinDbg, LLDB; `strace`/`ltrace`, Procmon, API
  Monitor; Frida for hooking functions and dumping arguments at runtime; emulation (Qiling,
  Unicorn, QEMU user-mode `qemu-arm -g 1234`) for firmware/foreign-architecture code.
- Use dynamic analysis to confirm static hypotheses: breakpoint at the parsing function, dump
  the decrypted buffer, record syscalls and network traffic (Wireshark, INetSim/FakeNet in
  isolated labs).
- Anti-analysis: debugger checks, timing checks, VM detection, self-modifying/packed code. Dump
  after unpacking at OEP (or let it run in an instrumented environment and dump memory).

## 4. Protocols and file formats

Collect many samples varying one thing at a time; diff them (`vbindiff`, `cmp -l`) to locate
fields (lengths, counters, checksums: identify CRC polynomials with `reveng`/CRC
calculators). Write the format down as a structure (Kaitai Struct `.ksy`, 010 Editor
template, or Python `construct`) and validate by parsing all samples and round-tripping.

## 5. Firmware specifics

Extract filesystem (squashfs, UBIFS, JFFS2, cramfs via `unblob`/`binwalk -e`), identify
bootloader and kernel, look at init scripts, web server binaries, hardcoded credentials and
keys, update mechanism (see `firmware-security`). Bare-metal: find vector table, reset
handler, peripheral accesses mapped to the SVD to name driver functions.

## 6. Document with evidence

Findings with: claim, address/offset (and function name), evidence (decompiled snippet,
debugger capture, hash), confidence, and what remains unknown. Separate **observed** behavior
from **inferred** behavior. Note: extraction confidence is not maliciousness confidence. For
malware, produce IOCs (hashes, C2 domains/IPs (defanged: `hxxp://evil[.]com`), mutexes, file
paths, registry keys) and a YARA rule (see `detection-engineering`).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every claim in the write-up has an address/offset and evidence, observed and inferred behavior
are separated, unknowns are listed, and any IOCs are defanged and tested (YARA rule matches
the sample and not a goodware set).
