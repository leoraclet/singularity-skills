---
name: robotics-ros2
description: Robotics software engineering with ROS 2 — node design, topics/services/actions, QoS, TF frames, launch files, real-time concerns, simulation, and robot kinematics/state estimation basics. Use when building or debugging ROS 2 nodes, working with tf2, URDF, Nav2, MoveIt, Gazebo, or sensor fusion, or when robot motion or perception data is wrong. Mots-clés FR — robotique, ROS 2, nœud ROS, topics, services, actions, repères TF, fichier launch, URDF, Nav2, MoveIt, simulation Gazebo, fusion de capteurs, cinématique, navigation autonome
license: MIT
---

# Robotics and ROS 2

## Pick the distro and simulator first

- New projects: an LTS distro. Lyrical Luth (Ubuntu 26.04, EOL May 2031) or Jazzy Jalisco
  (Ubuntu 24.04, EOL May 2029). Humble (Ubuntu 22.04) ends May 2027: plan migration. Non-LTS
  distros (Kilted, EOL Dec 2026) live ~18 months; Rolling is for ROS developers, not products.
  Dates from REP 2000 / the ROS 2 releases page (verify current).
- Simulator: Gazebo (`gz sim`) via `ros_gz`, using the version paired with the distro
  (Humble: Fortress, Jazzy: Harmonic, Kilted: Ionic, Lyrical: Jetty). Gazebo Classic (`gazebo`,
  `gazebo_ros_pkgs`) is end-of-life: port old worlds and plugins instead of extending them.
- Middleware: Fast DDS is the default RMW; Cyclone DDS and `rmw_zenoh_cpp` are also Tier 1.
  All machines must use the same RMW (`RMW_IMPLEMENTATION`). Zenoh needs its router
  (`ros2 run rmw_zenoh_cpp rmw_zenohd`) but avoids multicast-discovery trouble on Wi-Fi.

## Communication choices

| Need | Use |
|---|---|
| Continuous data stream (sensors, state) | Topic |
| Quick request/response (<1 s, config, query) | Service (never block a callback waiting on it) |
| Long-running goal with feedback/cancel (navigate, grasp) | Action |
| Tunable configuration | Parameters (declare with types and ranges) |

## QoS (most "no messages received" bugs)

- Publisher and subscriber QoS must be **compatible**: a `RELIABLE` subscriber gets nothing from
  a `BEST_EFFORT` publisher. Sensor data → `SensorDataQoS` (best effort, small depth). Maps/static
  config → `TRANSIENT_LOCAL` durability so late joiners get the last message.
- Durability mismatch also silently blocks delivery: a `TRANSIENT_LOCAL` subscriber gets
  nothing from a `VOLATILE` publisher. Deadline and liveliness policies have their own
  compatibility rules. Any one incompatible policy means no connection.
- Check with `ros2 topic info -v /topic` (shows QoS of each endpoint); register the
  incompatible-QoS event callback (and deadline-missed/liveliness-lost callbacks on critical
  topics) so the mismatch is logged instead of silent.

## TF and frames (REP 103/105)

- Conventions: x forward, y left, z up; right-handed; SI units; `map → odom → base_link →
  sensor frames`. `odom` is continuous but drifts; `map` is globally consistent but can jump.
- Each transform has **exactly one** publisher. Static transforms via `static_transform_publisher`
  or URDF/robot_state_publisher.
- Look up transforms at the **message timestamp**, with a timeout. "Extrapolation into the
  future" = clock or timestamp problem; in simulation every node needs `use_sim_time: true`.
- Debug: `ros2 run tf2_tools view_frames`, `ros2 run tf2_ros tf2_echo a b`, RViz TF display.

## Node design

- Callbacks short and non-blocking; heavy work in separate threads with a
  `MultiThreadedExecutor` and appropriate callback groups (reentrant vs. mutually exclusive).
- Use lifecycle (managed) nodes for hardware drivers, for deterministic bring-up/shutdown.
- Components (composable nodes) in one process for zero-copy intra-process comms on big data.
- Real-time control loops: `ros2_control` with hardware interfaces; keep RT paths free of
  allocation, logging, and blocking DDS calls.

Robot hardware (actuators, joint budgets, e-stop, bring-up): `robotics-mechatronics`.

## Kinematics and estimation essentials

- Rotations: use quaternions (normalize them; watch ROS `(x,y,z,w)` vs. other libs' `(w,x,y,z)`
  order); avoid Euler-angle math except for display (gimbal lock, order ambiguity).
- Forward kinematics from URDF/DH; inverse kinematics via a solver (KDL, TRAC-IK, MoveIt), with
  joint limits and singularity checks.
- Fuse wheel odometry + IMU (+GPS/vision) with an EKF (`robot_localization`); set covariances
  honestly; IMU frame orientation must be right or fusion diverges.

## Debugging toolkit

`ros2 topic list/echo/hz/bw` · `ros2 node info` · `ros2 doctor` · `rqt_graph` · `ros2 bag
record -a` then replay to reproduce · RViz · `ros2 param dump`. Check `ROS_DOMAIN_ID` and
RMW implementation match across machines; DDS discovery over Wi-Fi/multicast-blocked networks
needs a discovery server, unicast peers, or `rmw_zenoh`. Limit discovery to the local machine
with `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` when nothing should leave the host.

For camera calibration, detection models, and vision deployment, see `computer-vision`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Behavior is verified in simulation **and** on hardware at low speed with an e-stop, data rates
(`hz`) and latencies meet requirements, and TF trees are complete with correct timestamps.
