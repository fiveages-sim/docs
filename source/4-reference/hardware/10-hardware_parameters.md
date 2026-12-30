# Configurable Hardware Parameters

This page summarizes configurable parameters across the FiveAges deployment stack and `ros2_control` hardware interfaces, organized by hardware category, with each parameter's meaning, location, and when it takes effect.

- **Startup**: requires a restart after editing.
  - Deployment-layer real-hardware parameters live under `hardware:` in `config/robot.local.yaml` and are injected only on real hardware.
  - Parameters marked `xacro` are preconfigured in the robot description package and normally do not need changes during routine deployment; edit the corresponding `*.ros2_control.xacro` when customizing.
- **Runtime**: declared as ROS parameters by the driver and tunable online via `ros2 param set /<hardware_node> <param> <value>`.

---

## 1. Common deployment-layer hardware keys (`robot.local.yaml`)

Cross-robot keys under `hardware:` in `config/robot.local.yaml`; arm-specific keys are listed in Section 2.

| Parameter | Meaning | When |
|---|---|---|
| `arm_ctrl_mode` | Startup arm control mode, e.g. `position`, `joint_impedance`, `cart_impedance` (Tianji), `cartesian_impedance` (Rokae), `pd` (Tianji) | Startup |
| `left_ee_drive_type` / `right_ee_drive_type` | Physical communication link for left/right end-effector, e.g. `marvin`, `tianji_can`, `rokae_rs485`, `usb`, `usb_can`, `ethernet` | Startup |
| `left_ee_rw_rate` / `right_ee_rw_rate` | `ros2_control` read/write rate (Hz) for standalone USB or USB-CAN end-effectors | Startup |
| `body_can_interface` | CAN FD interface name for torso and head, matching the host NIC | Startup |
| `left_ee_can_interface` / `right_ee_can_interface` | SocketCAN interface names for left/right end-effectors, matching the host NIC | Startup |
| `usb_left_port` / `usb_right_port` | USB serial device paths for left/right end-effectors (`/dev/ttyUSB*` or udev alias) | Startup |
| `left_read_tactile` / `right_read_tactile` | Enable tactile data reading for left/right end-effectors | Startup |

---

## 2. Robotic arm drivers

### 2.1 Tianji (Marvin, `marvin_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `arm_type` | Arm configuration: `left`, `right`, or `dual` | xacro | Startup |
| `device_ip` / `device_port` | Tianji (Marvin) controller IP and port | `robot.local.yaml` / xacro | Startup |
| `left_ee_type` / `right_ee_type` | End-effector type on the arm's internal bus (e.g. `rg75`, `linkerhand_o7`) | xacro | Startup |
| `left_ee_channel` / `right_ee_channel` | Internal end-effector bus channel: `1` for CAN/CAN FD, `2` for COM1 RS485 | xacro | Startup |
| `ctrl_mode` | Control mode: `POSITION`, `JOINT_IMPEDANCE`, `CART_IMPEDANCE`, `PD`, `POWER_OFF` | `robot.local.yaml` (`arm_ctrl_mode`) / ROS param | Startup / Runtime |
| `joint_k_gains` / `joint_d_gains` | Per-joint impedance stiffness and damping (7 values) | `robot.local.yaml` (selected robots) / xacro / ROS param | Startup / Runtime |
| `cart_k_gains` / `cart_d_gains` | 7-D Cartesian impedance stiffness and damping (first 6 for end-effector pose, 7th for nullspace / elbow angle) | xacro / ROS param | Startup / Runtime |
| `cart_type` | Cartesian impedance type enum integer in Marvin SDK | xacro / ROS param | Startup / Runtime |
| `pd_k_gains` / `pd_d_gains` | Per-joint stiffness and damping in PD mode (7 values) | xacro | Startup |
| `pd_control_period_ms` | Command period for PD velocity feedforward (ms, 0–20; below 1 disables feedforward) | xacro | Startup |
| `drag_mode` | Gravity-compensated drag teaching: `-1` unchanged, `0` off, `1` joint space, `2` Cartesian space | xacro / ROS param | Startup / Runtime |
| `max_joint_speed` / `max_joint_acceleration` | Maximum joint speed and acceleration limits (Marvin SDK scale) | `robot.local.yaml` / xacro / ROS param | Startup / Runtime |
| `left_dyn_param` / `right_dyn_param` | 10-D tool dynamics `[m, mx, my, mz, ixx, ixy, ixz, iyy, iyz, izz]` (generate with the payload identification wizard) | `robot.local.yaml` / ROS param | Startup / Runtime |
| `left_kine_param` / `right_kine_param` | 6-D tool kinematics (flange-to-TCP position and orientation offset) | xacro / ROS param | Startup / Runtime |
| `left_tool_torque` / `left_tool_velocity` (and right counterparts) | Internal end-effector torque and velocity ratio (normalized 0–1) | xacro / ROS param | Startup / Runtime |
| `left_brake_release` / `right_brake_release` | Manual brake release switch (allowed only in `POWER_OFF` with hardware `inactive`) | xacro / ROS param | Startup / Runtime |

