# OCS2 WBC Controller

Whole-body MPC — **whole-body control** (`ocs2_wbc_controller`) — for wheeled dual-arm robots, using `ocs2_wheel_humanoid`.

- **Distribution**: `ocs2_wbc_controller` is installed with the standard `ros-jazzy-arms-ros2-control` GitHub Release package ([arms deb notes](https://github.com/fiveages-sim/arms_ros2_control/blob/main/README.deb.md)).
- **Source access**: Its source repository is private; access is only needed to modify the source.
- **Package scope**: The standard package excludes the `ros-jazzy-arms-ros2-control-full` variant and is distributed exclusively via GitHub Releases (absent from Ubuntu or ROS apt).
- **Deploy workspace installation**: Choose `d` for arms in `./init_repo.sh` (`open-deploy-ws` or `fa-deploy-ws`), or run `./scripts/install_core_debs.sh --only arms`.

## 1. Role

- **Unified whole-body control stack**: uses a single `ocs2_wbc_controller` to manage the arms, body, and head together.
- **Motion library**: `ocs2_wheel_humanoid` (see [ocs2-humanoid](4-ocs2_humanoid.md)).
- **Split-body alternative**: [OCS2 Arm Controller](2-ocs2_arm_controller.md) + [Basic Joint Controller](7-basic_joint_controller.md) via `split_body.launch.py`.

## 2. What it provides

- **Whole-body MPC**: one `ros2_control` plugin that coordinates dual-arm end-effector tracking, torso constraints, and base motion.
- **FSM**: HOLD, HOME, OCS2, and MOVEJ, switched with `/fsm_command` (`std_msgs/Int32`).
- **Runtime mode switching**: body, base, head, and arm modes through `/mode_command`, with feedback on `/ocs2_wbc_controller/current_state` and capability bits on `/ocs2_wbc_controller/wbc_capabilities`.
- **Mobile base**: on differential or omnidirectional bases, publishes the planned base velocity on `/cmd_vel`.
- **Waist in MOVEJ**: when `waist_lifting_enabled` is `true`, accepts waist targets such as `/ocs2_wbc_controller/waist_lifting_pose_relative` and `/ocs2_wbc_controller/waist_lifting_pose_absolute`, and the `waist_lifting_pose` action.
- **Joint trajectories**: `/ocs2_wbc_controller/target_joint_trajectory` and the `/ocs2_wbc_controller/joint_trajectory_with_para` service for MoveJ.

## 3. Launch (from `ocs2_arm_controller`)

Load this controller with:

:::{code-block} bash
ros2 launch ocs2_arm_controller full_body.launch.py robot:=<robot>
:::

- **Controller spawning**: `full_body.launch.py` (`launch_mode` `full_body`) spawns `ocs2_wbc_controller` when the robot’s `controller_manager` type is `ocs2_wbc_controller/Ocs2WbcController`.
- **Profile & end-effector arguments**: Declares `type` and `create_robot_profile_launch_arguments()` (`left_type` / `right_type`, `use_profile_eef`). For end-effector details, see [OCS2 Arm Controller](2-ocs2_arm_controller.md) and [robot_common_launch](../descriptions/2-common.md).
- **Planning URDF**: Uses the same xacro path (`planning_urdf_path`).

## 4. How to use

- **Launch**: `ros2 launch ocs2_arm_controller full_body.launch.py robot:=<robot>` (see [Launch](#3-launch-from-ocs2_arm_controller) above).
- **Switch the FSM**: publish `1` HOME, `2` HOLD, `3` OCS2, or `4` MOVEJ to `/fsm_command`.
- **Body and head targets**: `/body_target*` and `/head_target*` — see [FSM and Topics](../../3-concepts/4-fsm_and_topics.md).
- **Mode commands**: follow {ref}`how to switch modes <wbc-mode-command>` and check {ref}`current-state fields <wbc-current-state>`.
- **Python**: `ros2_robot_interface` methods such as `send_fsm_command`, `send_mode_command`, and `send_body_target*` — [ros2_robot_interface](../python_apps/1-ros2_robot_interface.md).

## 5. Tunable parameters

See [OCS2 WBC Controller parameters](8-ros2_parameters.md#7-ocs2-wbc-controller).

## 6. Public command surface

In whole-body control, use the following public interfaces to send targets, switch modes, and monitor state:

| Command / Topic | Type | Purpose | Details |
| :--- | :--- | :--- | :--- |
| `/body_target*`, `/head_target*` | — | Cartesian body and head target commands | [arms_target_manager](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/README.md) |
| `/mode_command` | `std_msgs/String` | Request whole-body mode changes | {ref}`how to switch modes <wbc-mode-command>` |
| `/ocs2_wbc_controller/current_state` | `WbcCurrentState` | Report current active modes and state feedback | {ref}`current-state fields and values <wbc-current-state>` |
| Shared actions / services | — | Shared action and service definitions across controllers | [`arms_ros2_control_msgs` README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_ros2_control_msgs/README.md) |

Complete topic tables are listed in [FSM and Topics](../../3-concepts/4-fsm_and_topics.md).

:::{admonition} Whole-body (WBC) availability
:class: warning

- **Required setup**: These interfaces are available after starting the robot's whole-body launch (`full_body.launch.py`) with `ocs2_wbc_controller` installed.
- **Robot-dependent capabilities**: Capability bits (`WbcCapability`) depend on the specific robot configuration.
:::

## 7. Related

- [Controller ROS 2 parameters](8-ros2_parameters.md#7-ocs2-wbc-controller) — WBC parameter table
- [OCS2 Arm Controller](2-ocs2_arm_controller.md) — split-body control / `split_body.launch.py`
- [Basic Joint Controller](7-basic_joint_controller.md)
- [ocs2-humanoid](4-ocs2_humanoid.md) — `ocs2_wheel_humanoid`
- [FSM and Topics](../../3-concepts/4-fsm_and_topics.md)
- [ros2_robot_interface](../python_apps/1-ros2_robot_interface.md)
- [Split body vs full body](../../3-concepts/7-split_vs_wbc.md)
