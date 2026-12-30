# Marvin

Marvin SDK hardware interface plugin (M6 and related).

- **Command interfaces:** Joint **`position` only**.
- **Compliance:** Selected with the vendor `ctrl_mode` (`POSITION`, `JOINT_IMPEDANCE`, `CART_IMPEDANCE`, `PD`, or `POWER_OFF`) together with the matching gain parameters.
- **End-effectors:** End-effectors on the arm’s internal bus are configured here. Standalone USB-RS485 or USB-CAN grippers and dexterous hands use [Modbus](7-modbus.md) or [CAN](8-can.md).

**Repository:** [fiveages-sim/marvin-ros2-control](https://github.com/fiveages-sim/marvin-ros2-control) · [README](https://github.com/fiveages-sim/marvin-ros2-control/blob/master/README.md)

**Plugin:** `marvin_ros2_control/MarvinHardware`

- URDF `<param>` entries are also declared as ROS 2 node parameters.
- The parameters listed under **Runtime** below can be changed while the driver is running with `ros2 param set`.

Building `marvin_ros2_control` from source needs access to the private Tianji control SDK submodule (`TJ_FX_ROBOT_CONTRL_SDK`). The `ros-jazzy-arms-ros2-control-full` deb already includes the SDK libraries (`libMarvinSDK.so` and `libKine.so`).

`left_ee_channel` / `right_ee_channel`: `1` = CAN/CAN FD, `2` = COM1 RS485.

Tool-dynamics (payload identification) wizard: `ros2 run marvin_ros2_control tool_dyn_identify_wizard`. For this wizard and MIT-mode force control on Panthera HT / ARX, see [How to use impedance control](../../2-how_to/4-controllers/13-force_control.md).

How to read **Startup only** / **Runtime**: [Hardware Interfaces](0-index.md).

## 1. Startup (bus / tool type)

| Parameter | Type / default | Meaning |
|---|---|---|
| `arm_type` | string / `"LEFT"` | `left` / `right` / `dual` (normalized) |
| `device_ip` | string / `"192.168.1.190"` | Controller IP |
| `device_port` | int / `8080` | Port |
| `left_ee_type` / `right_ee_type` | string / empty | Tool key (README §1) |
| `left_ee_channel` / `right_ee_channel` | int / `2` | Tool bus |
| `use_async_tool_comm` | bool / `true` | Async tool IO |
| `kwr75_ft_enabled` | bool / `false` | Enable the KWR75 force-torque sensor on the arm bus |
| `left_ft_enabled` | bool / `true` | Read the left KWR75 when `kwr75_ft_enabled` is `true` |
| `right_ft_enabled` | bool / `false` | Read the right KWR75 when `kwr75_ft_enabled` is `true` |
| `left_ft_channel` / `right_ft_channel` | int / `3` | SDK channel of the left / right KWR75 (`3` is COM2) |
| `ft_poll_interval_ms` | int / `0` | `0`: update the force-torque state interfaces in `read()`. `>0`: poll in a dedicated thread at this interval (ms) |
| `ft_command_code` | int / `72` (`0x48`) | Start-stream command sent to the KWR75 |
| `ft_convert_to_si` | bool / `true` | Convert force and torque to SI units |
| `ft_gravity` | double / `9.80665` | Gravity used for the unit conversion (m/s²) |
| `ft_warmup_timeout_ms` | int / `500` | Warmup timeout (ms) |
| `pd_k_gains` | double[7] / `[14,14,14,10.5,5.6,5.6,5.6]` | Per-joint stiffness in `PD` mode |
| `pd_d_gains` | double[7] / `[0.3×7]` | Per-joint damping in `PD` mode |
| `pd_control_period_ms` | int / `5` | Command period for PD velocity feedforward (ms, 0–20; below 1 disables feedforward) |

## 2. Runtime

| Parameter | Type / default | Meaning |
|---|---|---|
| `ctrl_mode` | string / `"POSITION"` | `POSITION` / `JOINT_IMPEDANCE` / `CART_IMPEDANCE` / `PD` / `POWER_OFF` |
| `joint_k_gains` / `joint_d_gains` | double[7] / `[2,2,2,1.6,1,1,1]` / `[0.4×7]` | Joint impedance |
| `cart_k_gains` / `cart_d_gains` | double[7] / `[1800,1800,1800,40,40,40,20]` / `[0.6,0.6,0.6,0.4,0.4,0.4,0.4]` | Cartesian impedance |
| `cart_type` | int / `2` | Cartesian impedance type |
| `drag_mode` | int / `-1` | `-1` no update, `0` off, `1` joint drag, `2` cartesian drag |
| `max_joint_speed` | double / `10.0` | Joint speed limit |
| `max_joint_acceleration` | double / `10.0` | Joint acceleration limit |
| `left_dyn_param` / `right_dyn_param` | double[10] / zeros | Tool dynamics |
| `left_kine_param` / `right_kine_param` | double[6] / zeros | Tool kinematics |
| `left_tool_torque` / `left_tool_velocity` | double / `1.0` | Left tool scale `[0,1]` |
| `right_tool_torque` / `right_tool_velocity` | double / `1.0` | Right tool scale `[0,1]` |
| `left_brake_release` / `right_brake_release` | bool / `false` | Brake; README: only in `POWER_OFF` with hardware inactive |
| `tool_debug_log` | bool / `false` | Tool-frame logs |
