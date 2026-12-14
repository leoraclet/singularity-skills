# PlatformIO cookbook

## Contents
- extra_scripts: pre (version define, flags)
- extra_scripts: post (artifacts, custom targets)
- Custom board JSON
- Custom monitor filter
- Tests on an emulator
- GitHub Actions workflow
- Library repo CI with pio ci

## extra_scripts: pre (version define, flags)

```ini
[env:esp32s3]
extra_scripts = pre:scripts/version.py
```

```python
# scripts/version.py
Import("env")
import subprocess

try:
    rev = subprocess.check_output(["git", "describe", "--always", "--dirty"], text=True).strip()
except Exception:
    rev = "unknown"   # building from a tarball without git
env.Append(CPPDEFINES=[("FW_VERSION", env.StringifyMacro(rev))])
```

`pre:` scripts run before the platform's build script, so flags and defines added there reach
every compile. Changing a define rebuilds everything that sees it; keep it in one `.c` file via
`env.Append` on a specific source environment if full rebuilds hurt.

## extra_scripts: post (artifacts, custom targets)

```python
# scripts/post.py   (extra_scripts = post:scripts/post.py)
Import("env")
import shutil, os

def copy_bin(source, target, env):
    out = os.path.join(env.subst("$PROJECT_DIR"), "dist")
    os.makedirs(out, exist_ok=True)
    shutil.copy(str(target[0]), os.path.join(out, env.subst("${PIOENV}.bin")))

env.AddPostAction("$BUILD_DIR/${PROGNAME}.bin", copy_bin)

env.AddCustomTarget(
    name="flash_all",
    dependencies="$BUILD_DIR/${PROGNAME}.elf",
    actions=["STM32_Programmer_CLI -c port=SWD mode=UR -w $SOURCE -v -rst"],
    title="Flash via CubeProgrammer",
)
```

Run custom targets with `pio run -e <env> -t flash_all`; they show in the VS Code task list.
Inside actions, `$SOURCE`, `$BUILD_DIR`, `$PROGNAME`, `$PIOENV` are SCons/PlatformIO variables.
Use `Import("env", "projenv")` in a post script when you need the project-sources environment.

## Custom board JSON

Copy the closest board from the platform's `boards/` folder into the project `boards/` and edit:

```json
{
  "build": { "mcu": "stm32g431cbu6", "f_cpu": "170000000L", "cpu": "cortex-m4",
             "product_line": "STM32G431xx" },
  "debug": { "openocd_target": "stm32g4x", "svd_path": "STM32G431.svd", "jlink_device": "STM32G431CB" },
  "frameworks": ["stm32cube", "arduino"],
  "name": "My G431 board",
  "upload": { "maximum_ram_size": 32768, "maximum_size": 131072,
              "protocol": "stlink", "protocols": ["stlink", "jlink", "cmsis-dap"] },
  "url": "https://example.com", "vendor": "Me"
}
```

Then `board = <filename-without-.json>`. Arduino on a custom board also needs a variant
(`board_build.variant`, `board_build.variants_dir`). Keys differ per platform: always start from
an existing board of the same platform.

## Custom monitor filter

```python
# monitor/filter_tag.py   (monitor_filters = tag)
from platformio.public import DeviceMonitorFilterBase

class Tag(DeviceMonitorFilterBase):
    NAME = "tag"
    def rx(self, text):
        return text.replace("ERR", "\x1b[31mERR\x1b[0m")
    def tx(self, text):
        return text
```

## Tests on an emulator

```ini
[env:qemu_m3]
platform = ststm32
board = ...                       ; a board QEMU models
test_testing_command =
    qemu-system-arm -machine <machine> -nographic -semihosting
    -kernel ${platformio.build_dir}/${this.__env__}/firmware.elf
```

The runner reads Unity output from the command's stdout. Renode and simavr work the same way;
PlatformIO's docs have worked examples per simulator.

## GitHub Actions workflow

```yaml
jobs:
  build:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v4
      - uses: actions/cache@v4
        with:
          path: ~/.platformio
          key: pio-${{ hashFiles('platformio.ini') }}
      - uses: actions/setup-python@v5
        with: { python-version: '3.12' }
      - run: pip install platformio==6.2.0
      - run: pio run                         # all default_envs
      - run: pio test -e native
      - run: pio check -e esp32s3 --fail-on-defect=high --skip-packages
    env:
      PLATFORMIO_DISABLE_UPGRADE_CHECK: "1"
```

Matrix over envs with `pio run -e ${{ matrix.env }}` when builds are slow.

## Library repo CI with pio ci

```bash
pio ci --lib="." --board=uno --board=esp32dev --board=nucleo_f401re examples/Basic
pio ci --lib="." --project-conf=ci/platformio.ini examples/Advanced   # pinned platforms
```

`pio ci` makes a throwaway project per run, so pin platforms in the `--project-conf` file or
`--project-option="platform=espressif32 @ 8.0.0"`.
