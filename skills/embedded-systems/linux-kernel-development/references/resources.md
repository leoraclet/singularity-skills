# Linux kernel development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Linux kernel documentation](https://docs.kernel.org/) — driver API, core API, subsystem guides.
- [Submitting patches](https://docs.kernel.org/process/submitting-patches.html) — DCO, Fixes tags, subject style, review etiquette.
- [Kernel coding style](https://docs.kernel.org/process/coding-style.html) — the rules checkpatch enforces.
- [Driver model](https://docs.kernel.org/driver-api/driver-model/index.html) — buses, devices, drivers, devres (`devm_*`).
- [Writing devicetree bindings](https://docs.kernel.org/devicetree/bindings/writing-bindings.html) — dt-schema rules and review expectations.
- [DMA API guide](https://docs.kernel.org/core-api/dma-api-howto.html) — coherent vs streaming mappings.
- [Dynamic debug](https://docs.kernel.org/admin-guide/dynamic-debug-howto.html), [ftrace](https://docs.kernel.org/trace/ftrace.html), [KASAN](https://docs.kernel.org/dev-tools/kasan.html), [kgdb](https://docs.kernel.org/process/debugging/kgdb.html) — debugging references.
- [Rust in the kernel](https://docs.kernel.org/rust/index.html) — quick start, requirements, coding guidelines.
- [kernel.org releases](https://www.kernel.org/category/releases.html) — LTS list and projected EOL.
- [Civil Infrastructure Platform (CIP) SLTS](https://www.cip-project.org/) — 10-year super-LTS kernels for industrial products.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Patch prep, send, trailers | [b4](https://b4.docs.kernel.org/) | GPL-2.0; `b4 prep`, `b4 send`, `b4 am`, `b4 trailers` |
| Style check | `scripts/checkpatch.pl` (in tree) | GPL-2.0 |
| Who to CC | `scripts/get_maintainer.pl` (in tree) | GPL-2.0 |
| Semantic checks | [sparse](https://sparse.docs.kernel.org/), [Coccinelle](https://coccinelle.gitlabpages.inria.fr/website/) | Both run via kernel make targets (`C=1`, `coccicheck`) |
| Fast VM boot of a tree | [virtme-ng](https://github.com/arighi/virtme-ng) | GPL-2.0 |
| DT schema validation | [dtschema](https://github.com/devicetree-org/dt-schema) | BSD-2-Clause; `make dt_binding_check` |
| Tracing | [trace-cmd / KernelShark](https://www.trace-cmd.org/) | GPL; ftrace front end |
| Source browsing | [Bootlin Elixir](https://elixir.bootlin.com/linux/latest/source) | Free; cross-reference by version |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Search lore.kernel.org list archives | [kernel-lore-mcp](https://github.com/mjbommar/kernel-lore-mcp) | Community, MIT, very small project; local mirror index; `b4` and lore search URLs do the same |
| GDB session for kgdb/QEMU | [gdb-mcp](https://github.com/Ipiano/gdb-mcp) | Community, MIT, small project; drives GDB/MI |

## Learning (books, courses, guides)
- [Bootlin Linux kernel and driver development training](https://bootlin.com/training/kernel/) — free slides and labs (CC-BY-SA: link, don't copy).
- [Linux Foundation LFD103: A Beginner's Guide to Linux Kernel Development](https://training.linuxfoundation.org/training/a-beginners-guide-to-linux-kernel-development-lfd103/) — free course: building, patches, mailing lists.
- [KernelNewbies](https://kernelnewbies.org/) — first patch guide, per-release change summaries.
- [LWN.net kernel index](https://lwn.net/Kernel/Index/) — authoritative articles on APIs and process (some articles paywalled for a week).
- Linux Device Driver Development, 2nd ed. (John Madieu, Packt) — current driver model, regmap, IIO.

## Quick references and cheat sheets
- [b4 contributor overview](https://b4.docs.kernel.org/en/latest/contributor/overview.html) — prep, send, trailers workflow.
- [Kernel config search (cateee.net LKDDb)](https://cateee.net/lkddb/web-lkddb/) — what each `CONFIG_` option does, by version.

## Communities / where experts answer
- [lore.kernel.org](https://lore.kernel.org/) — all lists; ask on the subsystem list from `MAINTAINERS`.
- [KernelNewbies mailing list](https://kernelnewbies.org/MailingList) — beginner questions.
- [Rust for Linux Zulip](https://rust-for-linux.zulipchat.com/) — Rust kernel questions.
