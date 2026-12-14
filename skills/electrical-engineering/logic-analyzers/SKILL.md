---
name: logic-analyzers
description: Expert use of logic analyzer software — PulseView/sigrok (sigrok-cli, fx2lafw and cheap CY7C68013A fx2 clones, stacked protocol decoders, writing Python decoders, .sr/srzip files) and Saleae Logic 2 (analyzers, triggers, glitch filter, analog channels, High-Level Analyzer and measurement extensions in Python, logic2-automation API, .sal captures, CSV/VCD/binary export, MCP server) — plus sample-rate rules, which tool for which job, and export to Python/pandas and Wireshark. Use when capturing or decoding UART, I2C, SPI, CAN, USB, 1-Wire or custom buses with a logic analyzer, choosing a sample rate or trigger, writing a sigrok decoder or Saleae HLA, scripting captures in CI or a test rig, or converting captures for analysis. Mots-clés FR — analyseur logique, PulseView, Saleae, décodeur de protocole, capture, bus UART, I2C, SPI, CAN, fréquence d'échantillonnage, déclenchement (trigger), analyse de trames, script Python, débogage de bus
license: MIT
---

# Logic Analyzers (sigrok/PulseView and Saleae Logic 2)

What correct bus behaviour looks like is in `embedded-protocols`; probing technique and when to
use a scope instead are in `hardware-debugging`. This skill is about getting a trustworthy
capture fast and turning it into data.

## Version check

- **Saleae Logic 2**: 2.4.x line (2.4.46 seen Aug 2026; Logic MSO support from 2.4.39).
  Check Help > About; insider builds ship features early. `pip show logic2-automation`
  (1.0.11 as of Nov 2026).
- **sigrok**: last tagged releases are old (libsigrok 0.5.2, libsigrokdecode 0.5.3, sigrok-cli
  0.7.2, PulseView 0.4.2). Use the **nightly builds** (Windows installer, Linux AppImage, macOS
  x86 DMG) for current decoders and drivers. Check `sigrok-cli --version` and
  `sigrok-cli -L` (lists drivers, formats, decoders).

## Which tool for which job

| Situation | Use |
|---|---|
| Saleae hardware | Logic 2 (sigrok drivers for Saleae Pro exist, but lose analog, speed and support) |
| Cheap 24 MHz fx2 clone, OLS, DSLogic, Rigol/Hantek via sigrok | PulseView for interactive, sigrok-cli for scripts |
| Bus at or above ~5 Mbit/s, or edge timing below ~50 ns | Saleae Logic Pro / fast analyzer; an fx2 clone cannot |
| Decoder for an obscure or in-house protocol | sigrok PD if it works on raw edges; Saleae HLA if it stacks on I2C/SPI/UART frames |
| Unattended capture in a test rig or CI | logic2-automation (Saleae) or sigrok-cli with `--time` and an output file |
| Analog quality: levels, ringing, rise time | Oscilloscope; analyzer analog channels only for slow levels and rails |
| Wireshark dissection | sigrok `usb_request` PCAP output (LS/FS USB); native SocketCAN for CAN |

## Sample rate, thresholds, triggers

- **Digital sampling is not Nyquist**: the analyzer sees one bit per sample. Rules:
  protocol decode needs **≥ 4× the bit rate** (UART/CAN samples mid-bit; 10× gives margin
  for jitter); timing measurements have ±1 sample error, so for 1% accuracy on a pulse sample
  at ≥ 100/pulse width; for SPI/I2C use ≥ 4× the clock frequency and more if setup/hold
  matters. Nyquist (≥ 2× bandwidth, ideally 5-10× for display) applies to the analog channels.
- More channels or analog enabled lowers the maximum digital rate (USB bandwidth). Enable only
  the channels you need, then confirm the rate the app actually set.
- Thresholds: match the logic family. fx2 clones have a fixed input threshold set by the chip
  (V_IH about 2 V on CY7C68013A): **1.8 V logic is unreliable** without a level shifter. Logic
  Pro 8/16 select 1.2/1.8/3.3 V.
