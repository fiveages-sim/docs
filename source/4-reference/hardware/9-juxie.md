# Juxie

CAN FD hardware interface plugin for JX motors in cyclic synchronous position (CSP) mode.

- **Repository:** [fiveages-sim/juxie-ros2-control](https://github.com/fiveages-sim/juxie-ros2-control) · [README](https://github.com/fiveages-sim/juxie-ros2-control/blob/main/README.md)
- **Plugin:** `juxie_ros2_control/JxHardware`
- **Parameter scope:** All parameters apply at startup only. See [Hardware Interfaces](0-index.md) for how to read **Startup only** and **Runtime**.

## 1. Parameters

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `can_interface` | string / `"can0"` | CAN FD interface |
| `motor_ids` | string (required) | `"1,2,3"` or `"[1,2,3]"`; order matches URDF joints |
| `control_period_ms` | int / `1` | Cycle (ms); default 1000 Hz |
| `max_position_step_nct` | int / `90` | Max per-cycle position step |
| `max_position_accel_nct` | int / `10` | Max delta change; `0` disables |
