# ESP32 panic and reset decoder

Open when a Guru Meditation, watchdog, or reset reason needs interpreting. Always decode the
backtrace against the exact ELF (`idf.py monitor` does it live; `xtensa-esp32-elf-addr2line`
or `riscv32-esp-elf-addr2line -pfiaC -e build/app.elf ADDR...` offline).

## Panic reasons

| Message | Usual cause | First action |
|---|---|---|
| `LoadProhibited` / `StoreProhibited` (Xtensa), `Load access fault` / `Store access fault` (RISC-V) | NULL or freed pointer; `EXCVADDR` near 0 = NULL + offset | Look at `EXCVADDR` and the top frame; check the pointer's lifetime |
| `IllegalInstruction` | Corrupt function pointer, stack smash, jump into data | Enable stack canaries; check callbacks registered with stale objects |
| `InstrFetchProhibited` | Calling through a bad function pointer | Same as above |
| `Cache disabled but cached memory region accessed` | ISR or code in flash runs while flash is busy (writes, OTA) | `IRAM_ATTR` on ISR and everything it calls; `ESP_INTR_FLAG_IRAM`; data in DRAM |
| `Stack canary watchpoint triggered (task)` | Task stack overflow | Raise the task stack; check `uxTaskGetStackHighWaterMark()`; move big locals to heap |
| `Interrupt wdt timeout on CPU0/1` | ISR too long or interrupts disabled too long (spinlock held) | Shorten ISRs; defer work to a task |
| `Task watchdog got triggered` | A task never yields (busy loop, blocking driver call) on a core whose idle task is watched | Add blocking waits/`vTaskDelay`; never "fix" by disabling TWDT in products |
| `assert failed` in IDF code | API misuse (wrong state, called from ISR) | Read the assert's file/line; check API docs for context rules |
| `abort() was called` | `ESP_ERROR_CHECK` failed or heap corruption | Read the error name printed just before; enable heap poisoning (comprehensive) |
| `CORRUPT HEAP: Bad head` | Buffer overrun or double free | `CONFIG_HEAP_POISONING_COMPREHENSIVE`, heap tracing around the suspect code |

## Reset reasons (`esp_reset_reason()` and ROM boot line `rst:0x..`)

| Reason | Meaning |
|---|---|
| `ESP_RST_POWERON` | Cold power-on |
| `ESP_RST_BROWNOUT` | Supply dipped below BOD threshold: fix the power path |
| `ESP_RST_PANIC` | Software panic (see above); core dump if enabled |
| `ESP_RST_INT_WDT` / `ESP_RST_TASK_WDT` / `ESP_RST_WDT` | Watchdog resets |
| `ESP_RST_DEEPSLEEP` | Wake from deep sleep (normal) |
| `ESP_RST_SW` | `esp_restart()` (OTA, config change) |

Log the reset reason and a boot counter to NVS or telemetry on every boot: a fleet's reset-reason
histogram finds brownouts and watchdogs no bench test shows.

## Boot-loop patterns

- Endless `rst:0x10` / `flash read err`: wrong flash mode/frequency/size in `menuconfig` vs the
  module, or GPIO12 (classic) selecting 1.8 V.
- `invalid header: 0xffffffff`: nothing flashed at the expected offset, or partition table offset
  changed (`CONFIG_PARTITION_TABLE_OFFSET`) without reflashing the bootloader.
- PSRAM init failure: wrong quad/octal mode or a module without PSRAM; disable `CONFIG_SPIRAM`
  or set `CONFIG_SPIRAM_IGNORE_NOTFOUND` for mixed fleets.
- Flash encryption enabled unintentionally: the board shows encrypted garbage after plaintext
  flashing; in Release mode it cannot be recovered over UART.
