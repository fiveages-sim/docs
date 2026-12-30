# Modbus

RS485 / Modbus RTU hardware interface plugins for grippers, dexterous hands, and the KWR75 force-torque sensor.

**Repository:** [fiveages-sim/modbus-ros2-control](https://github.com/fiveages-sim/modbus-ros2-control) · [README](https://github.com/fiveages-sim/modbus-ros2-control/blob/main/README.md) §4

**Plugins:** `ModbusHardware`, `DexterousHandHardware`, `InspireHandHardware`, `FreedomRS485Hardware`, `XHand1RS485Hardware`, `TheoHandModbusHardware`, `Kwr75ForceTorqueSensor`.

Parameters default to **Startup only**, except for tool-scale rows handled via `on_set_parameters`. See [Hardware Interfaces](0-index.md) for definitions of **Startup only** and **Runtime**.

## 1. `modbus_ros2_control/ModbusHardware`

Grippers: `changingtek` (variants `90c` / `90d`) or `jodell`.

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `gripper_type` | string / `"changingtek"` | `changingtek` or `jodell` |
| `variant` | string / `"90c"` | Changingtek `90c` / `90d` |
| `serial_port` | string / `"/dev/ttyUSB0"` | USB-RS485 |
| `slave_id` | int / `1` (Jodell default `0x09`) | Modbus slave |
| `baudrate` | uint / `115200` | Serial baud rate |
| `parity` | char / `N` | Parity: `N` none, `E` even, `O` odd |
| `data_bits` | int / `8` | Data bits |
| `stop_bits` | int / `1` | Stop bits |
| `response_timeout_ms` | int / `100` | Transaction response timeout (ms) |
| `byte_timeout_ms` | int / `50` | Inter-byte timeout (ms) |

## 2. `modbus_ros2_control/DexterousHandHardware`

LinkerHand O6/L6/O7 over Modbus. A `hand_type` value containing `INSPIRE` or `RH56` is rejected.

| Parameter | Type / default | When | Meaning |
|---|---|---|---|
| `serial_port` | string / `"/dev/ttyUSB0"` (README: required) | **Startup only** | Serial port |
| `hand_side` | string / `"right"` | **Startup only** | Left `0x28`, right `0x27` |
| `hand_type` | string / `"simple_dexterous_hand"` | **Startup only** | Distinguishes O6 / L6 / O7 |
| `response_timeout_ms` | int / `20` | **Startup only** | Response timeout (ms) |
| `byte_timeout_ms` | int / `5` | **Startup only** | Inter-byte timeout (ms) |
| `left_tool_torque` / `right_tool_torque` | double / `1.0` | **Runtime** | Side-matched `[0,1]` |
| `left_tool_velocity` / `right_tool_velocity` | double / `1.0` | **Runtime** | Side-matched `[0,1]` |

## 3. `modbus_ros2_control/InspireHandHardware`

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `serial_port` | string / `"/dev/ttyUSB0"` | Serial port |
| `hand_side` | string / `"left"` | With `slave_id:=auto`: left `2`, right `1` |
| `slave_id` | string / `"auto"` | Modbus slave id |
| `baudrate` | int / `115200` | Serial baud rate |
| `read_feedback` | bool / `true` | Read device feedback |
| `background_period_ms` | int / `20` | Background I/O period (ms) |
| `command_deadband_raw` | int / `1` | Command deadband (raw units) |
| `default_speed` | int / `4000` | Default speed register |
| `default_force` | int / `6000` | Default force register |

## 4. `modbus_ros2_control/FreedomRS485Hardware`

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `protocol_version` | string / `"auto"` | `freedomv1` / `freedomv2` |
| `serial_port` | string / `"/dev/ttyUSB0"` | Serial port |
| `hand_side` | string | Left or right |
| `baudrate` | int / `115200` | Serial baud rate |
| `slave_id` | string / `"auto"` | Modbus slave id |
| `command_speed` | int / `100` | Command speed |
| `current_limit` | int / `100` | Current limit |
| `command_deadband_deg` | int / `0` | Command deadband (deg) |
| `feedback_timeout_ms` | int / `20` | Feedback timeout (ms) |
| `background_period_ms` | int / `20` | Background I/O period (ms) |
| `read_feedback` | bool / `true` | Read device feedback |

## 5. `modbus_ros2_control/XHand1RS485Hardware`

| Parameter | Type / default | When | Meaning |
|---|---|---|---|
| `serial_port` | string / `"/dev/ttyUSB0"` | **Startup only** | Serial port |
| `baudrate` | int / `3000000` | **Startup only** | Serial baud rate |
| `hand_id` / `host_id` | int / `0` / `0xFE` | **Startup only** | Device id; Host id |
| `kp` / `ki` / `kd` | int / `100` / `0` / `0` | **Startup only** | Per-frame |
| `torque_limit` | int / `300` | **Startup only** | Base torque cap |
| `tool_torque` | double / `0.8` | **Runtime** | Ratio `[0,1]` |
| `tool_velocity` | double / `0.0` | **Runtime** | `≤0` unlimited; `(0,1]` scaled |
| `control_mode` | int / `3` | **Startup only** | Control mode sent in each frame (`3`: position) |
| `command_deadband_rad` | double / `0.001` | **Startup only** | Command deadband (rad) |
| `feedback_timeout_ms` | int / `50` | **Startup only** | Feedback timeout (ms) |
| `read_feedback` | bool / `true` | **Startup only** | Read device feedback |
| `require_initial_feedback` | bool / `true` | **Startup only** | Suppress position commands until startup feedback is received |

## 6. `modbus_ros2_control/TheoHandModbusHardware`

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `serial_port` | string / `"/dev/ttyUSB0"` | Serial port |
| `baudrate` | int / `115200` | Serial baud rate |
| `slave_id` | int / left `2`, right `1` | Modbus slave id |
| `read_feedback` | bool / `true` | Read device feedback |
| `background_period_ms` | int / `200` | Background I/O period (ms) |
| `command_deadband_raw` | int / `1` | Command deadband (raw units) |
| `command_settle_ms` | int / `100` | Minimum gap after the previous Modbus request before sending a command (ms) |
| `feedback_quiet_after_write_ms` | int / `500` | Pause feedback reads after a write (ms) |

## 7. `modbus_ros2_control/Kwr75ForceTorqueSensor`

`SensorInterface`. Default baud rate is `115200`.

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `serial_port` | string / `"/dev/ttyUSB0"` | Serial port |
| `baudrate` | int / `115200` | Serial baud rate |
| `command_code` | int / `72` (`0x48`) | Start-stream command |
| `convert_to_si` | bool / `true` | Kg→N |
| `response_timeout_ms` | int / `50` | Response timeout (ms) |
| `startup_delay_ms` | int / `50` | Startup delay (ms) |
| `warmup_attempts` | int / `20` | Warmup attempts |
| `wrench_topic` / `frame_id` | string / `""` / `"ft_sensor"` | Optional `WrenchStamped` |
| `gravity` | double / `9.80665` | Gravity (m/s²) |
| `read_timeout_ms` | int / `3` | Read timeout (ms) |
| `max_read_failures` | int / `3` | Max consecutive read failures |
