---
name: control-systems
description: Designing, tuning, and implementing feedback controllers — modeling plants, PID tuning, stability margins, discretization, state-space/LQR/observers, and real-world issues like saturation, windup, noise, and sample rate. Use when designing or tuning a PID or motor/temperature/position control loop, analyzing stability, implementing a controller in firmware, or debugging oscillation or sluggish response. Mots-clés FR — asservissement, régulation, régulateur PID, réglage du PID, automatique, stabilité, marges de stabilité, commande par retour d'état, boucle de régulation, oscillations, saturation, anti-windup, discrétisation, correcteur
license: MIT
---

# Control Systems

## 1. Model the plant (even crudely)

- Step-test the open loop: apply a step, record the response. Fit first-order-plus-dead-time
  (gain K, time constant τ, dead time θ). Dead time is what limits achievable bandwidth.
- Or derive from physics (DC motor: electrical τ = L/R, mechanical τ = J/b). Identify
  nonlinearities: saturation, deadband, backlash, friction (stiction), rate limits.
- Tools: `python-control`, `scipy.signal`, MATLAB/Octave; system ID from logged data.

## 2. Requirements

Rise/settling time, overshoot, steady-state error, disturbance rejection, noise sensitivity,
and robustness: **phase margin ≥ 45° (≥ 60° for little overshoot), gain margin ≥ 6 dB**.
Also check the peak sensitivity **Ms = max\|1/(1+L)\| in 1.2-2.0** (1.4 conservative, 2.0
aggressive): it bounds both margins at once (Ms = 2 → GM ≥ 6 dB and PM ≥ 29°) and catches loops
that pass GM/PM separately but sit close to −1. Check the noise-to-control gain too (peak of
\|C·S\|): a huge high-frequency controller gain means a noisy actuator.
Crossover frequency must sit well below sample rate and actuator/sensor bandwidth.

## 3. PID done right

- Start from the model, not from trial and error. **SIMC PI** for FOPDT (K, τ, θ):
  Kc = τ / (K·(τc + θ)), Ti = min(τ, 4(τc + θ)), with τc = θ for tight tuning (Ms ≈ 1.6-1.7);
  raise τc (2θ or more) for robustness or to stay off saturation. Higher-order plant → reduce
  to FOPDT with the half rule (half the largest neglected time constant goes to θ, half to τ).
  Ziegler-Nichols gives aggressive, oscillatory loops: use it only as a rough first guess.
- Hand-tuning fallback: P only → raise until brisk but stable; add I to remove steady-state
  error; add D only if needed for damping (D amplifies noise).
- **Anti-windup** is mandatory when the actuator can saturate: clamp the integrator (conditional
  integration) or back-calculation (tracking time Tt ≈ √(Ti·Td), or Tt ≈ Ti for PI). Feed the
  *actual* (saturated or measured) actuator value back, not the computed one.
- **Derivative on measurement**, not on error (avoids kick on setpoint steps), with a low-pass
  filter (N ≈ 5-20, or τ_f ≈ 0.1-0.2·Td; up to 0.5·Td with noisy sensors). A mechanical
  resonance near crossover needs a notch filter or lower bandwidth, not more D.
- Setpoint weighting or rate-limiting the setpoint to reduce overshoot.
- Bumpless transfer when switching manual/auto or changing gains.

## 4. Digital implementation

- Sample rate: 10-30× the closed-loop bandwidth (equivalently ωc·Ts ≈ 0.05-0.15 rad). Jitter matters. Run the loop from a timer
  ISR or RTOS task with fixed period; use the *measured* dt only if jitter is unavoidable.
- Discretize properly (Tustin for controllers/filters; compute integrator as `I += Ki*Ts*e`).
  Remember ZOH + computation delay add ~1.5 samples of phase lag.
- Anti-alias the sensor signal before the ADC (analog RC, cutoff < fs/2).
- Fixed-point: scale gains to avoid overflow, saturate outputs (see `numerical-computing`).
- Log setpoint, measurement, output, and integrator state for tuning.
- First hardware runs: output and rate limits set, low gains, travel/temperature limit switches
  and an e-stop that cuts actuator power independently of the controller software.

## 5. Beyond PID

Cascaded loops (inner loop ≥5× faster: current → velocity → position) · feedforward (from model
or setpoint derivative: the biggest win for tracking) · state space with LQR for MIMO, Kalman
filter/observer when states aren't measured (check controllability/observability ranks) ·
MPC for constraints.

## Diagnosing

| Symptom | Likely cause |
|---|---|
| Oscillation that grows | Gain too high / too much phase lag (delay, filter, low sample rate) |
| Slow oscillation after saturation | Integrator windup |
| Limit cycle (small steady oscillation) | Deadband, stiction, quantization, backlash with integral action |
| Noisy actuator | D gain too high, no derivative filter, noisy sensor |
| Steady-state error | No integrator, or integrator clamped/saturated |
| Works in sim, fails on hardware | Unmodeled delay, sensor noise, actuator saturation, wrong sign/units |

For practical PID and filter tuning on flight controllers (Betaflight, ArduPilot, PX4) from Blackbox logs, see `drones-uav`.

For MATLAB/Simulink workflows, Octave compatibility and porting to Python, see `matlab-octave`.

Controllers that move hardware: add limits, interlocks and a safe state in hardware, not only in the control law; for machinery or safety functions follow `functional-safety` (ISO 13849 / IEC 61508).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Closed-loop step and disturbance tests on the real system meet the specs, margins and Ms are
verified (measured or from the identified model), and saturation/startup cases have been exercised.
