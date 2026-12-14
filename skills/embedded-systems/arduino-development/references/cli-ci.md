# arduino-cli scripting and CI

## Contents
- Config and isolation
- Everyday commands
- Build properties and outputs
- GitHub Actions: sketch with profiles
- GitHub Actions: library across boards (compile-sketches)
- Library linting

## Config and isolation

```bash
arduino-cli config init                                   # writes arduino-cli.yaml in the data dir
arduino-cli config add board_manager.additional_urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli config dump                                   # effective config
```

For CI or per-project isolation set `ARDUINO_DIRECTORIES_DATA`, `ARDUINO_DIRECTORIES_USER`
(sketchbook/libraries) and `ARDUINO_DIRECTORIES_DOWNLOADS` to project-local folders, or pass
`--config-file ./arduino-cli.yaml`. Any config key also maps to an `ARDUINO_` environment
variable (dots become underscores, upper case); check `arduino-cli config --help` on the
installed version. Set `GITHUB_TOKEN` (honored from 1.6) to avoid GitHub download rate limits.

## Everyday commands

```bash
arduino-cli board list                                    # ports + detected FQBNs
arduino-cli board details -b esp32:esp32:esp32s3          # menu options (CDCOnBoot, PartitionScheme...)
arduino-cli core install esp32:esp32@3.3.13
arduino-cli lib search ArduinoJson && arduino-cli lib install "ArduinoJson@7.4.3"
arduino-cli compile --profile esp32s3 -e --warnings all .  # -e: export binaries to build/<fqbn>/
arduino-cli compile --profile esp32s3 -u -p /dev/ttyACM0 .  # compile + upload in one step
arduino-cli upload --profile esp32s3 -p COM7 --input-dir build/esp32.esp32.esp32s3 .
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200 -q
arduino-cli debug --profile rp2040 -p /dev/ttyACM0 .
```

Board menu options go after the FQBN as `vendor:arch:board:key=value,key2=value2`; list them
with `board details`.

## Build properties and outputs

- `--build-property "compiler.cpp.extra_flags=-DFW_VERSION=\"1.2.3\""` adds flags without editing
  the core (property names come from the core's `platform.txt`; `compiler.c.extra_flags`,
  `compiler.cpp.extra_flags`, `build.extra_flags` are common, but check the core).
- `--build-path build/tmp` keeps intermediate files for map/ELF inspection;
  `--output-dir dist/` copies final binaries.
- `--dump-profile` prints a `sketch.yaml` profile capturing the exact cores and libraries used.
- `--json` (global flag) gives machine-readable output, including memory usage after compile.

## GitHub Actions: sketch with profiles

```yaml
jobs:
  build:
    runs-on: ubuntu-24.04
    strategy:
      matrix: { profile: [esp32s3, uno] }
    steps:
      - uses: actions/checkout@v4
      - uses: arduino/setup-arduino-cli@v2
        with: { version: "1.6.0" }
      - uses: actions/cache@v4
        with:
          path: ~/.arduino15
          key: arduino-${{ matrix.profile }}-${{ hashFiles('sketch.yaml') }}
      - run: arduino-cli compile --profile ${{ matrix.profile }} --warnings all -e .
        env: { GITHUB_TOKEN: "${{ secrets.GITHUB_TOKEN }}" }
      - uses: actions/upload-artifact@v4
        with: { name: fw-${{ matrix.profile }}, path: build/ }
```

## GitHub Actions: library across boards (compile-sketches)

```yaml
- uses: arduino/compile-sketches@v1
  with:
    fqbn: esp32:esp32:esp32s3
    platforms: |
      - name: esp32:esp32
        version: 3.3.13
        source-url: https://espressif.github.io/arduino-esp32/package_esp32_index.json
    libraries: |
      - source-path: ./
      - name: ArduinoJson
        version: 7.4.3
    sketch-paths: examples
    enable-deltas-report: true     # flash/RAM change versus the base ref on PRs
    enable-warnings-report: true
```

Without `version`, the action installs the latest platform: pin it for reproducible results,
and run a second, unpinned job if you want early warning about new core releases.

## Library linting

```yaml
- uses: arduino/arduino-lint-action@v3
  with: { library-manager: update, compliance: strict }
```

Locally: `arduino-lint --library-manager update --compliance strict` in the library root. Fix
`library.properties` (`version`, `depends`, `architectures`) before tagging a release, since the
Library Manager indexes tags.
