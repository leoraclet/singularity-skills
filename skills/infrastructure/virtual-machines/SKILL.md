---
name: virtual-machines
description: Creating, configuring, and troubleshooting virtual machines with QEMU/KVM, libvirt/virsh/virt-install, cloud-init, Packer, Vagrant, and Proxmox — acceleration checks, disk images, networking, golden images, and snapshots. Use when spinning up a VM for testing or CI, building VM templates or golden images, writing cloud-init user-data, a VM is slow, unreachable, or won't boot, or managing Proxmox/libvirt hosts. Mots-clés FR — machine virtuelle, virtualisation, VM, Proxmox, KVM, image dorée, modèle de VM, snapshot, instantané, VM lente, démarrage impossible, provisionnement, cloud-init, hyperviseur, bac à sable, environnement de test
license: MIT
---

# Virtual Machines

## Preflight

`ls /dev/kvm` and `grep -cE 'vmx|svm' /proc/cpuinfo` (>0); user in `kvm`/`libvirt` groups.
Nested: `/sys/module/kvm_{intel,amd}/parameters/nested`; WSL2 needs `nestedVirtualization=true`.
**No KVM → QEMU falls back to TCG emulation, roughly 10-50× slower** (rule of thumb; varies by workload). Say so instead of debugging "slowness".

## QEMU baseline

```bash
qemu-img create -f qcow2 -b base.qcow2 -F qcow2 vm.qcow2      # overlay; never write the base
qemu-system-x86_64 -accel kvm -cpu host -machine q35 -smp 4 -m 4G \
  -drive file=vm.qcow2,if=virtio -drive file=seed.iso,media=cdrom \
  -nic user,model=virtio-net-pci,hostfwd=tcp::2222-:22 -nographic
```

User-mode networking has no inbound access except `hostfwd`; use a bridge for LAN reachability.
Grow a disk: `qemu-img resize vm.qcow2 +20G`, then in the guest `growpart` + `resize2fs`/
`xfs_growfs` (cloud-init does this on first boot). Install `qemu-guest-agent` for clean
shutdown, quiesced snapshots, IP discovery.

Performance and portability defaults:
- Disks: virtio-blk or virtio-scsi with `cache=none` and `aio=io_uring` (or `native`) on
  production hosts; `discard=unmap` (plus `fstrim` in the guest) so thin images shrink.
  Compact an image offline with `qemu-img convert -O qcow2 SRC DST` or `virt-sparsify`.
- CPU: `-cpu host` is fastest but blocks live migration to hosts with a different CPU. In
  clusters use a named baseline model (`x86-64-v3`, or Proxmox's default `x86-64-v2-AES`).
- Long qcow2 snapshot/backing chains slow I/O: merge (`virsh blockcommit` / delete snapshots)
  once they are no longer needed.
- Windows guests: attach the virtio-win driver ISO at install (the installer sees no virtio
  disk otherwise). Windows 11 needs UEFI with Secure Boot (OVMF `*.secboot`) and a TPM 2.0
  (`swtpm`: `virt-install --tpm emulator`, Proxmox `tpmstate0`).

## cloud-init (NoCloud)

- Seed ISO labelled `cidata` with `user-data` (first line exactly `#cloud-config`) and
  `meta-data` (`instance-id: …`): `cloud-localds seed.iso user-data meta-data`.
- Runs once per instance-id: change it, or `cloud-init clean --logs --reboot` to re-run.
- Validate: `cloud-init schema -c user-data --annotate`. Debug: `cloud-init status --long`,
  `/var/log/cloud-init-output.log`.
- Cloud images have no password login: inject an SSH key (`ssh_authorized_keys`).

## libvirt

`qemu:///system` and `qemu:///session` are separate (session has no default NAT network).
`virsh net-start default && virsh net-autostart default` (NAT 192.168.122.0/24). Create from
an image: `virt-install --import --osinfo <id> --disk vm.qcow2 --cloud-init user-data=…`
(recent virt-install). Since 2022 virt-install fails when no OS is given or detected, and it
never detects for `--import`: pass `--osinfo` (`virt-install --osinfo list`; generic fallback
`--osinfo detect=on,name=linux2024`, or `linux2022` on older osinfo-db). A missing OS silently loses virtio defaults. `virsh console` needs a serial console in the guest; IP via `virsh
domifaddr <vm> --source agent`. Delete fully: `virsh undefine <vm> --remove-all-storage --nvram`.

## Golden images (Packer or manual)

Generalize before templating: `cloud-init clean`, **truncate** `/etc/machine-id` (empty file,
not deleted), remove SSH host keys, clear logs/shell history. Otherwise clones share
machine-id (same DHCP lease/IP) and host keys. Packer: `packer init` → `packer validate` →
`packer build -on-error=ask` while debugging.

## Proxmox

Template from a cloud image: `qm set <id> --scsihw virtio-scsi-single --scsi0
<storage>:0,import-from=/path/img.qcow2,discard=on` (or the older `qm disk import`, alias
`qm importdisk`) → `qm set <id> --ide2 <storage>:cloudinit --serial0 socket --vga serial0
--agent enabled=1` → `qm template` → `qm clone <id> <new> --full`. Without the guest agent
enabled, Terraform/Ansible providers that wait for the VM IP time out. Snapshots are
not backups: use vzdump / Proxmox Backup Server.

## Vagrant

`vagrant up --provider=libvirt` needs the `vagrant-libvirt` plugin. Vagrant and Packer are BUSL
since 2023 (see `tool-selection`); for CI, plain QEMU/libvirt + cloud-init is often enough.

## Troubleshooting

| Symptom | Check |
|---|---|
| Very slow | KVM not used (TCG), no virtio drivers, overcommitted host |
| No network | libvirt network not started, wrong bridge, guest DHCP, firewall |
| Can't SSH | Key not injected (cloud-init log), hostfwd port, sshd not started |
| Clones get same IP | machine-id not cleared |
| Won't boot | Firmware mismatch (BIOS vs UEFI/OVMF), disk bus not virtio-supported, wrong backing format |
| Live migration refused | `-cpu host` / CPU model not available on target, local disks without storage migration |
| Thin image keeps growing | No `discard=unmap` or no `fstrim` in guest; snapshot chain holding old blocks |

Homelab network design (VLANs, firewall VM, reverse proxy, VPN): see `network-engineering`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

KVM acceleration is confirmed (not TCG), the VM boots with virtio disk and NIC, cloud-init
reports `status: done` with no errors, you can SSH in with the injected key, and templates are
generalized (empty machine-id, no host keys) so two clones get distinct IPs and host keys.