### 2.2 Rokae AR5 (Rokae driver, `rokae_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `arm_hardware_driver` | Explicitly select `rokae` as the arm driver | `robot.local.yaml` | Startup |
| `ctrl_mode` (deploy key `arm_ctrl_mode`) | Control mode: `POSITION`, `JOINT_IMPEDANCE`, `CARTESIAN_IMPEDANCE` | `robot.local.yaml` / ROS param | Startup / Runtime |
| `joint_impedance` | 7-joint impedance stiffness (N·m/rad) | xacro / ROS param | Startup / Runtime (`POSITION` mode only) |
| `cartesian_impedance` | 6-D Cartesian impedance stiffness `[X, Y, Z, Rx, Ry, Rz]` (translation N/m, rotation N·m/rad) | xacro / ROS param | Startup / Runtime (`POSITION` mode only) |
| `left_arm_ip` / `right_arm_ip` | Left/right arm cabinet IP addresses | `robot.local.yaml` | Startup |
| `left_local_ip` / `right_local_ip` | Host NIC IP addresses on the left/right arm subnets | `robot.local.yaml` | Startup |
| `left_arm_cpu_affinity` / `right_arm_cpu_affinity` | CPU core IDs pinned for left/right real-time control threads | `robot.local.yaml` | Startup |
| `rokae_command_filter_mode` | Command smoothing filter: `double_s` (double-S profile) or `off` (passthrough) | `robot.local.yaml` | Startup |
| `rokae_command_filter_max_velocity` | Command filter maximum joint velocity limit | `robot.local.yaml` | Startup |
| `rokae_command_filter_max_acceleration` | Command filter maximum joint acceleration limit | `robot.local.yaml` | Startup |
| `rokae_command_filter_max_jerk` | Command filter maximum joint jerk limit | `robot.local.yaml` | Startup |
| `rokae_dynamic_gravity` | Dynamic gravity compensation for tilted base: `off`, `external` (pose topic), or `body` (`base_footprint -> arm_base` TF) | `robot.local.yaml` | Startup |
| `left_load_mass` / `left_load_cog` / `left_load_inertia` (and right counterparts) | Payload mass (kg), center of gravity `[x, y, z]` (m), and inertia `[ixx, iyy, izz]` (kg·m²); all three on a side must be set to override cabinet load | `robot.local.yaml` / xacro | Startup |
| `tool_torque` / `tool_velocity` | Internal RS485 end-effector torque and velocity ratio (normalized 0–1) | xacro / ROS param | Startup / Runtime |

### 2.3 Rokae AR5 (iNex driver, `inex_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `arm_ctrl_mode` | Startup control mode: `position` or `joint_impedance` | `robot.local.yaml` | Startup |
| `inex_left_joint_stiffness` / `inex_right_joint_stiffness` | Left/right J1–J7 joint impedance stiffness (N·m/rad) | `robot.local.yaml` | Startup |
| `inex_servo_lookahead_s` | ServoJ trajectory lookahead time (s) | `robot.local.yaml` | Startup |
| `inex_servo_damping_ratio` | ServoJ tracking damping ratio (dimensionless) | `robot.local.yaml` | Startup |
| `inex_servo_ff_filter_tau_s` | ServoJ velocity feedforward low-pass filter time constant (s) | `robot.local.yaml` | Startup |
| `inex_servo_ff_gain` | ServoJ velocity feedforward gain (0–1) | `robot.local.yaml` | Startup |
| `inex_servo_max_vel_deg_s` / `inex_servo_max_acc_deg_s2` / `inex_servo_jerk_deg_s3` | ServoJ velocity (deg/s), acceleration (deg/s²), and jerk (deg/s³) limits | `robot.local.yaml` | Startup |
| `inex_state_timeout_ms` | Low-level state feedback timeout (ms) | `robot.local.yaml` | Startup |
| `inex_command_hold_timeout_ms` / `inex_command_fault_timeout_ms` | Command dropout thresholds for holding position and faulting (ms) | `robot.local.yaml` | Startup |
| `ctrl_mode` (node `/<hardware_name>_mode_control`) | Runtime switch between `POSITION` and `JOINT_IMPEDANCE` (also available via `set_joint_impedance` service) | ROS param / service | Runtime |

