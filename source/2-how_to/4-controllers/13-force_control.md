# How to configure impedance mode

With impedance mode enabled, a real robotic arm yields smoothly under external contact instead of pushing back rigidly. The deployment stack chooses the startup arm control mode through `hardware.arm_ctrl_mode` in `config/robot.local.yaml`. This guide explains how to pick the right path for your robot, enable impedance mode, switch modes and tune stiffness at runtime, and verify that the change took effect.

## 1. Choose your path

| Robot | Impedance mechanism | ROS command sent | Config key & available modes |
|---|---|---|---|
| Tianji (Marvin driver) | Vendor joint impedance, Cartesian impedance, PD | Joint position | `arm_ctrl_mode:` `position`, `joint_impedance`, `cart_impedance`, `pd` |
| Rokae AR5 (Rokae driver) | Vendor joint impedance, Cartesian impedance | Joint position | `arm_ctrl_mode:` `position`, `joint_impedance`, `cartesian_impedance` |
| Rokae AR5 (iNex driver) | Vendor joint impedance | Joint position | `arm_ctrl_mode:` `position`, `joint_impedance` |
| HighTorque Panthera HT | MIT force control | Position, velocity, effort, and kp/kd | Driver `control_mode:` `mit`, `effort`, `position` |
| ARX | MIT MIX | Position, velocity, and effort | Driver `control_mode:` `full_control` |

On Tianji, Rokae, and iNex arms, compliance runs inside the vendor controller or cabinet. On HighTorque and ARX arms, compliance comes from the motor-level MIT gains.

## 2. Enable in deployment config

This section applies to Tianji and Rokae robots. HighTorque and ARX do not use `arm_ctrl_mode`; jump straight to their sections below.

1. Open `config/robot.local.yaml` on the host.
2. Set `arm_ctrl_mode` under `hardware:`.
3. Run `./quick_start.sh` and choose real hardware (or real hardware headless) from the menu to restart.

:::{code-block} yaml
hardware:
  arm_ctrl_mode: joint_impedance
:::

:::{note}
The `hardware:` block is injected only when launching real hardware. Simulation launches ignore it.
:::

Supported `arm_ctrl_mode` values by robot:

| Robot | Arm | Allowed `arm_ctrl_mode` values |
|---|---|---|
| W2, S2, M6-CCS | Tianji M6 | `position`, `joint_impedance`, `cart_impedance`, `pd` |
| M20S-CCS | Tianji M20S | `position`, `joint_impedance`, `cart_impedance`, `pd` |
| AR5-CCS, and Rokae presets on W2R / S2R | Rokae AR5 | `position`, `joint_impedance`, `cartesian_impedance` |
| iNex presets on W2R / S2R | Rokae AR5 | `position`, `joint_impedance` |

:::{tip}
Cartesian impedance uses different spellings across the two vendors: Tianji uses `cart_impedance`, while Rokae uses `cartesian_impedance`. Double-check the spelling when editing `robot.local.yaml`.
:::

Under the hood, the Tianji and Rokae descriptions uppercase `arm_ctrl_mode` and pass it to the driver's `ctrl_mode` parameter. The iNex driver enters joint impedance only when `arm_ctrl_mode` is `joint_impedance`; any other value stays in position mode.

## 3. Tianji (Marvin driver)

Startup mode comes from `hardware.arm_ctrl_mode` in `config/robot.local.yaml`. Once running, you can also switch modes dynamically via ROS parameters—first run `ros2 param list | grep ctrl_mode` to find the actual hardware node name.

| `ctrl_mode` | Behavior |
|---|---|
| `POSITION` | Position control |
| `JOINT_IMPEDANCE` | Joint impedance |
| `CART_IMPEDANCE` | Cartesian impedance |
| `PD` | Joint impedance with velocity feedforward, for low-latency teleoperation tracking |
| `POWER_OFF` | Servo power off |

:::{code-block} bash
ros2 param set /<hardware_node> ctrl_mode JOINT_IMPEDANCE
ros2 param set /<hardware_node> ctrl_mode CART_IMPEDANCE
ros2 param set /<hardware_node> ctrl_mode PD
:::

### 3.1 Joint impedance and Cartesian impedance

| Parameter | Meaning | Where to configure & when it takes effect |
|---|---|---|
| `joint_k_gains` / `joint_d_gains` | Joint impedance stiffness and damping (7 values, one per joint) | `robot.local.yaml` (selected robots) / xacro (startup); tunable at runtime via `ros2 param set` |
| `cart_k_gains` / `cart_d_gains` | Cartesian impedance stiffness and damping (7 values: first 6 for end-effector pose, 7th for nullspace / elbow angle) | xacro (startup); tunable at runtime via `ros2 param set` |

:::{code-block} bash
ros2 param set /<hardware_node> joint_k_gains "[k1, k2, k3, k4, k5, k6, k7]"
:::

:::{warning}
Before switching modes or making large stiffness changes at runtime, make sure the arm is stationary and the commanded position matches the actual position to avoid sudden jumps. If the payload is not accurately identified, lowering stiffness too far can cause the arm to sag.
:::