- Common ground at the DUT, short ground leads; one ground per few signals on fast buses.
  Crosstalk in long flying leads shows up as phantom edges, not as analog noise.
- Trigger on the failure, not the start: falling edge of CS, a pulse wider than the bit time
  (UART break, I2C clock stretch), or an edge qualified by other channels' states. For rare
  events capture continuously with a ring buffer (Saleae looping/`trim_data_seconds`) and stop
  on the condition.
- Glitch filter (Saleae, per channel, minimum pulse width) hides ringing-induced double edges;
  only use it once you have checked on a scope that the glitches are measurement artefacts.

## Core workflow

1. Write down the expected bus parameters (rate, mode, address, polarity) from the firmware
   config, not memory.
2. Wire probes (signal + ground), enable only needed channels, set threshold and sample rate by
   the rules above.
3. Set a trigger on the event of interest; capture with enough pre-trigger to see the setup.
4. Add the analyzer/decoder; stack the higher layer (I2C → EEPROM, SPI → flash, UART →
   Modbus) so you read transactions, not bytes.
5. Verify decoder settings match reality: a decode with framing/parity errors on every byte
   means wrong baud/mode, not a broken device.
6. Measure timing (setup/hold, inter-byte gaps, clock frequency) with cursors or measurement
   extensions; compare against the datasheet minimums.
7. Save the raw capture (`.sal` / `.sr`) with the trigger settings and a note; export the
   decoded table for analysis. A screenshot is not evidence.

## sigrok / PulseView

```bash
sigrok-cli --scan                                   # find devices
sigrok-cli -d fx2lafw --show                        # supported rates/options
sigrok-cli -d fx2lafw --config samplerate=12m --channels D0=SCL,D1=SDA \
  --time 2s --triggers SCL=f --wait-trigger -o cap.sr
sigrok-cli -i cap.sr -P i2c:scl=SCL:sda=SDA,eeprom24xx -A eeprom24xx   # stacked, filtered
sigrok-cli -i cap.sr -P uart:baudrate=115200:rx=D2 -B uart=rx > rx.bin  # binary payload out
sigrok-cli -i cap.sr -O vcd -o cap.vcd                                   # convert format
sigrok-cli -i saleae.vcd -I vcd -P spi:clk=clk:mosi=mosi:miso=miso:cs=cs # decode a Saleae export
```

- Decoder channel options use the capture's channel names (`D0` or the names you assigned).
- `-A dec=ann1:ann2` selects annotation classes; `-P ... --protocol-decoder-samplenum` adds sample
  numbers for scripting; `--continuous` streams (pipe `-O binary` to a file).
- fx2 clones: firmware (fx2lafw) uploads at each plug-in; on Windows bind the device to WinUSB
  with Zadig; on Linux install the sigrok udev rules. 24 MS/s is the ceiling; sustained rates
  with 8 channels depend on the host USB, so test the rate you need before trusting a capture.
  Do not use Saleae software with clones (licence and firmware terms).
- PulseView: add a decoder from the toolbar, then stack a higher decoder from the decoder trace's
  menu; save the session setup so decoders and channel names come back. Right-click a decoder
  row to export its annotations.
- `.sr` (srzip v2) is a ZIP: `version`, INI-style `metadata` (`samplerate`, `unitsize`,
  `total probes`, `probeN`), and chunked `logic-1-1`, `logic-1-2`, ... sample files
  (`unitsize` bytes per sample, bit N = probe N+1); analog channels in `analog-1-<ch>-<n>`.

Custom decoder: read [references/sigrok-decoder.md](references/sigrok-decoder.md) when writing
or debugging a sigrok protocol decoder.

## Saleae Logic 2

- Analyzers: built-in (Async Serial, I2C, SPI, CAN, 1-Wire, USB LS/FS, I2S, Manchester, ...)
  feed the data table, search bar and terminal view. Use the data table search to jump to an
  address or value instead of scrolling.
