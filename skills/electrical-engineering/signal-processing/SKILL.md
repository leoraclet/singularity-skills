---
name: signal-processing
description: Practical digital signal processing — sampling and aliasing, FFT/spectral analysis, FIR/IIR filter design and implementation, windowing, resampling, and real-time/fixed-point DSP on MCUs and FPGAs. Use when designing or implementing a digital filter, analyzing a spectrum, processing sensor/audio/RF samples, choosing sample rates, or debugging DSP code (NumPy/SciPy, CMSIS-DSP, MATLAB). Also for FFT amplitude scaling and window correction factors (Hann, Hamming). Mots-clés FR — traitement du signal, filtrage numérique, filtre FIR, filtre IIR, transformée de Fourier rapide (FFT), échantillonnage, repliement de spectre, fenêtrage, analyse spectrale, virgule fixe, rééchantillonnage, DSP, traitement audio, amplitude, fenêtre de Hann, facteur de correction, normalisation
license: MIT
---

# Signal Processing

## Sampling

- Nyquist: content above fs/2 **aliases** irreversibly. Anti-alias in analog before the ADC;
  choose fs so the filter can attenuate enough at fs − f_max (oversampling relaxes the filter).
- Quantization SNR of an ideal N-bit ADC: `6.02·N + 1.76 dB` (full-scale sine). Real ENOB
  from SINAD: `(SINAD − 1.76)/6.02`. Oversampling by 4× gains ~1 bit if noise is white.
- Jitter limits SNR at high input frequency: `SNR = −20·log10(2π·f_in·t_jitter)`.

## Spectral analysis (FFT)

- Resolution `Δf = fs/N`; the record length sets it, not zero-padding (which only
  interpolates).
- **Window** non-periodic records: Hann (general), Blackman-Harris (high dynamic range),
  flat-top (amplitude accuracy), rectangular only for coherent sampling/transients.
  Correct amplitude for the window's coherent gain; noise for its ENBW.

  | Window | Coherent gain | ENBW (bins) | Highest sidelobe |
  |---|---|---|---|
  | Rectangular | 1.00 | 1.00 | −13 dB |
  | Hann | 0.50 | 1.50 | −31 dB |
  | Blackman-Harris (4-term) | 0.36 | 2.00 | −92 dB |
  | Flat-top (HFT95) | 0.21 | 3.81 | −95 dB |

- **Coherent sampling** for ADC/linearity tests: choose `f_in = (M/N)·fs` with M an integer
  coprime to N (odd/prime) so every record holds whole cycles; then rectangular window gives
  no leakage and exact SINAD/THD.
- FFT noise floor sits `10·log10(N/2)` dB below the per-signal SNR (processing gain): don't
  read the bin floor as the converter's noise.
- Scale correctly: one-sided amplitude = `2·|X[k]|/N` (times window correction); power
  spectral density with `scipy.signal.welch` (averaging reduces variance). Use
  `scaling='density'` (V²/Hz) for noise and `scaling='spectrum'` (V²) to read tone power;
  quote noise in V/√Hz and state the window, segment length, and overlap (50% for Hann).
- Remove DC/mean before FFT if it masks low-frequency content.

## Filter design

| Need | Use |
|---|---|
| Linear phase (waveform shape matters), always stable | FIR (`firwin`, `remez`); cost ~ taps ∝ fs/transition width |
| Sharp response, low compute, phase OK | IIR (Butterworth flat, Chebyshev sharper with ripple, elliptic sharpest) |
| Zero-phase offline | `filtfilt` (doubles order, non-causal) |
| Simple smoothing on MCU | Moving average (CIC), single-pole IIR `y += α(x − y)` |
| Decimation by large factors | CIC + compensating FIR, or multistage polyphase |

- Implement IIR as **second-order sections** (`output='sos'`, `sosfilt`); high-order direct form
  is numerically unstable, especially in float32/fixed-point.
- Specify by passband edge, stopband edge, ripple, attenuation; verify with `freqz` (plot
  magnitude in dB and group delay) and with a test signal.
- Bilinear transform warps frequency; prewarp critical frequencies (SciPy does for
  `butter(..., fs=fs)`).
- Initialize filter state (`sosfilt_zi`) to avoid startup transients.

## Resampling

Integer ratios: polyphase (`resample_poly`), which filters for you. `scipy.signal.resample` is
FFT-based (assumes periodic signal). Never decimate by dropping samples without filtering first.

## Real-time and fixed-point

- Block processing with double buffering (ping-pong DMA); process budget < block period with margin.
- CMSIS-DSP (`arm_biquad_cascade_df1_q31`, `arm_fir_q15`, `arm_rfft_fast_f32`) on Cortex-M;
  use the FPU (`f32`) where available. It's often simpler than fixed point.
- Fixed point: Q formats, guard bits in accumulators (log2(taps)), rounding and saturation
  (see `numerical-computing`). Biquads in fixed point: DF1 with a wide accumulator is
  usually more robust than DF2T at low frequencies. Watch coefficient quantization moving
  poles near the unit circle.
- FPGA: pipelined MACs, symmetric FIR folding, CIC for decimation; bit growth per stage.

## Verification

Compare the implementation against a float64 reference (`scipy`) on the same input: impulse,
step, sine sweep, noise. Report max error and SNR of the implementation. Check behavior at DC,
fs/2, and overflow-level inputs.

For image pipelines (calibration, features, detection), see `computer-vision`.
For sensor front-ends, ADC choice, and anti-aliasing at the acquisition stage, see `sensors-instrumentation`.
For applying DSP to live radio IQ data (GNU Radio, demodulators, decoders), see `software-defined-radio`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The sample rate and anti-alias filter attenuate out-of-band content below the noise floor at
fs − f_max; the filter's measured response (`freqz` plus a test signal) meets the passband,
stopband, and group-delay spec; the target implementation matches the float64 reference
within a stated error/SNR, with no overflow at full-scale input; and the real-time budget
holds with margin at the worst-case block.
