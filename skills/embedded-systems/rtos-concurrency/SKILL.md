---
name: rtos-concurrency
description: Real-time and concurrent firmware design with FreeRTOS, Zephyr, ThreadX, or similar — task decomposition, priorities and rate-monotonic scheduling, IPC choice, ISR-to-task handoff, priority inversion, deadlocks, stack sizing, and timing analysis. Use when designing RTOS task structure, choosing queues/semaphores/mutexes, debugging missed deadlines, deadlocks, starvation, or stack overflows, or writing Zephyr devicetree/Kconfig-based applications. Mots-clés FR — système temps réel, RTOS, FreeRTOS, Zephyr, tâches et priorités, ordonnancement, sémaphore, mutex, file de messages, inversion de priorité, interblocage, deadlock, débordement de pile, échéance manquée, micrologiciel
license: MIT
---

# RTOS and Real-Time Concurrency

## Design the task set

- One task per independent activity with its own timing (sensor sampling 1 kHz, comms, UI,
  logging). Don't create a task per function; each costs a stack and context switches.
- Write the timing table: task → period/trigger → deadline → WCET (measured) → priority.
- **Rate-monotonic**: shorter period → higher priority. Utilization `Σ C_i/T_i` ≤ ~69% (n large)
  guarantees schedulability for RM; above that, do response-time analysis. Keep headroom.
- Hard-real-time work belongs in an ISR or highest-priority task with bounded execution;
  everything blocking (flash, network, logging) in low-priority tasks.
- Event-driven, not polling: tasks block on queues/notifications/semaphores; avoid `vTaskDelay`
  loops polling a flag.

## IPC choice

| Need | FreeRTOS | Zephyr |
|---|---|---|
| ISR signals one task, no data | Direct-to-task notification (fastest) | `k_sem` / `k_event` |
| Pass data (copies) | Queue | `k_msgq` |
| Byte stream (UART RX) | Stream/message buffer | ring buffer + `k_sem`, `k_pipe` |
| Protect a shared resource | **Mutex** (priority inheritance) | `k_mutex` |
| Count resources/events | Counting semaphore | `k_sem` |
| Wait for several events | Event groups | `k_event`, `k_poll` |
| Deferred ISR work | Task + notification, timer daemon `xTimerPendFunctionCallFromISR` | `k_work` (workqueue) |

- **Mutex for mutual exclusion, semaphore for signaling.** A binary semaphore used as a lock has
  no priority inheritance → unbounded priority inversion.
- From ISRs only `...FromISR` APIs (FreeRTOS), passing `pxHigherPriorityTaskWoken` and calling
  `portYIELD_FROM_ISR`. Zephyr: only non-blocking calls (`K_NO_WAIT`) in ISRs.
- Never block while holding a mutex longer than necessary; never take a mutex in an ISR.

## Hazards

- **Priority inversion**: low-prio holds lock, high-prio waits, medium-prio runs. Fix: mutex
  with inheritance, shorter critical sections, or ceiling protocol.
- **Deadlock**: two locks taken in different orders. Fix: global lock ordering; take one lock at
  a time; timeouts on takes in debug builds to detect.
- **Starvation**: high-priority task never blocks. Every task must block somewhere.
- **Reentrancy**: shared libraries (newlib `malloc`, `strtok`, non-thread-safe HAL drivers)
  need locks or per-task instances (newlib reentrancy: `configUSE_NEWLIB_REENTRANT`/Zephyr
  picolibc config).
- **Stack overflow**: size from measured high-water marks + margin (≥25%); enable checking
  (`configCHECK_FOR_STACK_OVERFLOW 2`, Zephyr `CONFIG_STACK_SENTINEL`/MPU `CONFIG_HW_STACK_PROTECTION`).
  `printf` and float formatting are stack-hungry.
- **Tick wraparound**: compare times with unsigned subtraction.
- **SMP** (ESP32 dual-core FreeRTOS, RP2040/RP2350 SMP, Zephyr `CONFIG_SMP`): disabling
  interrupts or the scheduler no longer gives mutual exclusion against the other core; use
  spinlocks (`portENTER_CRITICAL(&mux)` on ESP-IDF, `k_spinlock`) or mutexes, and pin
  timing-critical tasks to a core.
- **Asserts on**: `configASSERT` and `configCHECK_FOR_STACK_OVERFLOW` in every debug build,
  Zephyr `CONFIG_ASSERT=y`; they catch wrong ISR priorities and API misuse that otherwise
  corrupt the scheduler silently.
- FPU use in multiple tasks: enable lazy stacking / per-task FPU context (Zephyr
  `CONFIG_FPU_SHARING`).

## Timing verification

Measure, don't assume: GPIO toggle at task start/end + logic analyzer, or tracing (SEGGER
SystemView, Percepio Tracealyzer, Zephyr tracing/`CONFIG_THREAD_ANALYZER`). Check worst-case
ISR latency, jitter of periodic tasks, CPU load per task, and that deadlines hold under max
load (all interrupts firing, comms at max rate).

## Zephyr specifics

- Hardware is described in **devicetree** (`.dts` + board/app overlays) and features in
  **Kconfig** (`prj.conf`). Inspect the merged result: `build/zephyr/zephyr.dts` and
  `build/zephyr/include/generated/zephyr/devicetree_generated.h` (older releases: without `zephyr/`), `build/zephyr/.config`. Don't guess
  from overlays.
- Get devices with `DEVICE_DT_GET(DT_NODELABEL(x))` / `DT_ALIAS`, check `device_is_ready()`.
- `west build -b <board> -p` (pristine when changing board/overlays), `west flash`,
  `west build -t menuconfig`, `-t rom_report`/`ram_report` for footprint.
- Product variants: overlays with `/delete-node/` and `/delete-property/` rather than copying boards.
- Read the release migration guide before bumping Zephyr (APIs such as `k_pipe` and board
  names under hardware model v2, `board/soc/variant`, changed across 3.x to 4.x); pin the
  version in `west.yml`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The timing table lists every task with measured WCET, and utilization or response-time
analysis passes with headroom; a trace under worst-case load shows all deadlines met; every
task has a measured stack high-water mark with ≥ 25% margin; every shared resource has one
named lock or owner task; stack and assert checking are on in debug builds.
