# Writing a sigrok protocol decoder

Read when writing, porting or debugging a libsigrokdecode (PulseView/sigrok-cli) decoder.

## Layout and discovery

```
mydecoders/
  pulsewidth/
    __init__.py     # module docstring (shown as the decoder's long help) + `from .pd import Decoder`
    pd.py
```

- Point libsigrokdecode at it: `SIGROKDECODE_DIR=/path/mydecoders sigrok-cli -L`, or install in
  the user dir (`~/.local/share/libsigrokdecode/decoders` on Linux,
  `%ProgramData%\libsigrokdecode\decoders` on Windows). Confirm with `sigrok-cli -L`.
- The folder name, `id`, and the name used with `-P` should match. A missing docstring in
  `__init__.py` or a Python error makes the decoder silently absent; run sigrok-cli with `-l 5`
  (debug log) to see the import error.

## Minimal raw-sample decoder (API version 3)

```python
import sigrokdecode as srd

class Decoder(srd.Decoder):
    api_version = 3
    id = 'pulsewidth'
    name = 'PulseWidth'
    longname = 'High pulse width'
    desc = 'Annotates the width of every high pulse.'
    license = 'gplv2+'
    inputs = ['logic']
    outputs = []
    tags = ['Util']
    channels = ({'id': 'sig', 'name': 'SIG', 'desc': 'Signal'},)
    options = ({'id': 'min_us', 'desc': 'Flag pulses shorter than (us)', 'default': 1.0},)
    annotations = (('width', 'Width'), ('short', 'Too short'))
    annotation_rows = (('widths', 'Widths', (0, 1)),)

    def __init__(self):
        self.reset()

    def reset(self):
        self.samplerate = None

    def metadata(self, key, value):
        if key == srd.SRD_CONF_SAMPLERATE:
            self.samplerate = value

    def start(self):
        self.out_ann = self.register(srd.OUTPUT_ANN)

    def decode(self):
        if not self.samplerate:
            raise srd.SamplerateError('Cannot decode without samplerate.')
        while True:
            self.wait({0: 'r'})
            ss = self.samplenum
            self.wait({0: 'f'})
            es = self.samplenum
            us = (es - ss) * 1e6 / self.samplerate
            cls = 1 if us < self.options['min_us'] else 0
            self.put(ss, es, self.out_ann, [cls, ['%.3f us' % us, '%.1f' % us]])
```

## Rules that matter

- `wait()` conditions per channel index: `'l'`, `'h'`, `'r'`, `'f'`, `'e'` (any edge), `'n'`
  (stable, no edge); `{'skip': n}` waits n samples. A **list** of dicts is OR; keys inside one
  dict are AND. After it returns, `self.matched` says which condition fired and `self.samplenum`
  is the current sample (read-only). Return value is the tuple of pin states.
- Let `wait()` do the scanning; looping sample by sample in Python is orders of magnitude slower.
- Sample a bit in its middle: wait for the start edge, then `{'skip': int(1.5 * spb)}` for the
  first bit and `{'skip': spb}` after, recomputing from the start edge to avoid drift.
- Optional channels go in `optional_channels`; test `self.has_channel(i)` before waiting on them.
- `put(ss, es, out_id, data)`: annotation data is `[class_index, [long, medium, short]]`,
  longest first so PulseView can abbreviate when zoomed out.
- Outputs: `OUTPUT_ANN` (display), `OUTPUT_PYTHON` (objects for stacked decoders; document the
  format in the docstring), `OUTPUT_BINARY` (`[binary_class_index, bytes]`, needs a `binary`
  tuple; used by `-B`), `OUTPUT_META` (e.g. measured bitrate).

## Stacked decoders

- Set `inputs = ['i2c']` (the lower decoder's `outputs` id) and implement
  `decode(self, ss, es, data)`; `data` is whatever the lower decoder put on `OUTPUT_PYTHON`
  (for I2C: `[cmd, databyte]` with commands such as `START`, `ADDRESS WRITE`, `DATA WRITE`,
  `STOP`; read the lower `pd.py` for the exact format).
- Keep a small state machine keyed on START/STOP; reset it on every START so a lost byte cannot
  desynchronise the rest of the capture.

## Testing

- Keep a few `.sr` captures (good and malformed) beside the decoder and run
  `sigrok-cli -i case.sr -P mydec -A mydec` in CI, diffing stdout against a golden file.
- Upstream decoders have regression tests in the sigrok-test and sigrok-dumps repositories;
  copy their style if you plan to contribute. Upstream contributions must be GPL-2.0-or-later
  compatible.
