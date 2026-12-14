# Signal Processing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [SciPy signal reference](https://docs.scipy.org/doc/scipy/reference/signal.html) — `firwin`, `remez`, `butter(..., output='sos')`, `sosfilt`, `welch`, `resample_poly`.
- [NumPy FFT](https://numpy.org/doc/stable/reference/routines.fft.html) — FFT conventions and normalization.
- [CMSIS-DSP](https://github.com/ARM-software/CMSIS-DSP) — Cortex-M filter/FFT functions, Q formats, and examples.
- [scipy.signal.welch reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.welch.html) — window, overlap, detrend, and density vs spectrum scaling.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Reference design and analysis | [SciPy](https://scipy.org/) | BSD-3; float64 reference implementation |
| Interactive filter design | [pyFDA](https://github.com/chipmuenk/pyfda) | MIT; FIR/IIR design, fixed-point simulation, HDL export |
| MCU DSP | [CMSIS-DSP](https://github.com/ARM-software/CMSIS-DSP) | Apache-2.0; optimized Cortex-M kernels |
| SDR / streaming DSP | [GNU Radio](https://www.gnuradio.org/) | GPL-3; block-based real-time DSP |
| MATLAB-compatible | [GNU Octave signal package](https://gnu-octave.github.io/packages/signal/) | GPL; free MATLAB alternative |
| Industry standard | [MATLAB Signal Processing Toolbox](https://www.mathworks.com/products/signal.html) | Paid; plus Fixed-Point Designer and HDL Coder |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Run MATLAB/Simulink code, check code | [MATLAB MCP Server](https://github.com/matlab/matlab-mcp-server) | Official (MathWorks), MathWorks license; needs a licensed local MATLAB R2021a+; single user only; stdio |
| Current SciPy/NumPy/CMSIS-DSP API docs | [Context7](https://github.com/upstash/context7) | Upstash, MIT; check the returned version matches yours |

No mature MCP server for GNU Octave or GNU Radio; run `octave --eval` or Python scripts via shell.

## Learning (books, courses, guides)
- [Steven W. Smith, The Scientist and Engineer's Guide to DSP](https://www.dspguide.com/) — free; intuitive coverage of FFT, filters, sampling.
- Richard Lyons, Understanding Digital Signal Processing (Pearson) — practical text with implementation tricks.
- [Julius O. Smith III, online books (CCRMA)](https://ccrma.stanford.edu/~jos/) — free; filters, spectral analysis, windows.
- [PySDR](https://pysdr.org/) — free; DSP and SDR in Python with runnable examples.
- [ADI Mixed-Signal and DSP Design Techniques](https://www.analog.com/en/resources/technical-books/mixed-signal-dsp-design-techniques.html) — free; sampling, ADCs, and DSP hardware.
- [Heinzel, Rüdiger, Schilling: Spectrum and spectral density estimation by the DFT](https://pure.mpg.de/rest/items/item_152164_1/component/file_152163/content) — Max Planck report; correct scaling, ENBW, and a catalog of windows incl. flat-tops.
- [TI SBAA230: Digital Filter Types in Delta-Sigma ADCs](https://www.ti.com/lit/pdf/sbaa230) — sinc vs wideband decimation filters, latency, and their aliasing implications.

## Communities / where experts answer
- [Signal Processing Stack Exchange](https://dsp.stackexchange.com/) — filter design and spectral-analysis questions.
- [DSPRelated](https://www.dsprelated.com/) — articles and forum by practising DSP engineers.