- Measurements: drag-select a range for frequency, duty, pulse widths; timing markers for
  deltas. Extend with measurement extensions (Python, `saleae.measurements`; the older
  `saleae.range_measurements` module is deprecated).
- **High-Level Analyzers** (Python, run inside Logic 2) take frames from an analyzer and emit new
  frames. Create one from Extensions > Create Extension, edit, then "Reload source files".
  `extension.json` lists the classes. Only the bundled Python and stdlib are reliable; vendor
  pure-Python dependencies into the extension folder.

```python
from saleae.analyzers import HighLevelAnalyzer, AnalyzerFrame, NumberSetting

class RegWrites(HighLevelAnalyzer):
    """Turns I2C writes to one device into 'reg = value' frames."""
    dev = NumberSetting(label='7-bit address', min_value=0, max_value=127)
    result_types = {'wr': {'format': 'reg {{data.reg}} = {{data.val}}'}}

    def __init__(self):
        self.on, self.buf, self.t0 = False, [], None

    def decode(self, frame: AnalyzerFrame):
        if frame.type == 'address':
            self.on = frame.data['address'][0] == int(self.dev) and not frame.data['read']
            self.buf, self.t0 = [], frame.start_time
        elif frame.type == 'data' and self.on:
            self.buf.append(frame.data['data'][0])
        elif frame.type == 'stop' and self.on and len(self.buf) >= 2:
            return AnalyzerFrame('wr', self.t0, frame.end_time,
                                 {'reg': hex(self.buf[0]), 'val': bytes(self.buf[1:]).hex()})
```

Frame types and data keys per analyzer: I2C `start`/`address`/`data`/`stop` (`address`,
`read`, `data` as bytes), Async Serial `data` (`data` bytes, `error`), CAN `identifier_field`,
`data_field`, `crc_field`. Check the HLA frame-format reference for SPI and others. A
protocol that needs raw-sample access requires the C++ Analyzer SDK, or use sigrok instead.

## Automation

Saleae (enable Preferences > Automation, default gRPC port 10430, or let `Manager.launch()`
start Logic 2 with `--automation`):

```python
from saleae import automation

with automation.Manager.connect(port=10430) as mgr:
    dev = automation.LogicDeviceConfiguration(
        enabled_digital_channels=[0, 1, 2, 3], digital_sample_rate=50_000_000,
        digital_threshold_volts=3.3)                       # Logic Pro only
    cap_cfg = automation.CaptureConfiguration(
        capture_mode=automation.DigitalTriggerCaptureMode(
            trigger_type=automation.DigitalTriggerType.FALLING, trigger_channel_index=3,
            after_trigger_seconds=0.5))
    with mgr.start_capture(device_configuration=dev, capture_configuration=cap_cfg) as cap:
        cap.wait()
        spi = cap.add_analyzer('SPI', label='spi', settings={
            'MISO': 0, 'Clock': 1, 'MOSI': 2, 'Enable': 3})   # names as in the app's UI
        cap.export_data_table(filepath='out/spi.csv', analyzers=[spi])
        cap.export_raw_data_csv(directory='out', digital_channels=[0, 1, 2, 3])
        cap.save_capture(filepath='out/run.sal')
```

- Sample rates must be ones the app offers for the enabled channels, or `start_capture` raises;
  catch `DeviceError`. Analyzer `settings` keys are the exact UI labels.
- `TimedCaptureMode(duration_seconds=...)`, `ManualCaptureMode` + `cap.stop()`, `glitch_filters=
  [GlitchFilterEntry(channel_index, pulse_width_seconds)]`, `export_raw_data_binary`,
  `mgr.load_capture(path)` to re-analyse saved captures, `add_high_level_analyzer` for HLAs.
