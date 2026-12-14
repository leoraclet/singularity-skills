# Robotics Mechatronics: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO 10218-1/-2 (industrial robot safety)](https://www.iso.org/) — 2025 revision absorbs ISO/TS 15066 collaborative limits (paid).
- [ISO 12100, ISO 13850, ISO 13482, ISO 3691-4](https://www.iso.org/) — risk assessment, e-stop devices, personal care robots, industrial mobile robots (paid).
- [IEC 60204-1 (IEC Webstore)](https://webstore.iec.ch/) — electrical equipment of machines, stop categories 0/1/2 (paid).
- [A3 (Association for Advancing Automation)](https://www.automate.org/) — ANSI/A3 R15.06 and R15.08 robot safety standards (paid).
- [ROS 2 documentation](https://docs.ros.org/) — URDF, ros2_control, and the software side (`robotics-ros2`).
- [ISO 10218-1:2025](https://www.iso.org/standard/73933.html) and [ISO 10218-2:2025](https://www.iso.org/standard/73934.html) — industrial robot and robot-cell safety, including collaborative operation (paid).
- [EU Machinery Regulation 2023/1230 (EU-OSHA)](https://osha.europa.eu/en/legislation/directive/regulation-20231230eu-machinery) — applies from 20 January 2027, replacing Directive 2006/42/EC.
- ISO 13849-1:2023 / IEC 62061 — performance levels / SIL for safety-related control functions (paid).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Robot simulation | [Gazebo](https://gazebosim.org/) | Apache-2.0; ROS 2 integration |
| Contact-rich physics sim | [MuJoCo](https://mujoco.org/) | Apache-2.0; fast, accurate for legged/manipulation |
| Robot simulation | [Webots](https://cyberbotics.com/) | Apache-2.0; easy setup, many robot models |
| GPU sim, synthetic data | [NVIDIA Isaac Sim](https://developer.nvidia.com/isaac/sim) | Free to use, needs RTX GPU |
| Joint torque / dynamics | [Pinocchio](https://github.com/stack-of-tasks/pinocchio) | BSD-2; inverse dynamics from URDF for torque budgets |
| Hardware interface | [ros2_control](https://control.ros.org/) | Apache-2.0; standard actuator/sensor interface |
| Motion planning | [MoveIt 2](https://moveit.ai/) | BSD-3; arm planning and reach checks |
| EtherCAT master | [SOEM](https://github.com/OpenEtherCATsociety/SOEM) | GPL-2 with exception (check current licence); open EtherCAT master |
| Actuators (QDD) | [moteus](https://mjbots.com/) | Open firmware (Apache-2.0); see `motor-control-drives` |
| Cables for moving joints | [igus chainflex](https://www.igus.com/) | Vendor; flex-rated cables and cable carriers |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| ROS 1/2 topics, services, params | [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) | Community, Apache-2.0; via rosbridge, no robot code changes; can command real motion, gate it behind an e-stop |
| NVIDIA Isaac Sim scenes | [isaac-sim-mcp](https://github.com/omni-mcp/isaac-sim-mcp) | Community, MIT; Isaac Sim extension + server, Isaac Sim 4.2+ |

No mature MCP server as of Nov 2026 for Gazebo, MuJoCo, Webots or MoveIt; drive them via `gz`/`ros2` CLIs and their Python bindings.

## Learning (books, courses, guides)
- [Modern Robotics (Lynch & Park)](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) — free book, videos, and code for kinematics and dynamics.
- [Underactuated Robotics (MIT, Tedrake)](https://underactuated.csail.mit.edu/) — free; dynamics and control of legged and underactuated robots.
- [EtherCAT Technology Group](https://www.ethercat.org/) — protocol introduction and design guides.

## Communities / where experts answer
- [ROS Discourse](https://discourse.ros.org/) — hardware and ros2_control discussions.
- [Robotics Stack Exchange](https://robotics.stackexchange.com/) — ROS and robotics Q&A.
- [r/robotics](https://www.reddit.com/r/robotics/) — builds and actuator choices.