### 2.4 HighTorque Panthera HT (`ht_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `control_mode` | Motor control mode: `mit` (position + velocity + feedforward torque + kp/kd), `effort` (torque only), or `position` (position only) | xacro / launch | Startup |
| `config_file` | Path to the motor YAML config. On dual-arm setups the `dual_config_file` xacro argument selects the dual-arm YAML and passes it as `config_file` | xacro | Startup |
| `usb_select` | USB control box selection: `auto` or explicit USB port path (when multiple boxes are connected) | xacro | Startup |
| `max_torques` / `max_velocities` | Torque and velocity limits for 7 DOF per arm (6 arm joints + 1 gripper) | xacro | Startup |
| `joint_kp` / `joint_kd` | MIT stiffness and damping for 6 arm joints per arm | xacro / ROS param | Startup / Runtime (supports rqt) |
| `gripper_kp` / `gripper_kd` | Gripper motor MIT stiffness and damping (scalar) | xacro / ROS param | Startup / Runtime (supports rqt) |
| `gripper_rad_to_m` | Conversion ratio from gripper motor angle (rad) to stroke (m) | xacro | Startup |
| `shutdown_return_home` | Smoothly interpolate to zero position before entering damping on shutdown | xacro | Startup |

### 2.5 ARX (`arx_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `control_mode` | Arm control mode, fixed to `full_control` (MIT MIX) | xacro | Startup |
| `can_interface` | SocketCAN interface name for the arm | xacro / launch | Startup |
| `joint_k_gains` / `joint_d_gains` | MIT stiffness and damping for 6 arm joints | xacro / ROS param | Startup / Runtime |
| `gripper_kp` / `gripper_kd` | Gripper position-control stiffness and damping | xacro / ROS param | Startup / Runtime |
| `shutdown_return_home` / `shutdown_home` / `shutdown_home_velocity` / `shutdown_home_timeout` | Return-to-home on shutdown, target angles, speed, and timeout | xacro | Startup |

### 2.6 Dobot CR (`dobot_cr_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `robot_ip` | Arm cabinet IP address | xacro | Startup |
| `servo_time` | ServoJ command period (s), matching `1 / controller_manager.update_rate` | xacro | Startup |
| `aheadtime` | ServoJ trajectory lookahead smoothing factor (dimensionless, 20–100; higher is smoother with more lag) | xacro | Startup |
| `gain` | ServoJ trajectory tracking proportional gain (dimensionless, 200–1000; higher is stiffer) | xacro | Startup |
| `speed_factor` | Global speed scaling factor (percent, 1–100) | xacro | Startup |
| `verbose` | Print TCP communication and low-level command debug logs | xacro | Startup |
| `gripper_type` / `gripper_read_frequency_divider` | Gripper brand (e.g. `changingtek`) and state-read frequency divider | xacro | Startup |

### 2.7 Unitree (`unitree_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `domain` | DDS Domain ID for `unitree_sdk2` | xacro | Startup |
| `network_interface` | NIC name for DDS communication (typically `lo` in local simulation) | xacro | Startup |
| `robot_type` | Robot and interface mode: `quadruped`, `humanoid`, `humanoid_arm_sdk`, `g1_arm_sdk` | xacro | Startup |
| `enable_high_state` | Subscribe to high-level robot motion state (commonly used in simulation) | xacro | Startup |
| `show_foot_force` | Print real-time foot contact force in terminal logs | xacro | Startup |
| `default_kp` / `default_kd` | Initial per-joint kp and kd sent at startup | xacro | Startup |

---

## 3. Torso and head drivers (CSP position control)

### 3.1 Juxie (`juxie_ros2_control`, CAN FD)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `can_interface` | CAN FD interface name | `robot.local.yaml` (`body_can_interface`) / xacro | Startup |
| `motor_ids` | Motor CAN ID list, matching URDF joint order | xacro | Startup |
| `control_period_ms` | CSP synchronous position control period (ms) | xacro | Startup |
| `max_position_step_nct` | Maximum per-cycle position step in `nct` (drive encoder counts), guarding against command jumps | xacro | Startup |
| `max_position_accel_nct` | Maximum change in per-cycle position step (`nct/cycle²`, acceleration guard; `0` disables) | xacro | Startup |