- Logic MSO is driven by its own `saleae-mso-api` package (Saleae's pip index), not this API.
- CI/test rig: one capture per test case, assert on the exported table (e.g. every write ACKed,
  max inter-byte gap), keep the `.sal` as an artefact on failure.

sigrok: script sigrok-cli (capture to `.sr`, decode with `-P`/`-A`, parse stdout), or bind
libsigrok via its Python bindings when you need streaming. Keep scripts on sigrok-cli unless
streaming is required: the bindings vary between builds.

## Integration

- **pandas**: Saleae digital CSV is transitions-only (time, one column per channel); forward-fill
  rather than resample. Analyzer tables are one row per frame:
  `df = pd.read_csv('out/spi.csv')`. For `.sr`: `zipfile` + `numpy.frombuffer(chunk, dtype=uint8)`
  then `np.unpackbits(..., bitorder='little')` per `unitsize`.
- **Wireshark** (USB): `sigrok-cli -i usb.sr -P usb_signalling:signalling=full-speed:dp=D0:dm=D1,usb_packet,usb_request -B usb_request=pcap > usb.pcap`
  then open in Wireshark (usbmon link type; filters and tshark in `wireshark`). Low-speed works with fx2; full-speed needs
  ≥ ~50-100 MS/s; high-speed needs a USB protocol analyzer or host-side usbmon/USBPcap.
- **Wireshark** (CAN): the analyzer decodes bit-level problems (stuffing, sample point, error
  frames) on the transceiver's RX pin; for traffic analysis use a CAN adapter with SocketCAN and
  capture `can0` in Wireshark or `candump` directly.
- **VCD** export (both tools) opens in GTKWave and imports into PulseView or sigrok-cli, so a
  Saleae capture can be decoded with a sigrok decoder.

## Traps and fixes

| Symptom | Cause / fix |
|---|---|
| Random decode errors at "correct" baud | Sample rate under 4× bit rate, or rate silently lowered by channel count |
| Phantom edges / double clocks | Ground lead too long, crosstalk, slow edges near threshold; shorten ground, glitch filter only after a scope check |
| 1.8 V bus reads all low or flickers | fx2 clone threshold; use Logic Pro threshold setting or a level shifter |
| Capture stops with "can't keep up" / USB error | Too many channels at high rate; reduce channels, use a USB 3 port, close other USB load |
| I2C decode shows NAK on every address | Address format (7-bit vs 8-bit shifted) mismatch, or probing wrong side of a level shifter |
| SPI bytes shifted by one bit | Wrong CPOL/CPHA in the decoder, or CS not wired so decoder never resyncs |
| sigrok decoder not listed | Folder name, missing `__init__.py` docstring, or wrong path; run `sigrok-cli -L` and check `SIGROKDECODE_DIR` |
| HLA shows nothing | Wrong input analyzer selected, `result_types` key mismatch, or exception in decode (check the extension console) |
| Automation `start_capture` fails | Automation server off, port mismatch, or a sample rate the device does not offer |
| fx2 clone not found on Windows/WSL2 | No WinUSB driver (Zadig) or not attached to WSL with `usbipd attach` |

## High-value shortcuts

Logic 2: R starts/stops a capture (same key for both) · number keys drop timing markers ·
mouse wheel zooms, drag pans · the Analyzers panel search box filters the data table.
Full list: Logic 2 help > Keyboard Shortcuts; check it per build, bindings move between versions.

## Licensing and platforms

Logic 2 is free but licensed only for Saleae hardware; extensions and automation API are free.
FOSS alternative: sigrok/PulseView (GPL-3.0). Both run on Windows, macOS and Linux. On WSL2,
run the analyzer software on Windows (USB passthrough with `usbipd-win` works for sigrok-cli but
adds latency and drop risk at high rates); keep automation scripts on whichever side runs the
app, and reach the Saleae gRPC port from WSL via the Windows host IP if needed.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Sample rate is at least 4× the fastest bit rate (and the actual rate is recorded); threshold
matches the logic family; the decode shows no framing errors except the ones under
investigation; timing margins are measured against datasheet limits; the raw capture file and
the decoded export are saved with trigger settings; any scripted capture runs unattended and
fails loudly on a missing device or a non-supported rate.
