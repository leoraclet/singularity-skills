# Virtual Machines: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [QEMU docs](https://www.qemu.org/docs/master/) — system emulation options, `qemu-img`, accelerators, devices.
- [libvirt docs](https://libvirt.org/docs.html) — domain XML, networks, storage pools, `virsh` reference.
- [cloud-init docs](https://docs.cloud-init.io/) — NoCloud datasource, module reference, `cloud-init schema`.
- [Proxmox VE docs](https://pve.proxmox.com/pve-docs/) — `qm`, cloud-init templates, storage, vzdump.
- [virt-install man page](https://github.com/virt-manager/virt-manager/blob/main/man/virt-install.rst) — `--osinfo` requirement, `--cloud-init`, `--tpm`, `--import`.
- [Proxmox `qm` reference](https://pve.proxmox.com/pve-docs/qm.1.html) and [Cloud-Init Support](https://pve.proxmox.com/wiki/Cloud-Init_Support) — `import-from`, CPU types, cloud-init templates.
- [Packer docs](https://developer.hashicorp.com/packer) — QEMU/Proxmox builders (BUSL-1.1).
- [WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config) — `.wslconfig` `nestedVirtualization`.

## Claims verified against sources (2026-11-30)
- virt-install fails when no OS is set or detected (since 2022); detection only for URL/CDROM installs, so `--import` needs `--osinfo`; `detect=on,name=OSNAME` fallback; `--cloud-init user-data=`; `--tpm emulator`: [virt-install.rst](https://github.com/virt-manager/virt-manager/blob/main/man/virt-install.rst). Generic IDs `linux2016`…`linux2024` exist in [osinfo-db `data/os/libosinfo.org`](https://gitlab.com/libosinfo/osinfo-db/-/tree/main/data/os/libosinfo.org).
- NoCloud: volume label `CIDATA`/`cidata`, `user-data` and `meta-data` both required, `meta-data` must contain `instance-id`: [cloud-init NoCloud](https://docs.cloud-init.io/en/latest/reference/datasources/nocloud.html).
- Template image: `/etc/machine-id` empty (recommended) or missing: [machine-id(5)](https://www.freedesktop.org/software/systemd/man/latest/machine-id.html).
- `qm` `import-from`, `qm importdisk` alias of `qm disk import`, `virtio-scsi-single`, `tpmstate0`: [qm(1)](https://pve.proxmox.com/pve-docs/qm.1.html); cloud-init template steps: [Cloud-Init Support](https://pve.proxmox.com/wiki/Cloud-Init_Support); UI default CPU `x86-64-v2-AES`, `host` breaks live migration across differing CPUs, guest agent for shutdown/snapshots: [PVE admin guide, QEMU/KVM](https://pve.proxmox.com/pve-docs/chapter-qm.html).
- Rule of thumb (labelled): TCG 10-50× slower than KVM.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Hypervisor | QEMU/KVM | GPL-2; the base of libvirt, Proxmox, many clouds |
| VM management | libvirt + virt-install / virt-manager | LGPL / GPL; `virsh` CLI and GUI |
| Image editing and generalizing | [libguestfs](https://libguestfs.org/) (`virt-customize`, `virt-sysprep`) | LGPL/GPL; modify images offline, clear machine-id/keys |
| Cloud images | [Ubuntu](https://cloud-images.ubuntu.com/), [Debian](https://cloud.debian.org/images/cloud/) | Free; cloud-init-ready qcow2 |
| VMs and system containers | [Incus](https://linuxcontainers.org/incus/) | Apache-2.0; LXD fork, simple CLI for VMs |
| Quick Linux VMs on macOS/Linux | [Lima](https://lima-vm.io/) | Apache-2.0; cloud-init based, file sharing |
| Dev VMs from a file | Vagrant + [vagrant-libvirt](https://vagrant-libvirt.github.io/vagrant-libvirt/) | BUSL-1.1 / MIT |
| Image builds | Packer | BUSL-1.1; consider plain scripts + cloud-init for CI |
| VM backup | [Proxmox Backup Server](https://www.proxmox.com/en/products/proxmox-backup-server/overview) | AGPL-3; dedup, incremental |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Proxmox VE nodes, VMs, snapshots, logs | [ProxmoxMCP-Plus](https://github.com/im-xiangda-li/ProxmoxMCP-Plus) | Community, MIT; API token; start read-only, approve mutating tools |

No mature MCP server as of Nov 2026 for libvirt, QEMU, Incus or Lima; drive them via `virsh`, `virt-install`, `incus` and `limactl`.

## Learning (books, courses, guides)
- [ArchWiki: QEMU](https://wiki.archlinux.org/title/QEMU) and [KVM](https://wiki.archlinux.org/title/KVM) — practical, distro-agnostic setup and troubleshooting.
- [Red Hat: Configuring and managing virtualization](https://docs.redhat.com/) — libvirt, virtio, performance tuning (RHEL docs).

## Communities / where experts answer
- [Proxmox Forum](https://forum.proxmox.com/) — Proxmox VE and PBS issues; staff answer.
- [r/homelab](https://www.reddit.com/r/homelab/) and [Server Fault](https://serverfault.com/) — KVM, networking, passthrough.
- libvirt and QEMU mailing lists (linked from each project site) — bugs and developer answers.
