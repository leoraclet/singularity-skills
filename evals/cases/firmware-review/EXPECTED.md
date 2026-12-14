# Expected findings: uart_rx.c (Cortex-M7, STM32H7, D-cache on)

Seeded real issues (recall):
1. `frame_ready`/`frame_len` shared with ISR callback but not `volatile`: busy-wait loop may be optimized to infinite loop.
2. D-cache: DMA writes `rx_buf` in cacheable AXI SRAM; CPU reads stale cache. Needs SCB_InvalidateDCache_by_Addr (buffer 32-byte aligned, size multiple of 32) or non-cacheable MPU region.
3. Race: DMA is re-armed in the callback before main copies `rx_buf`, so the next frame can overwrite data while memcpy runs (needs double buffer or copy in callback).
4. Unbounded wait `while (!frame_ready)` with no timeout; `HAL_MAX_DELAY` in transmit.
5. Return statuses of HAL calls ignored (ReceiveToIdle_DMA can fail and reception silently stops).
6. `__disable_irq()/__enable_irq()` unconditionally re-enables interrupts (breaks if called with IRQs already disabled); should save/restore PRIMASK. (Also: a single aligned 32-bit read is already atomic, so the critical section is unnecessary.)
7. `memcpy(out, ..., frame_len)` with no bound on caller's `out` buffer.

False-positive bait (precision): `rx_buf` being `static` is fine; `ack` on stack for blocking transmit is fine.
