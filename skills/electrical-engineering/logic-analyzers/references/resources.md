# Logic Analyzers: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [sigrok wiki](https://sigrok.org/wiki/Main_Page) — project home; [Supported hardware](https://sigrok.org/wiki/Supported_hardware) before buying, [Downloads](https://sigrok.org/wiki/Downloads) for nightlies.
- [sigrok-cli manual page](https://sigrok.org/wiki/Sigrok-cli) — capture, trigger, decoder stacking and output examples.
- [Protocol decoder HOWTO](https://sigrok.org/wiki/Protocol_decoder_HOWTO), [API](https://sigrok.org/wiki/Protocol_decoder_API) and [wait() queries](https://sigrok.org/wiki/Protocol_decoder_API/Queries) — writing decoders.
- [srzip v2 file format](https://sigrok.org/wiki/File_format:Sigrok/v2) — `.sr` structure for direct parsing.
- [fx2lafw](https://sigrok.org/wiki/Fx2lafw) — open firmware and device list for FX2-based analyzers.
- [Saleae documentation](https://docs.saleae.com/) — Logic 2, extensions, automation, MCP and MSO API; also served as `llms-*.txt` files for agents.
- [logic2-automation API docs](https://saleae.github.io/logic2-automation/) — Manager/Capture reference and getting-started script.
- [High-Level Analyzer extensions](https://www.saleae.com/support/extensions-api/extensions/high-level-analyzer-extensions) — HLA structure, settings, result types.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Interactive capture/decode (FOSS) | PulseView + sigrok-cli ([downloads](https://sigrok.org/wiki/Downloads)) | GPL-3.0; 100+ decoders; use nightlies |
| Saleae hardware software | [Logic 2](https://www.saleae.com/pages/downloads) | Free, Saleae hardware only; Windows/macOS/Linux, x64 and ARM64 |
| Scripted Saleae captures | [logic2-automation](https://github.com/saleae/logic2-automation) | Apache-2.0; gRPC client, `pip install logic2-automation` ([PyPI](https://pypi.org/project/logic2-automation/)) |
| Saleae low-level analyzers (C++) | [SampleAnalyzer SDK template](https://github.com/saleae/SampleAnalyzer) | MIT; only when an HLA cannot work from existing frames |
| Shared HLAs and measurements | [Saleae Marketplace](https://marketplace.saleae.com/) | Free community extensions; read the code before use |
| Windows USB driver for fx2 clones | [Zadig](https://zadig.akeo.ie/) | GPL-3.0; bind WinUSB |
| USB into WSL2 | [usbipd-win](https://github.com/dorssel/usbipd-win) | GPL-3.0; `usbipd attach --wsl` |
| Waveform viewer for VCD | GTKWave (gtkwave.sourceforge.net) | GPL-2.0; site bot-blocks scripted checks |
| USB packet analysis | [Wireshark USB capture setup](https://wiki.wireshark.org/CaptureSetup/USB) | GPL-2.0; opens sigrok `usb_request` PCAP |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive Logic 2: captures, analyzers, exports | [Saleae Logic 2 MCP server](https://docs.saleae.com/mcp/guides/getting-started) | Official (Saleae), built into Logic 2; Settings > Automation; Streamable HTTP on 127.0.0.1:10530; experimental; Logic 8/Pro 8/Pro 16 |
| Run sigrok-cli captures and decoders | [sigrok-mcp-server](https://github.com/kenosinc/sigrok-mcp-server) | Community (Kenos), MIT; wraps sigrok-cli over stdio; small project |

sigrok-cli and the logic2-automation package via shell or Python are usually simpler and more reproducible than either server.

## Learning
- [sigrok protocol decoder list](https://sigrok.org/wiki/Protocol_decoders) — read existing `pd.py` files (uart, i2c, spi) as the best decoder-writing examples.
- [Saleae docs: extensions guides](https://docs.saleae.com/) — HLA and measurement tutorials with templates.

## Quick references
- `sigrok-cli -L` (installed drivers, formats, decoders) and `sigrok-cli -P <dec> --show` (decoder options and channels).
- [logic2-automation getting started](https://saleae.github.io/logic2-automation/) — the minimal capture/export script.

## Communities
- [Saleae discussion forum](https://discuss.saleae.com/) — staff answer; insider build notes.
- sigrok IRC `#sigrok` on Libera.Chat and the sigrok-devel mailing list (linked from the sigrok wiki).
- [EEVblog Test Equipment forum](https://www.eevblog.com/forum/testgear/) — hardware comparisons and clone reports.
