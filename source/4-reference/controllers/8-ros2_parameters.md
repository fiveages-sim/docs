# Controller ROS 2 parameters

ROS 2 parameters for public controllers in [arms_ros2_control](https://github.com/fiveages-sim/arms_ros2_control):

- Code pin: [`9a1da3ba`](https://github.com/fiveages-sim/arms_ros2_control/tree/9a1da3ba3747b3042866422c2269c1d49bb02f48).
- **Startup / Runtime** wording matches the READMEs in [pull request #120](https://github.com/fiveages-sim/arms_ros2_control/pull/120) (`e1b7a147`).
- How to load and inspect: [Configure ROS 2 controller parameters](../../2-how_to/4-controllers/12-ros2_parameters.md).
- Topics and FSM integers are documented on the per-controller pages.

```{admonition} Source of truth
:class: important

Names, types, and defaults come from the linked README (or `auto_declare` / `declare_parameter` at the code pin when the README says so). **When** tags are **Runtime** / **Startup only** / **Unverified** as in #120. Framework commons (`joints`, `update_rate`, `command_interfaces`, `state_interfaces`, optional `command_prefix`) are documented in [Configure ROS 2 controller parameters](../../2-how_to/4-controllers/12-ros2_parameters.md#framework-common-parameters).
```

## 1. How to read the tables

Three columns: **Parameter**, **Type / default**, **Meaning** (the **When** tag is the last sentence of Meaning).

| Tag | Evidence (#120) |
|-----|-----------------|
| **Runtime** | `get_parameter` on the next HOME enter, MOVEJ enter / joint command, waist position plan, interpolating MoveL, MOVEJ `cartesian_defaults`, or HOLD enter / each HOLD `run` (`StateHold::updateParam`) |
| **Startup only** | Member set in `on_init` / constructor / first waist-planner create; or README “reload / restart” |
| **Unverified** | No documented key in these tables is Unverified in #120 |

`config/ocs2/*.info` is loaded from files on disk (`robot_name` selects `{robot_name}_description`; the task file is `{pkg}/config/ocs2/task.info` unless launch YAML sets `info_file_name`).

## 2. Shared FSM parameters

**Basic Joint Controller** and **OCS2 Arm Controller** both use `libraries/arms_controller_common/` (`StateHome`, `StateHold`, `StateMoveJ`). This section indexes those shared ROS 2 names:

- Package-specific keys stay in the controller sections below, and the controller Hold sections link to the shared Hold table.
- Fuller prose: [Shared mechanisms](../../2-how_to/4-controllers/12-ros2_parameters.md#shared-mechanisms).

Separate lists and scope rules:

- [Framework-common parameters](../../2-how_to/4-controllers/12-ros2_parameters.md#framework-common-parameters): `joints`, `update_rate`, `command_interfaces`, `state_interfaces`, optional `command_prefix`.
- [Adaptive Gripper Controller](#4-adaptive-gripper-controller): `joint` and the force keys.
- [arms_target_manager](#arms-target-manager): command node parameters.
- [OCS2 WBC Controller](#7-ocs2-wbc-controller): names come from the private `ocs2-wbc-controller` README after access.
- At pin [`9a1da3ba`](https://github.com/fiveages-sim/arms_ros2_control/tree/9a1da3ba3747b3042866422c2269c1d49bb02f48), the public tree’s Home / Hold `auto_declare` calls are in Basic Joint and OCS2 Arm, so this index covers those two controllers.
- Waist keys stay in each controller section (only `waist_lifting_duration` is **Runtime**).

### 2.1 Home (`StateHome`)

- Both controllers pass `auto_declare` into `StateHome::init`, which reads `home_1` … `home_10` from YAML overrides and stops at the first missing name.
- Both controllers `auto_declare` `home_duration`, `home_interpolation_type` (`"linear"`), `home_tanh_scale`, and `switch_command_base`.
- The `StateHome` constructor calls `declare_parameter` for `home_max_velocity`, `home_max_acceleration`, and `home_max_jerk` when those names are absent (defaults `2.0` / `4.0` / `20.0`). The common README lists those limits; the Basic Joint §3 YAML example omits them.
- Same defaults and **When** tags: [shared Home](../../2-how_to/4-controllers/12-ros2_parameters.md#home-statehome).
- OCS2-only `home_pos` / `rest_pos` are rows on the [OCS2 Arm Controller](#5-ocs2-arm-controller) table.

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `home_1` … `home_10` | double[] / from YAML (`home_1` required) | Preset configurations. **Startup only** (`StateHome::init`; not re-read). |
| `home_duration` | double / `3.0` | Interpolation duration (s). **Runtime** (next HOME enter or config switch). |
| `home_interpolation_type` | string / `"linear"` | `"tanh"` \| `"linear"` \| `"doubles"` \| `"none"` (Home has no `"servo"`). **Runtime**. |
| `home_tanh_scale` | double / `3.0` | tanh scale. **Runtime**. |
| `home_max_velocity` | double / `2.0` | Speed limit. **Runtime**. |
| `home_max_acceleration` | double / `4.0` | Acceleration limit. **Runtime**. |
| `home_max_jerk` | double / `20.0` | Jerk limit. **Runtime**. |
| `switch_command_base` | integer / `100` | HOME config switching. **Startup only** (constructor). |

(shared-state-hold)=
### 2.2 Hold (`StateHold`)

Both controllers `auto_declare` these keys (default `0.1`) and use `arms_controller_common::StateHold`. Enter and each HOLD `run`: [shared Hold](../../2-how_to/4-controllers/12-ros2_parameters.md#hold-statehold). MIX HOLD impedance (`default_gains`) stays on the OCS2 Arm table.

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `hold_first_check_position_threshold` | double / `0.1` | First HOLD check after enter (measured vs hold targets). If any joint exceeds this, retarget hold to current measured positions to avoid a startup jump, then mark the first check passed. `≤ 0` skips the first check. **Runtime**. |
| `hold_position_threshold` | double / `0.1` | After the first check has passed, if measured vs hold target exceeds this, retarget hold to current measured positions. `≤ 0` disables automatic adjustment. **Runtime**. |

### 2.3 MoveJ (`StateMoveJ`)

The primary MoveJ parameter table is [Basic Joint → MoveJ](#basic-joint-movej). **OCS2 Arm Controller** declare-time deltas against that table are `movej_interpolation_type` `"linear"` and `movej_trajectory_blend_ratio` `0.2`, stated on the [OCS2 Arm Controller](#5-ocs2-arm-controller) section.

(basic-joint-controller)=
## 3. Basic Joint Controller

- Plugin: `basic_joint_controller/BasicJointController`.
- Shared parameters: [framework-common keys](../../2-how_to/4-controllers/12-ros2_parameters.md#framework-common-parameters), [shared Home](../../2-how_to/4-controllers/12-ros2_parameters.md#home-statehome), and [shared Hold](../../2-how_to/4-controllers/12-ros2_parameters.md#hold-statehold).
- Source docs: README [#120](https://github.com/fiveages-sim/arms_ros2_control/blob/e1b7a147effca2f29f7cced0b2942837b096c1ff/controller/basic_joint_controller/README.md) / [README_zh](https://github.com/fiveages-sim/arms_ros2_control/blob/e1b7a147effca2f29f7cced0b2942837b096c1ff/controller/basic_joint_controller/README_zh.md).
- Topics: [Basic Joint Controller](7-basic_joint_controller.md).
- How-to: [Use Basic Joint Controller](../../2-how_to/4-controllers/11-basic_joint.md).

This is the **primary MoveJ parameter table**. Dexterous hand uses `target_command_*` on this controller.

(basic-joint-movej)=
### 3.1 MoveJ

README defaults appear below. Shared C++ `auto_declare` on **OCS2 Arm Controller** uses `movej_interpolation_type` `"linear"` and `movej_trajectory_blend_ratio` `0.2` (documented as a delta in the OCS2 Arm Controller section).

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `movej_duration` | double / `3.0` | Lower bound for `target_joint_position` (tanh / linear / doubles). **Runtime**. |
| `movej_interpolation_type` | string / `"tanh"` (README YAML) | `"tanh"` \| `"linear"` \| `"doubles"` \| `"none"` (README_zh also `"servo"`). **Runtime**. |
| `movej_tanh_scale` | double / `3.0` | tanh scale. **Runtime**. |
| `movej_trajectory_duration` | double / `3.0` | Multi-waypoint duration. **Runtime**. |
| `movej_trajectory_blend_ratio` | double / `0.0` | Waypoint blend. **Runtime**. |
| `movej_max_velocity` | double / `2.0` | Peak joint speed; may extend duration. **Runtime**. |
| `movej_max_acceleration` | double / `4.0` | doubles only. **Runtime**. |
| `movej_max_jerk` | double / `20.0` | doubles only. **Runtime**. |
| `movej_auto_extend_duration` | bool / `true` | `false` keeps a fixed duration. **Runtime**. |

`none` keeps a fixed duration without extension. `joint_trajectory_with_para` uses the same vel/acc/jerk when a waypoint omits those arrays.

MOVEJ `cartesian_defaults.*` (IK MoveL when `lina_planning` is present) are **Runtime** on the next MOVEJ command — [`arms_target_manager` README in #120](https://github.com/fiveages-sim/arms_ros2_control/blob/e1b7a147effca2f29f7cced0b2942837b096c1ff/command/arms_target_manager/README.md).

### 3.2 dexterous hand (`target_command`)

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `target_command_enabled` | bool / `false` | Switch/percent topics. **Startup only**. |
| `target_command_close_config` | int / `1` | Close pose index in Home configs (0-based). **Startup only**. |
| `target_command_open_config` | int / `0` | Open pose index. **Startup only**. |

### 3.3 Waist

Only `waist_lifting_duration` is **Runtime**. Type, speed triples, kinematics, and TF frames are **Startup only** (first planner create or `on_init`).

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `waist_lifting_enabled` | bool / `false` | Declares waist params and topics. **Startup only**. |
| `waist_lifting_type` | string / `"three_joint"` | `"three_joint"` \| `"single_joint"`. **Startup only**. |
| `waist_lifting_duration` | double / `3.0` | Re-read on the next waist position plan. **Runtime**. |
| `waist_lifting_default_parameter` | double[3] / `[0.25, 1.0, 5.0]` | `[max_speed, accel, decel]`. **Startup only**. |
| `waist_turning_default_parameter` | double[3] / `[0.25, 1.0, 5.0]` | `[max_speed, accel, decel]`. **Startup only**. |
| `waist_absolute_source_frame` | string / `"base_footprint"` | Absolute `(x, z)` (W2 default). **Startup only**. |
| `waist_absolute_target_frame` | string / `"body_base"` | `phi` / relative planning. **Startup only**. |
| `waist_l1` / `waist_l2` | double / `0.322` / `0.355` | three_joint. **Startup only**. |
| `waist_rotation_direction` | double[3] / `[1, 1, 1]` | three_joint. **Startup only**. |
| `waist_angle_offset` | double[3] / `[0, 0, 0]` | three_joint. **Startup only**. |
| `waist_single_joint_direction` | double / `1.0` | single_joint (ARX Lift / Lift 2S). **Startup only**. |
| `waist_single_joint_offset` | double / `0.0` | single_joint. **Startup only**. |
| `waist_single_joint_pitch_joint` | string / `"_no_pitch_"` (README) | Name not in `joints` → pitch disabled. Source `auto_declare` default is `"body_joint2"`. **Startup only**. |
| `waist_single_joint_pitch_direction` | double / `1.0` | single_joint. **Startup only**. |
| `waist_single_joint_pitch_offset` | double / `0.0` | single_joint. **Startup only**. |

Lift 2S example (`body_joint_controller`): `waist_lifting_enabled: true`, `waist_lifting_type: single_joint`, `waist_absolute_source_frame: base_link`, `waist_absolute_target_frame: lift_link`. Overlay: [`arx_lift2s_description/.../ros2_controllers.yaml`](https://github.com/fiveages-sim/robot-descriptions-arx/blob/main/arx_lift2s_description/config/ros2_control/ros2_controllers.yaml).

(basic-joint-hold)=
### 3.4 Hold

`arms_controller_common::StateHold` keys. Fuller prose and enter/`run` behavior: [shared Hold](../../2-how_to/4-controllers/12-ros2_parameters.md#hold-statehold).

Uses `hold_first_check_position_threshold` and `hold_position_threshold` from `arms_controller_common::StateHold`. See the {ref}`Shared Hold parameter table <shared-state-hold>` and [shared Hold behavior](../../2-how_to/4-controllers/12-ros2_parameters.md#hold-statehold).


(adaptive-gripper-controller)=
## 4. Adaptive Gripper Controller

- Plugin: `adaptive_gripper_controller/AdaptiveGripperController` (gripper).
- Source docs: README [configuration parameters](https://github.com/fiveages-sim/arms_ros2_control/blob/e1b7a147effca2f29f7cced0b2942837b096c1ff/controller/adaptive_gripper_controller/README.md).
- Command channels: [Adaptive Gripper Controller](6-gripper_teleop_plugins.md).
- Open/close limits come from `/robot_description`.
- Uses the singular `joint` parameter.
- `update_rate` and ControllerInterface command/state lists are **Startup only** at load (without an `on_set_parameters` callback or re-read in `update()`).

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `joint` | string / `"gripper_joint"` | Controlled joint. **Startup only**. |
| `use_effort_interface` | bool / `true` | Bind effort state for force feedback. **Startup only**. |
| `force_threshold` | double / `0.1` | Effort magnitude that triggers feedback. **Startup only**. |
| `force_feedback_ratio` | double / `0.5` | After trigger: `0.0` stop here, `1.0` continue to original target. **Startup only**. |

(ocs2-arm-controller)=
## 5. OCS2 Arm Controller

- Plugin: `ocs2_arm_controller/Ocs2ArmController`.
- Shared parameters: [framework-common keys](../../2-how_to/4-controllers/12-ros2_parameters.md#framework-common-parameters), [shared Home](../../2-how_to/4-controllers/12-ros2_parameters.md#home-statehome) names, and [shared Hold](../../2-how_to/4-controllers/12-ros2_parameters.md#hold-statehold) keys.
- Source docs: README [#120](https://github.com/fiveages-sim/arms_ros2_control/blob/e1b7a147effca2f29f7cced0b2942837b096c1ff/controller/ocs2_arm_controller/README.md).
- FSM / launch: [OCS2 Arm Controller](2-ocs2_arm_controller.md).
- Public YAML: [`cr5_description/.../ros2_controllers.yaml`](https://github.com/fiveages-sim/robot-descriptions-dobot/blob/main/cr5_description/config/ros2_control/ros2_controllers.yaml).
- Optional dual-arm overlay in `robot_descriptions`: [`taku_description/.../ros2_controllers.yaml`](https://github.com/fiveages-sim/robot_descriptions/blob/feature/agilex/humanoid/Dyna/taku_description/config/ros2_control/ros2_controllers.yaml).

FSM and shared state behavior:

- README FSM is **HOME / HOLD / OCS2** (`3` = OCS2). Source also constructs `StateMoveJ` for canonical `/fsm_command` `4` (and IK MoveL when `lina_planning` is present).
- MoveJ uses the [Basic Joint → MoveJ](#basic-joint-movej) parameters. The declared defaults match Basic Joint except `movej_trajectory_blend_ratio`, which defaults to `0.2` here (`0.0` on Basic Joint).
- Both controllers declare `movej_interpolation_type` as `"linear"`; the Basic Joint README YAML example uses `"tanh"`.
- Waist keys, when `waist_lifting_enabled`, follow the Basic Joint waist table (only `waist_lifting_duration` is Runtime).

Parameter renames at this pin (replacing older README names):

- Use `rest_pos` (replaces `zero_pos`).
- Use `robot_name` (replaces `robot_pkg`).
- Use `default_gains` / `pd_gains` (replaces `force_gains`).

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `home_pos` | double[] | Legacy single Home if `home_1`… are absent. **Startup only**. |
| `rest_pos` | double[] | Extra Home slot when `home_1` is already set. **Startup only**. |
| `robot_name` | string / `"cr5"` | Selects `{robot_name}_description` and OCS2 files. **Startup only**. |
| `default_gains` | double[] | HOME / HOLD impedance `[kp, kd]` when MIX interfaces are present. **Startup only**. |
| `pd_gains` | double[] | OCS2-state impedance `[kp, kd]`. **Startup only**. |
| `base_frame` | string / `task.info` `baseFrame` | Model / reference base. **Startup only**; change tip → restart. |
| `left_ee_frame` | string / `task.info` `eeFrame` | Left tip (YAML may set `left_tcp`). **Startup only**. |
| `right_ee_frame` | string / `task.info` `eeFrame1` | Right tip. **Startup only**. |
| `movel_duration` | double / `2.0` (CR5 YAML `0.5`) | MoveL duration (s). **Runtime** (next interpolating / stamped command). |
| `movel_trajectory_duration` | double / `2.0` | MoveL trajectory duration. **Runtime**. |
| `movel_sample_interval` | double / `0.04` | Sample interval. **Runtime**. |
| `movel_max_linear_velocity` | double / `0.3` | Linear vel limit. **Runtime**. |
| `movel_max_linear_acceleration` | double / `1.0` | Linear acc limit. **Runtime**. |
| `movel_max_linear_jerk` | double / `2.0` | Linear jerk limit. **Runtime**. |
| `movel_max_angular_velocity` | double / `1.0` | Angular vel limit. **Runtime**. |
| `movel_max_angular_acceleration` | double / `2.0` | Angular acc limit. **Runtime**. |
| `movel_max_angular_jerk` | double / `4.0` | Angular jerk limit. **Runtime**. |
| `movel_auto_extend_duration` | bool / `true` | Extend MoveL duration when limits require it. **Runtime**. |

YAML frame overrides are injected in memory at Interface construction.

(ocs2-arm-hold)=
### 5.1 Hold

Uses `hold_first_check_position_threshold` and `hold_position_threshold` from `arms_controller_common::StateHold`. See the {ref}`Shared Hold parameter table <shared-state-hold>`. For MIX-mode HOLD impedance, configure `default_gains` in the table above.


(arms-target-manager)=
## 6. arms_target_manager

- Role: standalone **command node** (separate from ros2_control controllers).
- Source docs: README [#120](https://github.com/fiveages-sim/arms_ros2_control/blob/e1b7a147effca2f29f7cced0b2942837b096c1ff/command/arms_target_manager/README.md).
- Cartesian topics: [FSM and Topics](../../3-concepts/4-fsm_and_topics.md), [Adaptive Gripper Controller](6-gripper_teleop_plugins.md).
- YAML: package [`config/default.yaml`](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/config/default.yaml), or a robot `config/ocs2/target_manager.yaml`.

Parameter lifecycle:

- `declare_parameter` runs in `main` and passes values directly into constructors (without an `on_set_parameters` callback or later `get_parameter`). Every row below is **Startup only**.
- Controller frames (`base_frame`, `left_ee_frame`, `right_ee_frame`, WBC `body_frame`) belong to the **controller** node and are **Startup only** there.

| Parameter | Type / default | Meaning |
|-----------|---------|---------|
| `dual_arm_mode` | bool / launch or `task.info`; C++ `false` | Dual-arm markers. **Startup only**. |
| `control_base_frame` | string / launch or `task.info`; C++ `"world"` | Control base. **Startup only**. |
| `hand_controllers` | string[] / launch or `task.info`; C++ `[]` | Hand controller names. **Startup only**. |
| `marker_fixed_frame` | string / `"base_link"` | RViz marker fixed frame. **Startup only**. |
| `enable_movej_cartesian_markers` | bool / `true` if `lina_planning`, else `false`; `full_body.launch.py` sets `false` under WBC | MOVEJ arm markers → stamped IK MoveL. **Startup only**. |
| `enable_head_control` | bool / `false` | Legacy head RPY-to-joint marker (`/head_joint_controller/target_joint_position`). **Startup only**. |
| `enable_wbc_head_tracking_marker` | bool / `false` | WBC Head 6D marker; still needs FSM=OCS2 and `HEAD_TRACKING`. **Startup only**. |
| `linear_scale` | double / `0.1` | Full-stick linear twist (m/s). **Startup only**. |
| `angular_scale` | double / `0.25` | Full-stick angular twist (rad/s). **Startup only**. |
| `control_input_rate` | double / `50.0` | Typical `control_input` Hz (feel only). **Startup only**. |
| `vr_thumbstick_linear_scale` | double / `0.005` | VR stick linear step (m/step). **Startup only**. |
| `vr_thumbstick_angular_scale` | double / `0.05` | VR stick angular step (rad/step). **Startup only**. |
| `enable_vr` | bool / `false` in `default.yaml`; C++ declare `true` | Enable VR handler. Launch YAML overrides the C++ default. **Startup only**. |

(ocs2-wbc-controller)=
## 7. OCS2 WBC Controller

- Package: `ocs2_wbc_controller` runs from the `ros-jazzy-arms-ros2-control` deb.
- Public launch: `ros2 launch ocs2_arm_controller full_body.launch.py` — [OCS2 WBC Controller](3-ocs2_wbc.md).
- Extra frame `body_frame` is **Startup only** per the target-manager notes in #120.

Public YAML may still list an `ocs2_wbc_controller:` block (Lift 2S `home_3` / `home_4`; Taku). Treat those keys as machine overlays.

| Parameter | Type / default | Meaning |
|-----------|----------------|---------|
| `robot_name` | string / `"fiveages_w2"` | Robot description package name → `{robot_name}_description`. |
| `info_file_name` | string / `"fixed_base"` | OCS2 configuration file → `config/ocs2/<info_file_name>.info`. |
| `mpc_frequency` | integer / `0` | MPC solve frequency (Hz). |
| `home_pos` | double[] | HOME joint positions. |
| `rest_pos` | double[] | REST joint positions. |
| `fsm_default_humanoid_mode` | string / `""` | When non-empty, overrides the body / arms / base part of the default mode from the `.info` file. |
| `fsm_default_head_mode` | string / `""` | When non-empty, overrides the head mode of the default mode from the `.info` file. |
| `humanoid_mode_topic` | string / `"mode_command"` | Topic name for mode commands. |
| `body_pose_from_current_state` | bool / `true` | Read the body pose reference from the current state. |
| `head_frame` | string / `task.info` `model_information.headFrame` | Head 6D tracking frame. |
| `waist_lifting_enabled` | bool / `false` | Enable the waist topics and the `waist_lifting_pose` action. |

The controller also declares the [framework-common keys](../../2-how_to/4-controllers/12-ros2_parameters.md#framework-common-parameters) such as `joints` and `update_rate`.

## 8. Related

- [Configure ROS 2 controller parameters](../../2-how_to/4-controllers/12-ros2_parameters.md)
- [Hardware Interfaces](../hardware/0-index.md) — per-driver `<param>` tables
- [Basic Joint Controller](7-basic_joint_controller.md)
- [OCS2 Arm Controller](2-ocs2_arm_controller.md)
- [Adaptive Gripper Controller](6-gripper_teleop_plugins.md)
- [OCS2 WBC Controller](3-ocs2_wbc.md)
- [FSM and Topics](../../3-concepts/4-fsm_and_topics.md)