### 3.2 PD mode

PD mode adds velocity feedforward on top of joint impedance. It uses its own gain parameters rather than `joint_k_gains`.

| Parameter | Meaning | Where to configure & when it takes effect |
|---|---|---|
| `pd_k_gains` / `pd_d_gains` | PD mode stiffness and damping (7 values) | Robot description xacro, read at startup |
| `pd_control_period_ms` | Velocity feedforward trajectory period in ms (0–20; values below 1 disable feedforward) | Robot description xacro, read at startup |

:::{note}
Before entering PD mode, confirm that the controller has PD control enabled (`JointPIDCtlType=1` in `robot.ini`, which requires cabinet configuration access—check with support if unsure) and keep joint trajectory velocity within 180°/s. Velocity feedforward requires SDK version 43 or newer; older SDKs fall back to standard joint impedance.
:::

### 3.3 Payload identification

Tool dynamics is a 10-element array `[m, mx, my, mz, ixx, ixy, ixz, iyy, iyz, izz]` under `hardware:` in `config/robot.local.yaml`:

:::{code-block} yaml
hardware:
  left_dyn_param: [m, mx, my, mz, ixx, ixy, ixz, iyy, iyz, izz]
  right_dyn_param: [m, mx, my, mz, ixx, ixy, ixz, iyy, iyz, izz]
:::

Leaving it empty (`[]`) applies the preset payload for the configured end-effector type. Whenever you change the end-effector or fixture, run the identification wizard to measure a fresh set (avoid estimating by hand):

:::{code-block} bash
./quick_start.sh
# Select "机械臂负载辨识（工具动力学参数辨识）"
:::

You can also run the wizard directly from the command line:

:::{code-block} bash
ros2 run marvin_ros2_control tool_dyn_identify_wizard
:::

## 4. Rokae AR5 (Rokae driver)

All three modes send 7 joint positions from ROS. Even in Cartesian impedance mode, the impedance loop runs inside the Rokae cabinet while ROS continues to stream joint positions.

### 4.1 Startup configuration

Under `hardware:` in `config/robot.local.yaml`:

:::{code-block} yaml
hardware:
  arm_hardware_driver: rokae
  arm_ctrl_mode: cartesian_impedance
  rokae_command_filter_mode: double_s     # double_s | off
  rokae_dynamic_gravity: "off"            # off | external | body
  # Left/right payload (all three fields on a side must be set to override default load)
  left_load_mass: 1.2874
  left_load_cog: [-0.030145, -0.010147, 0.14785]
  left_load_inertia: [0.0, 0.0, 0.0]
:::

Initial stiffness values live in the Rokae xacro hardware block. You can also update them at runtime via ROS parameters, but only while in `POSITION` mode:

| Parameter | Meaning | Where to configure & when it takes effect |
|---|---|---|
| `joint_impedance` | Joint impedance stiffness (7 values, N·m/rad) | xacro (startup); runtime via `ros2 param set` in `POSITION` mode only |
| `cartesian_impedance` | Cartesian impedance stiffness (6 values, `[X, Y, Z, Rx, Ry, Rz]`, translation in N/m, rotation in N·m/rad) | xacro (startup); runtime via `ros2 param set` in `POSITION` mode only |

The two stiffness sets are independent; the active mode applies its own set.

### 4.2 Runtime switching and stiffness tuning

Left and right arms run as separate nodes and must be configured individually (find their names with `ros2 param list | grep ctrl_mode`):

:::{code-block} bash
ros2 param set /<rokae_hardware_node> ctrl_mode JOINT_IMPEDANCE
ros2 param set /<rokae_hardware_node> ctrl_mode CARTESIAN_IMPEDANCE
ros2 param set /<rokae_hardware_node> ctrl_mode POSITION
:::

To change stiffness at runtime, follow these three separate steps:

:::{code-block} bash
# 1. Switch to POSITION mode first
ros2 param set /<rokae_hardware_node> ctrl_mode POSITION
# 2. Update stiffness (Cartesian impedance example)
ros2 param set /<rokae_hardware_node> cartesian_impedance "[kx, ky, kz, krx, kry, krz]"
# 3. Switch back to impedance mode
ros2 param set /<rokae_hardware_node> ctrl_mode CARTESIAN_IMPEDANCE
:::

:::{note}
1. Stop upper-level trajectory senders before switching modes, and wait until the new mode is active before resuming targets.
2. Do not modify `joint_impedance` or `cartesian_impedance` while the arm is already in an impedance mode, and do not combine a mode switch and a stiffness change in the same parameter request.
:::

## 5. Rokae AR5 (iNex driver)

Under the iNex driver, both position mode and joint impedance mode stream position targets via 1 kHz ServoJ.

### 5.1 Startup configuration

Set the control mode and per-arm stiffness (7 finite non-negative values for J1–J7 in N·m/rad) under `hardware:` in `config/robot.local.yaml`, then restart:

