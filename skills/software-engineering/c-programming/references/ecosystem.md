# C ecosystem: libraries and frameworks by domain

Prefer what the repo already uses and the OS packages (`pkg-config`) for system libraries;
vcpkg/Conan for cross-platform builds. Many C++ libraries have no C API; C-usable picks only below.
For C++-only options in the same domains see `cpp-engineering` (its ecosystem.md).

## Contents
- [Foundations](#foundations)
- [GUI desktop](#gui-desktop)
- [Graphics/rendering & games](#graphicsrendering--games)
- [Audio/media](#audiomedia)
- [Simulation & scientific computing](#simulation--scientific-computing)
- [Data & AI/ML](#data--aiml)
- [Networking & communication](#networking--communication)
- [Cybersecurity & cryptography](#cybersecurity--cryptography)
- [Databases](#databases)
- [Concurrency/async](#concurrencyasync)
- [Testing](#testing)
- [Embedded/systems](#embeddedsystems)
- [Interop/FFI](#interopffi)
- [Poor fits](#poor-fits)

## Foundations
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Containers, strings, utilities | [GLib](https://docs.gtk.org/glib/) | [stb](https://github.com/nothings/stb) single-file libs (`stb_ds.h`), klib, sds | LGPL-2.1 / public domain-MIT |
| Logging | syslog / journald (`sd_journal_print`) on Linux | zlog, a small in-house logger | Keep libraries silent; return errors |
| CLI parsing | `getopt_long` (POSIX/glibc) | argtable3 | Built in on POSIX |
| JSON | [cJSON](https://github.com/DaveGamble/cJSON) | [yyjson](https://github.com/ibireme/yyjson) (fast), jansson | MIT; yyjson for throughput |
| Config | [inih](https://github.com/benhoyt/inih) (INI), [tomlc99](https://github.com/cktan/tomlc99) | libyaml | BSD-3 / MIT |
| Compression | [zlib-ng](https://github.com/zlib-ng/zlib-ng) / [zstd](https://github.com/facebook/zstd) | lz4, xz | zlib / BSD-3 |

## GUI desktop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Native app (Linux first, cross-platform) | [GTK 4](https://www.gtk.org/) | [IUP](https://www.tecgraf.puc-rio.br/iup/) | LGPL-2.1 |
| Immediate-mode tools UI | [Dear ImGui](https://github.com/ocornut/imgui) via [cimgui](https://github.com/cimgui/cimgui) | [Nuklear](https://github.com/Immediate-Mode-UI/Nuklear) | MIT |
| Qt, wxWidgets, Slint | C++ only; see `cpp-engineering` | | Write the core in C, UI in C++ if needed |

## Graphics/rendering & games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Window, input, audio, GPU API | [SDL3](https://github.com/libsdl-org/SDL) | [GLFW](https://github.com/glfw/glfw), [sokol](https://github.com/floooh/sokol) (header-only) | zlib |
| GPU APIs | [Vulkan](https://www.vulkan.org/) (C API, [VMA](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator) has a C interface) | OpenGL via [glad](https://github.com/Dav1dde/glad), bgfx C99 API | Apache-2.0 / MIT |
| Games and teaching | [raylib](https://github.com/raysan5/raylib) | | zlib; pure C, many language bindings |
| Engines | Godot GDExtension has a C interface (`gdextension_interface.h`); Unreal is C++ only | | |
| Image load/write | [stb_image](https://github.com/nothings/stb) | libpng, libjpeg-turbo, libwebp | Public domain/MIT; fuzz untrusted images |

## Audio/media
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Playback/capture | [miniaudio](https://github.com/mackron/miniaudio) | PortAudio, OpenAL Soft, SDL3 audio | Public domain / MIT-0 |
| Codecs, demux, transcoding | [FFmpeg](https://ffmpeg.org/) libavcodec/libavformat | GStreamer | LGPL-2.1 (GPL with some options) |
| Low-latency pro audio (Linux) | PipeWire / JACK | | MIT / LGPL |

## Simulation & scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| BLAS/LAPACK | [OpenBLAS](https://github.com/OpenMathLib/OpenBLAS) (CBLAS, LAPACKE) | Intel oneMKL (free, proprietary), BLIS, Apple Accelerate | BSD-3 |
| Special functions, RNG, ODE, FFT-lite | [GSL](https://www.gnu.org/software/gsl/) | | GPL-3.0: viral for shipped binaries |
| FFT | [FFTW](https://www.fftw.org/) | pocketfft, KissFFT | GPL-2.0 or commercial (paid); KissFFT BSD |
| PDE solvers, MPI | [PETSc](https://petsc.org/) | SUNDIALS (ODE/DAE, BSD-3), hypre | BSD-2; C API |
| Parallelism | OpenMP, MPI (Open MPI / MPICH) | CUDA C, OpenCL | Eigen, deal.II, OpenFOAM are C++: `cpp-engineering` |
| HDF5/NetCDF data | [HDF5](https://github.com/HDFGroup/hdf5) | NetCDF-C | BSD-3 style |

## Data & AI/ML
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Model inference | [ONNX Runtime](https://onnxruntime.ai/) C API | TensorRT (C++ API, NVIDIA proprietary free), TensorFlow Lite C API | MIT |
| Local LLMs | [llama.cpp](https://github.com/ggml-org/llama.cpp) (`llama.h` is a C API) / ggml | | MIT |
| Computer vision | OpenCV dropped its C API; wrap the C++ API or use C++ | | |
| Training, dataframes | Use Python; see `ml-engineering` | | |

## Networking & communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Event loop, async I/O | [libuv](https://github.com/libuv/libuv) | libevent, io_uring via [liburing](https://github.com/axboe/liburing) (Linux) | MIT |
| HTTP client | [libcurl](https://github.com/curl/curl) | | curl licence (MIT-like); the default everywhere |
| HTTP server | [libmicrohttpd](https://www.gnu.org/software/libmicrohttpd/) | [Mongoose](https://github.com/cesanta/mongoose) (GPL or paid), h2o, CivetWeb | LGPL-2.1 |
| Messaging | [NNG](https://github.com/nanomsg/nng) | [ZeroMQ](https://github.com/zeromq/libzmq) (C API) | MIT / MPL-2.0 |
| MQTT | [Eclipse Paho MQTT C](https://github.com/eclipse-paho/paho.mqtt.c) | libmosquitto | EPL-2.0 / EDL-1.0 |
| gRPC / protobuf | [protobuf-c](https://github.com/protobuf-c/protobuf-c) (messages); gRPC core C API is internal, use C++ | [nanopb](https://github.com/nanopb/nanopb) (embedded) | BSD-2 / zlib |
| Other serialization | CBOR ([TinyCBOR](https://github.com/intel/tinycbor)), MessagePack (msgpack-c) | | MIT / BSL-1.0 |

## Cybersecurity & cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| High-level, misuse-resistant crypto | [libsodium](https://github.com/jedisct1/libsodium) | Monocypher (small) | ISC |
| TLS, X.509 | [OpenSSL 3.x](https://github.com/openssl/openssl) | BoringSSL (no API stability), LibreSSL, wolfSSL (GPL or paid) | Apache-2.0; pin an LTS branch |
| Small footprint TLS | [Mbed TLS](https://github.com/Mbed-TLS/mbedtls) | wolfSSL, BearSSL | Apache-2.0 / GPL-2.0 |
| Review | see `crypto-review`, `secure-code-review` | | Never write your own primitives |

## Databases
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Embedded SQL | [SQLite](https://sqlite.org/) | DuckDB C API (analytics) | Public domain; always prepared statements |
| PostgreSQL | libpq | | PostgreSQL licence; libpqxx is the C++ wrapper |
| Key-value | [LMDB](https://github.com/LMDB/lmdb) | RocksDB C API, hiredis (Redis client) | OpenLDAP licence |

## Concurrency/async
pthreads + `stdatomic.h`; OpenMP for data parallelism; libuv or io_uring for async I/O.
Lock-free structures: [liburcu](https://liburcu.org/) (userspace RCU, LGPL-2.1), Concurrency Kit.

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Unit tests | [Unity](https://github.com/ThrowTheSwitch/Unity) | [cmocka](https://cmocka.org/), [Criterion](https://github.com/Snaipe/Criterion), greatest, µnit | MIT; Unity + CMock for embedded |
| Mocks | cmocka / CMock | linker `--wrap` | MIT |
| Fuzzing | libFuzzer / AFL++ | | See `fuzzing` |

## Embedded/systems
Microcontroller firmware, MISRA C, ISRs and HALs: `embedded-c-firmware`; RTOS (FreeRTOS,
Zephyr): `rtos-concurrency`; Linux kernel modules, device drivers and Yocto/Buildroot:
`embedded-linux`. Linux kernel code follows its own style and `checkpatch.pl`, not these defaults.

## Interop/FFI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Python | [cffi](https://cffi.readthedocs.io/) | ctypes (stdlib), CPython C API, Cython | MIT |
| Rust | `bindgen` (C to Rust), `cbindgen` (Rust to C) | | BSD-3 / MPL-2.0 |
| Many languages | SWIG | | GPL tool, output unrestricted |

## Poor fits
Web frontends and CRUD backends (use TypeScript, Go, Python, Java/C#), rich desktop UIs
(C++ with Qt, or a higher-level language), and data science (Python).
