---
name: robotics-mechatronics
description: Robot hardware and mechatronic system design — choosing the architecture (arm, mobile base, legged), actuator and transmission selection (servos, BLDC with gearbox, quasi-direct drive, harmonic, belts, leadscrews), torque and inertia budgets per joint, encoders and sensors, power distribution and wiring, emergency stop and safety standards, simulation before hardware, and safe bring-up. Use when designing or building a robot or motorized mechanism, sizing joints and actuators, planning sensors and electronics for a robot, writing a bring-up plan, or choosing a robot simulator. Mots-clés FR — robotique, mécatronique, bras robotisé, robot mobile, actionneur, servomoteur, moteur brushless, réducteur, dimensionnement des axes, couple et inertie, codeur, arrêt d'urgence, simulation de robot, mise en service, cahier des charges
license: MIT
---

# Robotics Mechatronics

Software (ROS 2, kinematics, estimation) is in `robotics-ros2`; drives in
`motor-control-drives`; loops in `control-systems`; structure in `mechanical-design`.

## 1. Requirements as numbers

Payload, reach/workspace, speed and acceleration, repeatability/accuracy, duty cycle, runtime,
environment (dust, water, temperature), operating near people or not. These size everything.

## 2. Actuators and transmissions

| Option | Strength | Weakness |
|---|---|---|
| Hobby/smart servos (serial bus) | Fast to integrate, cheap | Limited torque, backlash, little feedback quality |
| BLDC + planetary gearbox | Power density, efficient | Backlash; heavy at high ratio |
| Quasi-direct drive (low ratio ~6-10:1) | Backdrivable, force-sensitive (legged robots) | Needs high-torque motor, more current |
| Harmonic/strain-wave | Zero backlash, high ratio, compact (arms) | Cost, limited torsional stiffness, poorly backdrivable |
| Belts / cable drives | Low backlash, motor moved off the joint | Tension maintenance, stretch |
| Leadscrew / ballscrew | Linear motion, high force | Leadscrews self-lock but are inefficient; ballscrews need a brake for vertical axes |
| Steppers | Cheap open-loop positioning (gantries, printers) | Lose steps silently; low torque at speed |

## 3. Joint budgets

For each joint, worst-case pose: gravity torque (`m·g·r` of everything outboard) + acceleration
torque (`J·α`) + friction, with margin (≥ 1.5-2×). Joints near the base carry everything
outboard: keep distal links and actuators light. Check RMS torque over the duty cycle for heat,
and gearbox rated vs peak (shock) torque. Mobile bases: traction, slope, and acceleration
forces; wheel motor stall torque at the worst incline.

## 4. Sensing

- Joint position: absolute encoders on the output (no homing; measures after backlash) or
  motor-side incremental + homing switch; resolution at the output, not the motor.
- IMU (mounting orientation and vibration isolation matter), wheel odometry, LiDAR/depth
  cameras; time-synchronize sensors (hardware trigger or PTP) for fusion.
- Current sensing in drives gives torque estimates and collision detection.

## 5. Power, wiring, EMC

Separate logic and motor power (or well-filtered), with motor regen handled (`motor-control-drives`);
main fuse and per-branch fuses; connectors rated for current with locking and strain relief;
cable routing through moving joints with bend-radius-rated cable (or slip rings); twisted pairs
for encoders and buses (CAN, RS-485, EtherCAT) and proper termination.

## 6. Safety

- **Hardware emergency stop** that removes actuator power independent of software
  (IEC 60204-1 stop categories, ISO 13850 for e-stop devices); a software stop alone is not an e-stop.
- Industrial robots: ISO 10218-1:2025 (the robot) and ISO 10218-2:2025 (applications and
  cells); the collaborative-operation requirements of ISO/TS 15066 (force/pressure limits) are
  now carried in the 2025 edition, while North American adoption (R15.06, CSA Z434) lags:
  verify current. Personal care robots: ISO 13482; industrial mobile robots: ISO 3691-4 /
  ANSI/RIA R15.08; risk assessment per ISO 12100.
- Safety functions (e-stop, protective stop, speed and force limits) need a required
  performance level from the risk assessment, met by the control architecture per
  ISO 13849-1:2023 (PL a-e) or IEC 62061 (SIL); industrial robot safety functions have
  commonly been required at PL d, category 3, unless the risk assessment justifies otherwise. Use
  safety-rated relays/drives (STO) rather than a standard MCU output.
- EU market: Machinery Regulation (EU) 2023/1230 replaces the Machinery Directive from
  20 January 2027, with explicit requirements for software-based safety functions,
  self-evolving behavior, and cybersecurity that affects safety.
- Mechanical end stops beyond soft limits; brakes on axes that fall when unpowered.

## 7. Simulate, then bring up

- Simulate kinematics, reach, and torques first: Gazebo, MuJoCo, Webots, Isaac Sim (GPU-heavy).
  Use the same URDF/MJCF as the real robot.
- Bring-up order: power with current-limited supply → each sensor → each actuator alone,
  unloaded, low current limit, soft limits set → direction and encoder sign check →
  single-joint control tuning → coordinated motion slowly → full speed. E-stop within reach at every step.

For multirotor and fixed-wing drones (power matching, flight-controller firmware, EU/France rules), see `drones-uav`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every joint meets worst-case torque with margin and RMS thermal limits, sensors and wiring are
specified, a hardware e-stop removes actuator power, and bring-up followed the staged order
with each step's checks passed.