:::{code-block} yaml
hardware:
  arm_ctrl_mode: joint_impedance
  inex_left_joint_stiffness: [k1, k2, k3, k4, k5, k6, k7]
  inex_right_joint_stiffness: [k1, k2, k3, k4, k5, k6, k7]
:::

### 5.2 Runtime switching

Call the `std_srvs/srv/SetBool` service at runtime—`true` enters joint impedance, `false` returns to position mode:

:::{code-block} bash
ros2 service call /<inex_namespace>/ar5_left_system/set_joint_impedance std_srvs/srv/SetBool "{data: true}"
ros2 service call /<inex_namespace>/ar5_right_system/set_joint_impedance std_srvs/srv/SetBool "{data: true}"
:::

During a transition, the selected arm halts until stationary, switches mode, and then resumes tracking position targets. You can also set the `ctrl_mode` parameter (`POSITION` or `JOINT_IMPEDANCE`) on the dedicated `/<hardware_name>_mode_control` node.

## 6. HighTorque Panthera HT

Panthera HT does not use `arm_ctrl_mode`. Choose its control mode through `control_mode` in the robot description xacro or launch arguments.

| Parameter | Meaning | Where to configure & when it takes effect |
|---|---|---|
| `control_mode` | `mit` sends position, velocity, effort, and kp/kd; `effort` sends torque only; `position` sends position only | xacro / launch argument (startup) |
| `joint_kp` / `joint_kd` | Arm joint MIT stiffness and damping (6 values per arm) | xacro (startup); tunable at runtime via `ros2 param set` or rqt |
| `gripper_kp` / `gripper_kd` | Gripper MIT stiffness and damping | xacro (startup); tunable at runtime via `ros2 param set` or rqt |

If you need gravity compensation, launch `ht_gravity_compensation` separately (or increase `joint_kp` as needed):

:::{code-block} bash
ros2 launch ht_gravity_compensation gravity_compensation.launch.py hardware:=real
:::

:::{warning}
Without gravity compensation, lowering `joint_kp` will cause the arm to drop. Make sure the arm is stationary and the workspace is clear before tuning gains at runtime.
:::

## 7. ARX

ARX arms run in `full_control` (MIT MIX) mode, where the driver always sends position, velocity, and effort. MIT stiffness and damping are configured in the robot description xacro hardware block and read at startup.

| Parameter | Meaning |
|---|---|
| `joint_k_gains` / `joint_d_gains` | Arm joint MIT stiffness and damping (6 values) |
| `gripper_kp` / `gripper_kd` | Gripper gains (position tracking only) |

## 8. Verify after changes

After editing configuration and restarting, check these three items:

1. Confirm that you selected real hardware—not simulation—in the `./quick_start.sh` menu.
2. Check `hardware.arm_ctrl_mode` in `config/robot.local.yaml` for typos or indentation errors.
3. Read the runtime node parameter or check startup logs:

:::{code-block} bash
# Tianji / Rokae: check active control mode
ros2 param get /<hardware_node> ctrl_mode

# Rokae iNex: check mode control node
ros2 param get /<hardware_name>_mode_control ctrl_mode

# HighTorque Panthera HT: check active joint stiffness
ros2 param get /<ht_hardware_node> joint_kp
:::

Key startup log lines to look for:

- **Tianji PD mode**: `Set to PD mode`
- **Rokae Cartesian impedance**: `Started Cartesian impedance with joint position commands`

## 9. Typical scenario: high-dynamic VR teleoperation

The example below uses a Tianji robot (for Rokae, replace the dynamics fields with `*_load_mass`, `*_load_cog`, and `*_load_inertia`; for iNex, configure payload on the teach pendant or cabinet). All three items are required together:

1. Run payload identification and write the result into `left_dyn_param` and `right_dyn_param`.
2. Set `hardware.arm_ctrl_mode` to `joint_impedance`.
3. Switch OCS2 `info_file_name` to the `_tcp` variant: `fixed_base_tcp` for full-body WBC, or `task_tcp` for dual-arm / split-body control.

:::{code-block} yaml
hardware:
  arm_ctrl_mode: joint_impedance
  left_dyn_param: [m, mx, my, mz, ixx, ixy, ixz, iyy, iyz, izz]
  right_dyn_param: [m, mx, my, mz, ixx, ixy, ixz, iyy, iyz, izz]

control:
  patch:
    ocs2_wbc_controller:
      ros__parameters:
        info_file_name: fixed_base_tcp
    # For dual-arm or split-body, use:
    # ocs2_arm_controller:
    #   ros__parameters:
    #     info_file_name: task_tcp
:::

Restart via `./quick_start.sh` and connect VR as usual. If tracking feels sluggish, floaty, or unresponsive, verify payload parameters, `arm_ctrl_mode`, and `info_file_name` in order.

## Related

- Full per-hardware parameter index: [Configurable Hardware Parameters](../../4-reference/hardware/10-hardware_parameters.md)
- [VR Teleoperation](../5-teleoperation/6-vr_teleop.md)
- [ocs2_arm_controller](../../4-reference/controllers/2-ocs2_arm_controller.md)
- [Hardware Interfaces](../../4-reference/hardware/0-index.md)
