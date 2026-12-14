# C++ ecosystem: libraries and frameworks by domain

Prefer what the repo already uses. Add deps through vcpkg or Conan (check the port exists),
not vendored copies. Licenses matter for shipped binaries: GPL/LGPL terms are noted.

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
| General utilities | Standard library (C++20/23) | [Abseil](https://github.com/abseil/abseil-cpp), [Boost](https://www.boost.org/), [Folly](https://github.com/facebook/folly) | Apache-2.0 / BSL-1.0 / Apache-2.0; take Boost libs piecemeal |
| Formatting | `std::format` / `std::print` | [{fmt}](https://github.com/fmtlib/fmt) | MIT; {fmt} for pre-C++20 toolchains or extra features |
| Logging | [spdlog](https://github.com/gabime/spdlog) | [Quill](https://github.com/odygrd/quill) (low latency), glog | MIT; spdlog is the common default |
| CLI parsing | [CLI11](https://github.com/CLIUtils/CLI11) | cxxopts, argparse | BSD-3 |
| JSON | [nlohmann/json](https://github.com/nlohmann/json) | [simdjson](https://github.com/simdjson/simdjson) (parse speed), [Glaze](https://github.com/stephenberry/glaze), RapidJSON | MIT; nlohmann for ergonomics, simdjson/Glaze for throughput |
| Other formats | [toml++](https://github.com/marzer/tomlplusplus), [yaml-cpp](https://github.com/jbeder/yaml-cpp) | | MIT |
| Error results pre-C++23 | [tl::expected](https://github.com/TartanLlama/expected) | Boost.Outcome | CC0; drop-in for `std::expected` |

## GUI desktop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Full cross-platform app | [Qt 6](https://www.qt.io/) (Widgets or QML) | [wxWidgets](https://github.com/wxWidgets/wxWidgets) (native widgets) | Qt LGPL-3.0/GPL or commercial (paid); wxWidgets wxWindows licence (LGPL + linking exception) |
| Tools, debug UIs, editors in a render loop | [Dear ImGui](https://github.com/ocornut/imgui) | [ImPlot](https://github.com/epezent/implot) for charts | MIT; immediate mode, not for end-user accessible apps |
| Linux/GNOME native | [GTK 4](https://www.gtk.org/) via gtkmm | | LGPL-2.1 |
| Declarative, also embedded | [Slint](https://github.com/slint-ui/slint) | | GPL-3.0, royalty-free or paid licences; C++ and Rust APIs |
| Lightweight | [FLTK](https://github.com/fltk/fltk) | | LGPL with static-link exception |

## Graphics/rendering & games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Window, input, audio, platform | [SDL3](https://github.com/libsdl-org/SDL) | [GLFW](https://github.com/glfw/glfw) (window + GL/Vulkan context only) | zlib; SDL3 adds a GPU API |
| Modern explicit GPU API | [Vulkan](https://www.vulkan.org/) + [Vulkan-Hpp](https://github.com/KhronosGroup/Vulkan-Hpp), [VMA](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator) | Direct3D 12 (Windows), Metal (Apple) | Apache-2.0 / MIT |
| Simpler/legacy GPU | OpenGL 4.x via [glad](https://github.com/Dav1dde/glad) | WebGPU via Dawn or wgpu-native | OpenGL is frozen; fine for tools and teaching |
| Cross-API renderer | [bgfx](https://github.com/bkaradzic/bgfx) | Diligent Engine, The Forge | BSD-2 |
| Math | [GLM](https://github.com/g-truc/glm) | Eigen | MIT (Happy Bunny) |
| Simple 2D/3D games, teaching | [raylib](https://github.com/raysan5/raylib) | SFML | zlib |
| Full engine | [Unreal Engine](https://www.unrealengine.com/) (paid royalty above threshold) | [Godot](https://github.com/godotengine/godot) + [godot-cpp](https://github.com/godotengine/godot-cpp) (GDExtension), O3DE | Godot MIT |
| Physics | [Jolt Physics](https://github.com/jrouwe/JoltPhysics) | Bullet, PhysX (BSD-3) | MIT |
| ECS | [EnTT](https://github.com/skypjack/entt) | flecs | MIT |
| Asset import | [Assimp](https://github.com/assimp/assimp) | cgltf, tinygltf (glTF only) | BSD-3 |
| Profiling | [Tracy](https://github.com/wolfpld/tracy) | Optick, RenderDoc (GPU capture) | BSD-3 |

## Audio/media
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Playback/capture, mixing | [miniaudio](https://github.com/mackron/miniaudio) | SDL3 audio, OpenAL Soft, PortAudio | Public domain / MIT-0 |
| Plugins (VST3/AU/AAX) and audio apps | [JUCE](https://github.com/juce-framework/JUCE) | iPlug2 | AGPL-3.0 or commercial (paid) |
| Codecs, demux, transcoding | [FFmpeg](https://ffmpeg.org/) libav* | GStreamer | LGPL-2.1 (GPL with some options); C API |

## Simulation & scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Dense/sparse linear algebra | [Eigen](https://gitlab.com/libeigen/eigen) | [Armadillo](https://arma.sourceforge.net/), Blaze | MPL-2.0; header-only, expression templates |
| BLAS/LAPACK backend | [OpenBLAS](https://github.com/OpenMathLib/OpenBLAS) | Intel oneMKL (free, proprietary), BLIS, Apple Accelerate | BSD-3; link via CMake `find_package(BLAS/LAPACK)` |
| Large-scale PDE solvers, MPI | [PETSc](https://petsc.org/) | Trilinos, hypre | BSD-2 |
| Finite elements | [deal.II](https://github.com/dealii/dealii) | MFEM, FEniCSx (DOLFINx), MOOSE | LGPL-2.1 / Apache-2.0 |
| CFD | [OpenFOAM](https://www.openfoam.com/) | SU2 | GPL-3.0; two distributions (openfoam.com, openfoam.org) |
| Special functions, RNG, ODE (C API) | [GSL](https://www.gnu.org/software/gsl/) | Boost.Math, Boost.Odeint | GPL-3.0 (viral for shipped binaries); Boost BSL-1.0 is permissive |
| Parallelism | OpenMP, MPI, [oneTBB](https://github.com/uxlfoundation/oneTBB) | [Kokkos](https://github.com/kokkos/kokkos), SYCL, CUDA/HIP | Apache-2.0; Kokkos for portable GPU code |
| Units | [mp-units](https://github.com/mpusz/mp-units) | Au | MIT |
| Numerics method guidance | see `numerical-computing` | | |

## Data & AI/ML
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Model inference (portable) | [ONNX Runtime](https://onnxruntime.ai/) | OpenVINO (Intel), [TensorRT](https://developer.nvidia.com/tensorrt) (NVIDIA, proprietary free) | MIT; export from PyTorch to ONNX |
| PyTorch models in C++ | [LibTorch](https://pytorch.org/cppdocs/) | TorchScript is in maintenance; prefer ONNX or ExecuTorch | BSD-3 |
| Local LLM inference | [llama.cpp](https://github.com/ggml-org/llama.cpp) (GGUF) | whisper.cpp (speech) | MIT |
| Computer vision | [OpenCV](https://github.com/opencv/opencv) | | Apache-2.0 (4.5+) |
| Columnar data, Parquet | [Apache Arrow C++](https://github.com/apache/arrow) | DuckDB C++ API | Apache-2.0 |
| Training | Use Python (PyTorch/JAX), not C++; see `ml-engineering` | | |

## Networking & communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Async sockets, timers, coroutines | [Asio](https://github.com/chriskohlhoff/asio) (standalone or Boost.Asio) | [libuv](https://github.com/libuv/libuv) (C) | BSL-1.0 |
| HTTP client | [libcurl](https://github.com/curl/curl) (via [cpr](https://github.com/libcpr/cpr)) | Boost.Beast | curl licence (MIT-like) |
| HTTP/WebSocket server | [Drogon](https://github.com/drogonframework/drogon) | Boost.Beast, Crow, uWebSockets | MIT |
| RPC | [gRPC](https://github.com/grpc/grpc) + [Protocol Buffers](https://github.com/protocolbuffers/protobuf) | Cap'n Proto, Thrift | Apache-2.0 / BSD-3 |
| Messaging | [ZeroMQ](https://github.com/zeromq/libzmq) + cppzmq | [NNG](https://github.com/nanomsg/nng) | MPL-2.0 / MIT |
| MQTT | [Eclipse Paho MQTT C++](https://github.com/eclipse-paho/paho.mqtt.cpp) | mosquitto client lib | EPL-2.0 / EDL-1.0 |
| Binary serialization | Protobuf | FlatBuffers (zero-copy), [Cereal](https://github.com/USCiLab/cereal), MessagePack | Apache-2.0 / BSD-3 |

## Cybersecurity & cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| TLS, X.509, general crypto | [OpenSSL 3.x](https://github.com/openssl/openssl) | BoringSSL (Google-internal API stability only), wolfSSL (GPL or paid) | Apache-2.0; use an LTS branch |
| High-level, misuse-resistant crypto | [libsodium](https://github.com/jedisct1/libsodium) | Botan (C++ native) | ISC |
| Small footprint TLS | [Mbed TLS](https://github.com/Mbed-TLS/mbedtls) | wolfSSL | Apache-2.0 / GPL-2.0 |
| Review crypto use | see `crypto-review` | | Never write your own primitives |

## Databases
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Embedded SQL | [SQLite](https://sqlite.org/) (C API) + [SQLiteCpp](https://github.com/SRombauts/SQLiteCpp) | DuckDB (analytics) | Public domain / MIT |
| PostgreSQL | [libpqxx](https://github.com/jtv/libpqxx) | libpq (C) | BSD-3 |
| Key-value store | [RocksDB](https://github.com/facebook/rocksdb) | LMDB | Apache-2.0 / GPL-2.0 dual |
| SQL design | see `databases-sql` | | |

## Concurrency/async
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Task parallelism | [oneTBB](https://github.com/uxlfoundation/oneTBB) | `std::execution` parallel algorithms, Taskflow | Apache-2.0 |
| Senders/receivers today | [stdexec](https://github.com/NVIDIA/stdexec) | | Apache-2.0; reference impl of `std::execution` |
| Lock-free queues | [moodycamel::ConcurrentQueue](https://github.com/cameron314/concurrentqueue) | Boost.Lockfree | BSD / BSL-1.0 |

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Unit tests + mocks | GoogleTest + GoogleMock | Catch2 v3, doctest, Boost.Test | See resources.md |
| Property-based | [RapidCheck](https://github.com/emil-e/rapidcheck) | fuzztest (Google) | BSD-2 |
| Snapshot/approval | ApprovalTests.cpp | | Apache-2.0 |

## Embedded/systems
Firmware rules (no exceptions/RTTI, no heap after init, ISRs): `embedded-c-firmware`, RTOS:
`rtos-concurrency`. Useful libraries: [ETL](https://github.com/ETLCPP/etl) (fixed-capacity
containers, MIT), Zephyr and ESP-IDF C++ support, `std::array`/`std::span`/`constexpr` from the
freestanding subset. Embedded Linux userland is normal hosted C++: `embedded-linux`.

## Interop/FFI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Python bindings | [nanobind](https://github.com/wjakob/nanobind) | [pybind11](https://github.com/pybind/pybind11) | BSD-3; nanobind smaller/faster, pybind11 most widespread |
| Rust | [cxx](https://github.com/dtolnay/cxx) | autocxx, C ABI + bindgen | MIT/Apache-2.0 |
| Any language | `extern "C"` API with opaque handles | SWIG | Most robust across compilers |

## Poor fits
Web frontends (use TypeScript: `frontend-engineering`), mobile app UI (Kotlin/Swift; C++ only
for shared core logic), and CRUD web backends (Go, Java, C#, Python, TypeScript are faster to build and staff).
