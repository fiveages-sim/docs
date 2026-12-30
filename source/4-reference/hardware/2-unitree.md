# Unitree

Hardware interface plugin for `unitree_sdk2`.

* **Repository:** [fiveages-sim/unitree-ros2-control](https://github.com/fiveages-sim/unitree-ros2-control) · [README](https://github.com/fiveages-sim/unitree-ros2-control/blob/main/README.md)
* **Plugin:** `unitree_ros2_control/HardwareUnitree` (all parameters apply at startup only)

Launch examples use `hardware:=unitree_sim` or `hardware:=unitree_real`, such as with `robot:=unitree_g1`.

For definitions of **Startup only** and **Runtime**, see [Hardware Interfaces](0-index.md).

## 1. Parameters

All parameters in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `domain` | int / `1` | unitree_sdk2 domain |
| `network_interface` | string / `"lo"` | NIC (`lo` in sim) |
| `robot_type` | string / `"quadruped"` | Factory key: `quadruped`, `humanoid`, `humanoid_arm_sdk`, `g1_arm_sdk` |
| `enable_high_state` | bool / `true` | High-state read (sim) |
| `show_foot_force` | bool / `false` | Log foot force |
| `default_kp` | double / `0.0` | Initial joint kp command |
| `default_kd` | double / `0.0` | Initial joint kd command |
