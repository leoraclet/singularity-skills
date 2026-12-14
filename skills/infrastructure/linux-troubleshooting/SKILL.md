---
name: linux-troubleshooting
description: Diagnosing Linux hosts and services — CPU, memory, disk, network, process, permission, and systemd problems — with the USE method and the right command for each resource. Use when a server or container is slow, out of memory, out of disk, a service won't start, a port is unreachable, or permissions/SELinux block something. Mots-clés FR — dépannage Linux, diagnostic serveur, serveur lent, mémoire saturée, disque plein, service qui ne démarre pas, port inaccessible, problème de droits, analyse de performances, supervision, journaux système, administration système
license: MIT
---

# Linux Troubleshooting

## First 60 seconds (overview before deep dive)

```bash
uptime                       # load avg vs. core count (nproc); rising or falling?
dmesg -T | tail -30          # OOM kills, disk/NIC errors, segfaults
vmstat 1 5                   # r (run queue) > cores = CPU saturation; si/so > 0 = swapping; wa = I/O wait; st > ~5% on a VM = stolen by hypervisor/credits (rule of thumb)
mpstat -P ALL 1 3            # one hot core = single-threaded bottleneck
pidstat 1 3                  # which process is using CPU
iostat -xz 1 3               # high await + growing aqu-sz = saturated (%util ~100 means saturated only on single-queue HDDs, not SSD/NVMe/RAID)
free -m                      # use 'available', not 'free'
sar -n DEV 1 3               # NIC throughput vs. link speed
sar -n TCP,ETCP 1 3          # retrans/s > 0 sustained = network loss or overloaded peer
ss -s; ss -tlnp              # socket summary; who listens on which port
top -bn1 | head -20          # confirm (batch mode; never interactive top/htop)
```

`mpstat`/`pidstat`/`iostat`/`sar` need the **sysstat** package; if absent use `vmstat`,
`/proc/pressure/{cpu,memory,io}` (PSI), and `ps`. `dmesg`/`ss -p` may need `sudo -n`.

**USE method**: for each resource (CPU, memory, disk, network, file descriptors, locks), check
**U**tilization, **S**aturation (queueing), **E**rrors. Errors first; they're cheap to check and
often decisive.

PSI (`/proc/pressure/*`, or `cpu.pressure`/`memory.pressure`/`io.pressure` per cgroup v2) is the
direct saturation signal: `some avg10` = % of time at least one task stalled. As a rule of thumb (the kernel doc sets no threshold), sustained memory
`some` above ~10% or any `full` stall means the workload is short of that resource even if
utilization looks fine. System-wide `cpu` `full` is always 0 (only meaningful per cgroup).

## When the overview is not enough

| Question | Tool (bcc/bpftrace names; may be `*-bpfcc` on Debian/Ubuntu) |
|---|---|
| CPU busy but `top` shows nothing | `execsnoop` (short-lived processes, crash-looping scripts) |
| Where is CPU going | `perf top`; `perf record -F 99 -a -g -- sleep 30` then flame graph |
| Run-queue latency | `runqlat` |
| Disk latency distribution / outliers | `biolatency`, `biosnoop` |
| Which files are opened or failing | `opensnoop -x` (failed opens only) |
| TCP retransmits / resets | `tcpretrans`, `tcplife` |
| Crashed process | `coredumpctl list`, `coredumpctl info PID`, `coredumpctl gdb PID` |
| Failing disk | `smartctl -a /dev/sdX`, `nvme smart-log /dev/nvme0` (media errors, wear) |

## By symptom

| Symptom | Commands | Common causes |
|---|---|---|
| Service won't start | `systemctl --failed`, `systemctl status X --no-pager -l`, `journalctl -u X -b --no-pager -n 100`, `systemd-analyze verify X.service` | Bad config (run its config test: `nginx -t`, `sshd -t`), port in use, missing env/file, permissions |
| Port unreachable | `ss -tlnp` (bound to 127.0.0.1 vs 0.0.0.0?), `curl -v localhost:PORT`, `nft list ruleset`/`iptables -S`, cloud security group | Listening on wrong interface, firewall, service down, DNS |
| Disk full | `df -h`, `df -i` (inodes!), `du -xh / --max-depth=2 \| sort -h \| tail`, `lsof +L1` (deleted-but-open files) | Logs, deleted files held open, docker images/volumes (`docker system df`) |
| Memory / OOM | `dmesg -T \| grep -i oom`, `ps aux --sort=-rss \| head`, `/sys/fs/cgroup/.../memory.max` and `memory.events` (`oom_kill` count), `systemd-cgtop` | Leak, cgroup/container limit lower than host RAM, page cache is not a problem |
| High load, low CPU | `vmstat` (b, wa), `iostat -xz`, `ps -eo state,pid,cmd \| grep '^D'` | Processes in D state waiting on disk/NFS |
| Permission denied as root | `ls -lZ`, `ausearch -m avc -ts recent`, `getenforce`; AppArmor: `dmesg \| grep apparmor` | SELinux/AppArmor, mount `noexec`/`ro`, capabilities, immutable attr (`lsattr`) |
| Slow boot | `systemd-analyze blame`, `systemd-analyze critical-chain` | A unit waiting on network-online or a timed-out mount |
| Clock / TLS / Kerberos errors | `timedatectl`, `chronyc tracking` | NTP unsynchronized, large offset |
| DNS issues | `resolvectl status`, `dig @server name`, `/etc/resolv.conf`, `/etc/nsswitch.conf` | Wrong resolver, search domains, systemd-resolved stub |
| Too many open files | `cat /proc/PID/limits`, `ls /proc/PID/fd \| wc -l` | ulimit / systemd `LimitNOFILE` |
| Process hung | `cat /proc/PID/stack`, `timeout 30 strace -f -p PID -o out.txt`, `gdb -p PID -batch -ex 'thread apply all bt'` / `py-spy dump --pid PID` | Lock, blocked I/O, deadlock |

## Rules

- Check **recent changes** first: `journalctl --since "1 hour ago"`, package logs
  (`/var/log/dpkg.log`, `dnf history`), deploys, config management runs.
- In containers, limits come from the cgroup, not the host; tools like `free` can mislead.
- Read-only diagnosis first. Before restarting, capture the state you'd lose (stack dumps, logs).
- Fix the cause and also document/automate it (alert, log rotation, limit) so it doesn't recur.

For kernel driver bugs, oops decoding with KASAN/lockdep and kgdb, see `linux-kernel-development`.
Hardening (SSH, sudo, firewall, auditd, Lynis/OpenSCAP): see `system-hardening`.
Raspberry Pi undervoltage, throttling and SD corruption: see `raspberry-pi-sbc`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The cause is named with evidence (the command output that shows it), the fix is verified by the
same measurement returning to normal (and `systemctl --failed` empty for service issues), and a
guard against recurrence (alert, limit, rotation, config test in CI) is in place or ticketed.
