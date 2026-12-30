# CAN

SocketCAN / CAN FD hardware interface plugins for dexterous hands (LinkerHand O6/L6/O7, Freedom V1, and Inspire RH56). For RS485 grippers and Freedom V2, see [Modbus](7-modbus.md).

**Repository:** [fiveages-sim/can-ros2-control](https://github.com/fiveages-sim/can-ros2-control) · [README](https://github.com/fiveages-sim/can-ros2-control/blob/main/README.md) §4

**Plugins:** `O6CanHardware`, `L6CanHardware`, `O7CanHardware`, `FreedomCanHardware`, `InspireCanfdHardware`.

For definitions of **Startup only** and **Runtime**, see [Hardware Interfaces](0-index.md).

## 1. LinkerHand `O6CanHardware` / `L6CanHardware` / `O7CanHardware`

| Parameter | Type / default | When | Meaning |
|---|---|---|---|
| `can_interface` | string / `"can0"` | **Startup only** | SocketCAN |
| `hand_side` | string / `"right"` | **Startup only** | Left `0x28`, right `0x27` |
| `can_id` | optional | **Startup only** | Overrides default ID |
| `read_feedback` | bool / `true` | **Startup only** | Read device feedback |
| `read_tactile` | bool / `false` | **Startup only** | Five-finger tactile topics |
| `tactile_timeout_ms` | int / `100` | **Startup only** | Tactile timeout (ms) |
| `tactile_period_ms` | int / `20` | **Startup only** | Tactile period (ms) |
| `feedback_timeout_ms` | ignored | — | README: non-blocking read. |
| `command_deadband_raw` | `0` | **Startup only** | README: kept for old xacro; not used to suppress sends |
| `send_initial_command` | bool / `false` | **Startup only** | Send the current command once during activation when `read_feedback` is `false`. Ignored when feedback is enabled |
| `left_tool_torque` / `right_tool_torque` | double / `1.0` | **Runtime** | Side-matched, 0–255 on the wire |
| `left_tool_velocity` / `right_tool_velocity` | double / `1.0` | **Runtime** | Side-matched |

## 2. `can_ros2_control/FreedomCanHardware`

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `can_interface` | string / `"can0"` | SocketCAN / CAN FD interface |
| `device_id` | int / `0` | 0–31 (`slave_id` is an alias) |
| `read_feedback` | bool / `true` | Read device feedback |
| `feedback_timeout_ms` | int / `1` | Feedback timeout (ms) |
| `command_deadband_deg` | `0` | Command deadband (deg) |

## 3. `can_ros2_control/InspireCanfdHardware`

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `can_interface` | string / `"can0"` | CAN FD |
| `hand_side` | string / `"left"` | `hand_id:=auto` → left `2`, right `1` |
| `hand_id` | `"auto"` | Aliases `slave_id` / `device_id` |
| `read_feedback` | bool / `true` | Read device feedback |
| `feedback_timeout_ms` | int / `2` | Feedback timeout (ms) |
| `default_speed` / `default_force` | int / `4000` / `6000` | Init registers |
| `wait_write_ack` | bool / `false` | Wait for write ACK |
| `command_deadband_raw` | int / `1` | Raw command deadband |
| `frame_tx_retries` | int / `20` | CAN frame transmit retries |
| `inter_frame_delay_us` | int / `1000` | Delay between frames (µs) |