### 3.2 Eyou CAN FD (`eyou_canfd_ros2_control`)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `can_interface` | CAN FD interface name | xacro | Startup |
| `motor_ids` | Motor CAN ID list (required), matching URDF joint order | xacro | Startup |
| `reduction_ratios` | Per-joint gear reduction ratios | xacro | Startup |
| `control_period_ms` | CSP synchronous position control period (ms, 1–20) | xacro | Startup |
| `command_timeout_ms` | Upper-level command dropout timeout (ms) | xacro | Startup |
| `max_velocity_rad_s` | Per-axis maximum velocity limit (rad/s) | xacro | Startup |
| `max_acceleration_rad_s2` | Per-axis maximum acceleration limit during normal tracking (rad/s²) | xacro | Startup |
| `max_jerk_rad_s3` | Per-axis maximum jerk limit shared by normal tracking and emergency stop (rad/s³) | xacro | Startup |
| `stop_deceleration_rad_s2` | Maximum controlled-stop deceleration on fault (rad/s²) | xacro | Startup |
| `cpu_affinity` / `irq_cpu_affinity` | CPU core IDs pinned for the CAN thread and NIC hardware IRQ | xacro | Startup |
| `position_loop_bandwidth_1_per_s` | Motor position-loop bandwidth (1/s) | xacro | Startup |

---

## 4. End-effector drivers

### 4.1 Modbus end-effectors (`modbus_ros2_control`, USB-RS485)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `serial_port` | USB-to-RS485 serial device path | `robot.local.yaml` (`usb_left_port` / `usb_right_port`) / xacro | Startup |
| `baudrate` | Serial baud rate | xacro | Startup |
| `slave_id` | Modbus slave ID (some dexterous hands accept `auto` to match left/right defaults) | xacro | Startup |
| `gripper_type` / `variant` | Gripper brand (`changingtek` or `jodell`) and stroke variant (e.g. `90c`, `90d`) | xacro | Startup |
| `hand_side` / `hand_type` | Left/right side (affects default slave ID) and hand model (O6 / L6 / O7) | xacro | Startup |
| `response_timeout_ms` / `byte_timeout_ms` | Modbus frame response timeout and inter-byte timeout (ms) | xacro | Startup |
| `read_feedback` | Poll end-effector state feedback (disable to save bus bandwidth) | xacro | Startup |
| `left_tool_torque` / `right_tool_torque` (or `tool_torque`) | Dexterous hand grasp torque ratio (normalized 0–1) | xacro / ROS param | Startup / Runtime |
| `left_tool_velocity` / `right_tool_velocity` (or `tool_velocity`) | Dexterous hand motion velocity ratio (normalized 0–1) | xacro / ROS param | Startup / Runtime |
| `kp` / `ki` / `kd`, `torque_limit` | XHand1 dexterous hand PID gains and torque limit | xacro | Startup |

### 4.2 CAN end-effectors (`can_ros2_control`, SocketCAN / CAN FD)

| Parameter | Meaning | Location | When |
|---|---|---|---|
| `can_interface` | SocketCAN / CAN FD interface name | `robot.local.yaml` (`left_ee_can_interface` / `right_ee_can_interface`) / xacro | Startup |
| `hand_side` | Left or right side (matches default CAN ID) | xacro | Startup |
| `can_id` / `device_id` | Explicit device CAN ID (overrides left/right default) | xacro | Startup |
| `read_feedback` | Read end-effector joint state feedback | xacro | Startup |
| `read_tactile` | Read and publish five-finger tactile topics | `robot.local.yaml` (`left_read_tactile` / `right_read_tactile`) / xacro | Startup |
| `tactile_period_ms` / `tactile_timeout_ms` | Tactile polling interval and timeout (ms) | xacro | Startup |
| `left_tool_torque` / `right_tool_torque` | LinkerHand grasp torque ratio (normalized 0–1) | xacro / ROS param | Startup / Runtime |
| `left_tool_velocity` / `right_tool_velocity` | LinkerHand motion velocity ratio (normalized 0–1) | xacro / ROS param | Startup / Runtime |

---

## Related

- Full impedance and force control configuration steps: [How to configure impedance mode](../../2-how_to/4-controllers/13-force_control.md)
- Per-driver reference pages: [Hardware Interfaces](0-index.md), [Tianji (Marvin)](6-marvin.md), [HighTorque](5-ht.md), [ARX](4-arx.md), [Dobot](3-dobot.md), [Unitree](2-unitree.md), [Juxie](9-juxie.md), [Modbus](7-modbus.md), [CAN](8-can.md)
