---
name: embedded-protocols
description: Implementing and debugging embedded communication buses and links — UART, I2C, SPI, CAN/CAN FD, USB, Ethernet, RS-485/Modbus, and 1-Wire — including timing, electrical layer, framing, error handling, and driver design. Use when writing a peripheral driver or protocol stack, a sensor or device doesn't respond, data is corrupted, a bus hangs, or designing a framed serial protocol between devices. Mots-clés FR — bus de communication, liaison série, bus I2C, bus SPI, bus CAN, port USB, RS-485, pilote de périphérique, capteur qui ne répond pas, trames corrompues, bus bloqué, protocole série, microcontrôleur
license: MIT
---

# Embedded Communication Protocols

Debug from the bottom: **electrical → timing → framing → protocol → application.** Put a
logic analyzer (with decoder) or scope on the bus before changing code. Capture settings,
decoder stacking and custom decoders in PulseView/sigrok or Saleae Logic 2: `logic-analyzers`.

## UART

- Both sides: baud, data bits, parity, stop bits, flow control. Baud error budget: total
  mismatch < ~2-3% (check clock source: internal RC oscillators can be ±1-5%).
- TX→RX crossover; levels (3.3 V TTL vs RS-232 ±12 V vs RS-485 differential).
- RX via DMA into a ring buffer + **idle-line interrupt** for variable-length frames. Handle
  overrun/framing/noise error flags (an uncleared overrun flag can stop reception entirely on
  some MCUs).
- Design framed protocols: start delimiter or COBS/SLIP framing, length, type, payload, CRC-16/32,
  sequence number; timeouts and retransmission; version field. Never rely on "a read returns a
  whole message".

## I2C

- Open drain: pull-ups required; size so rise time meets spec (100 kHz: t_r ≤ 1000 ns;
  400 kHz: ≤ 300 ns; 1 MHz Fm+: ≤ 120 ns) with bus capacitance (≤ 400 pF Sm/Fm, ≤ 550 pF Fm+):
  `R_max ≈ t_r/(0.8473·C_bus)`; min R from sink current (`R_min = (Vdd − 0.4 V)/I_OL`, I_OL
  3 mA Sm/Fm, 20 mA Fm+). Pick the largest R that meets rise time (lower power); verify the
  edge on a scope, since C_bus estimates are usually low.
- Addresses: datasheets give 7-bit (0x48) or 8-bit with R/W (0x90/0x91). Most APIs want
  7-bit. Scan the bus to confirm.
- Repeated start for register reads (write register address, Sr, read); some devices require
  it, some forbid a stop in between.
- **Bus hang** (slave holds SDA low after MCU reset mid-transaction): recover by toggling SCL
  9+ times as GPIO until SDA releases, then a STOP. Implement this at init.
- Clock stretching: some masters (and bit-bang/older Raspberry Pi) handle it badly.
- Timeouts on every transaction; NACK handling (device busy, e.g. EEPROM during write cycle →
  poll with ACK polling).

## SPI

- **Mode** (CPOL/CPHA) must match: mode 0 (idle low, sample rising) is most common; check the
  device timing diagram, not the name. Bit order (MSB first usually), word size.
- CS: active low usually; some devices need CS toggled per transaction/frame; keep CS high
  during MCU reset (pull-up). Respect setup/hold/CS-to-clock times at your SCLK.
- Signal integrity limits speed over wires/long traces (ringing on SCLK causes double
  clocking). Series resistors (22-47 Ω) at the driver.
- Multiple devices: MISO must be tri-stated by unselected slaves (some don't: check).
- DMA for bulk transfers; full-duplex: you receive while transmitting (dummy bytes).

## CAN / CAN FD

- Termination 120 Ω at **both** physical ends (~60 Ω measured between CANH/CANL with power
  off). Stub lengths short. Common ground reference.
- Bit timing: same nominal bit rate on all nodes; sample point ~75-87.5% (CANopen/J1939
  conventions); clock tolerance tighter at high rates. CAN FD data phase needs transmitter
  delay compensation.
- Acknowledgment: a lone node gets ACK errors (needs at least one other node). Watch error
  counters: TEC > 255 → **bus-off**; implement recovery policy.
- Filters/masks in hardware to reduce CPU load; IDs determine priority (lower ID wins
  arbitration).
- Higher layers: CANopen, J1939, ISO-TP (multi-frame), UDS diagnostics.
- CAN FD frames break classic CAN 2.0 controllers on the same bus (they flag error frames):
  every node must be FD-tolerant. CAN XL (ISO 11898-1:2024, up to 2048-byte payload) needs
  XL-capable controllers and transceivers.

## USB

Use the vendor/TinyUSB stack; don't write enumeration from scratch. Common issues: D+/D−
swapped, missing 5.1 kΩ CC pull-downs on Type-C device (no VBUS from C-C cables; one resistor
**per CC pin**, never one shared by both), crystal
accuracy (FS needs ±0.25%; crystal-less needs clock recovery support), descriptors wrong (use
a USB descriptor checker; `lsusb -v`, Wireshark usbmon, USBView), VID/PID, USB suspend current
limits. CDC-ACM for serial, HID needs no drivers, MSC for drag-and-drop update.

## Ethernet

PHY strap pins (address, mode), RMII 50 MHz reference clock source and direction, MDIO
reads of PHY ID registers to confirm comms, link LEDs, MAC address uniqueness. lwIP: enough
pbufs/heap, thread-safety (core locking), checksum offload settings consistent.

## RS-485 / Modbus RTU

Termination at both ends, fail-safe biasing; driver enable (DE) timing: assert before the
first bit, release after the **last stop bit** has left the shift register (TC flag, not TXE).
Modbus RTU: 3.5-character silent interval framing (above 19200 baud use the fixed 1.75 ms
inter-frame and 750 µs inter-character values from the serial-line spec), CRC-16 (poly 0xA001
reflected, init 0xFFFF, low byte sent first), slave address, exceptions. Default serial format
is 8E1; 8N1 must use 2 stop bits to stay compliant.

## Driver design

Separate the bus driver (transfers, errors, timeouts) from device drivers (register map,
semantics). Every transfer returns a status. Bound every wait. Make retries explicit and
limited. Log bus errors with counters for field diagnosis. Unit-test device drivers against
a fake bus (see `firmware-testing`).

For Modbus/Profinet/EtherCAT/OPC UA in PLC systems, see `industrial-automation-plc`; for DBC decoding, UDS and OBD-II on vehicle CAN, see `automotive-electronics`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

A logic-analyzer or scope capture shows correct electrical levels, timing, and decoded frames
on the real bus; every transfer has a timeout and an error path that was exercised (unplugged
device, NACK, CRC error, bus-off or hang recovery); error counters are exposed for field
diagnosis.
