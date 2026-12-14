# Robotics and ROS 2: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ROS 2 documentation](https://docs.ros.org/) — pick your distro (Jazzy is the current LTS in wide use); tutorials, QoS, executors, launch.
- [REP 2000: ROS 2 releases and target platforms](https://www.ros.org/reps/rep-2000.html) — distro dates, EOL, Tier 1 OS per distro (bot-protected page; the source is in the `ros2/ros2_documentation` and `ros-infrastructure/rep` repos).
- [Gazebo: installing with ROS](https://gazebosim.org/docs/latest/ros_installation/) — which Gazebo release pairs with each ROS 2 distro.
- [rmw_zenoh](https://github.com/ros2/rmw_zenoh) — Zenoh-based Tier 1 RMW; router setup and config.
- [REP 103: units and coordinate conventions](https://ros.org/reps/rep-0103.html) and [REP 105: mobile-base frames](https://ros.org/reps/rep-0105.html) — x forward, `map → odom → base_link`.
- [ros2_control](https://control.ros.org/) — hardware interfaces and real-time controller manager.
- [Nav2](https://docs.nav2.org/) — navigation stack, lifecycle bring-up, tuning guides.
- [MoveIt 2](https://moveit.ai/) — motion planning, IK solvers, MoveIt Setup Assistant.
- [Gazebo](https://gazebosim.org/) — simulation; use `ros_gz` bridges and `use_sim_time`.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Visualization | RViz2 | BSD; TF, sensor data, markers |
| Introspection | `ros2` CLI, `rqt_graph`, `tf2_tools` | Apache-2.0; topics/QoS, graph, frame trees |
| Recording and replay | `ros2 bag` (MCAP storage) | Apache-2.0; reproduce bugs offline |
| Data visualization | [Foxglove](https://foxglove.dev/) | Proprietary, free tier; MCAP/bag inspection and plots |
| State estimation | [robot_localization](https://github.com/cra-ros-pkg/robot_localization) | BSD; EKF/UKF fusion of odometry, IMU, GPS |
| Inverse kinematics | KDL, TRAC-IK, MoveIt plugins | BSD; joint-limit-aware IK |
| Simulation (alt.) | [Isaac Sim](https://developer.nvidia.com/isaac/sim) | Free, proprietary (GPU); photorealistic sensors |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Topics, services, params on a live robot | [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) | Community (robotmcp), Apache-2.0; ROS 1 and ROS 2 via rosbridge WebSocket; can publish and call services, so restrict it on real hardware |
| Native ROS 2 introspection | [ros2_mcp](https://github.com/wise-vision/ros2_mcp) | Community (small community project), MPL-2.0; native ROS 2 (no rosbridge); topics, services, interfaces |

For bags and frames the `ros2` CLI (`ros2 bag info`, `tf2_echo`) is usually enough; no official Foxglove or RViz server.

## Learning (books, courses, guides)
- [Modern Robotics, Lynch and Park](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) — free book and videos on kinematics, dynamics, screw theory.
- Thrun, Burgard, Fox, *Probabilistic Robotics* (MIT Press) — Kalman/particle filters, SLAM.
- [Underactuated Robotics (MIT)](https://underactuated.mit.edu/) — dynamics and control for robots.
- [ROS 2 Design](https://design.ros2.org/) — rationale for DDS, QoS, lifecycle nodes.

## Communities / where experts answer
- [Robotics Stack Exchange](https://robotics.stackexchange.com/) — the successor to ROS Answers (migrated 2023).
- [ROS Discourse](https://discourse.openrobotics.org/) — announcements, design discussions, working groups.
- Package GitHub issues (Nav2, MoveIt, ros2_control) — bugs and version-specific behavior.
