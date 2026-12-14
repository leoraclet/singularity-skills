# Linux Troubleshooting: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [man7.org Linux man pages](https://man7.org/linux/man-pages/) — authoritative syscall, `/proc`, and tool documentation.
- [Linux kernel docs](https://docs.kernel.org/) — PSI (`accounting/psi`), cgroup v2 (`admin-guide/cgroup-v2`), sysctls.
- [Kernel PSI documentation](https://docs.kernel.org/accounting/psi.html) — meaning of `some`/`full` and the avg10/60/300 windows.
- [systemd documentation](https://systemd.io/) — units, `journalctl`, resource limits (`LimitNOFILE`, `MemoryMax`).
- [Red Hat Enterprise Linux docs](https://docs.redhat.com/) — SELinux troubleshooting, performance tuning guides.

## Claims verified against sources (2026-11-30)
- First-60-seconds command list, vmstat `r` > CPU count = saturation, `si`/`so` non-zero = memory pressure, `st` = stolen time, retransmits as network/server issue: [Netflix 60s article (PDF copy on brendangregg.com)](https://www.brendangregg.com/Articles/Netflix_Linux_Perf_Analysis_60s.pdf).
- `%util` does not reflect the limits of devices that serve requests in parallel (RAID, SSD); `aqu-sz`, `r_await`/`w_await` include queue time; `-z` omits idle devices: [iostat(1)](https://man7.org/linux/man-pages/man1/iostat.1.html).
- PSI `some`/`full` definitions, avg10/60/300 windows, per-cgroup `*.pressure` files, system-wide CPU `full` reported as 0: [kernel PSI doc](https://docs.kernel.org/accounting/psi.html).
- Rules of thumb with no authoritative threshold (labelled in the skill): `st` > ~5%, PSI memory `some` > ~10%.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CPU/disk/net stats | sysstat (`mpstat`, `pidstat`, `iostat`, `sar`) | GPL-2; the 60-second checklist tools |
| Historical resource view | atop | GPL-2; per-process history across reboots |
| Tracing and profiling | [bpftrace](https://bpftrace.org/), [bcc tools](https://github.com/iovisor/bcc) | Apache-2.0; `execsnoop`, `biolatency`, `opensnoop` |
| CPU profiling | `perf` | GPL-2; on-CPU flame graphs |
| Python processes | [py-spy](https://github.com/benfred/py-spy) | MIT; dump/record without restarting |
| Syscall tracing | `strace`, `ltrace` | LGPL/GPL; what a hung process waits on |
| Explain a command | [explainshell](https://explainshell.com/) | Free web tool; flags from man pages |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Live metrics, processes, logs of monitored hosts | [Netdata MCP](https://learn.netdata.cloud/docs/netdata-ai/mcp) | Official (Netdata), GPL-3.0; built into the Netdata agent; read-only queries |

On the host itself use the built-in shell: sysstat, `perf`, `strace` and bpftrace have no mature MCP server as of Nov 2026.

## Learning (books, courses, guides)
- [Brendan Gregg: USE method](https://www.brendangregg.com/usemethod.html) — utilization, saturation, errors per resource; the site also covers perf and eBPF.
- [Brendan Gregg: Linux Performance](https://www.brendangregg.com/linuxperf.html) and [Flame Graphs](https://www.brendangregg.com/flamegraphs.html) — tool maps per subsystem, perf/eBPF one-liners, CPU profiling workflow.
- [Netflix: Linux Performance Analysis in 60,000 Milliseconds](https://netflixtechblog.com/linux-performance-analysis-in-60-000-milliseconds-accc10403c55) — origin of the first-60-seconds checklist.
- Gregg, *Systems Performance* (2nd ed., Addison-Wesley) — the reference on Linux performance methodology.
- [ArchWiki](https://wiki.archlinux.org/) — distro-agnostic, accurate pages on systemd, networking, filesystems.
- [Julia Evans zines](https://wizardzines.com/) (paid, some free) — approachable guides to strace, perf, networking.

## Communities / where experts answer
- [Server Fault](https://serverfault.com/) — production server problems.
- [Unix & Linux Stack Exchange](https://unix.stackexchange.com/) — shell, tools, kernel behavior.
