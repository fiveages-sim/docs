# Adaptive Gripper Controller

Gripper controller (`adaptive_gripper_controller`) and related teleop command nodes.

**Repository:** [fiveages-sim/arms_ros2_control](https://github.com/fiveages-sim/arms_ros2_control)

## 1. adaptive_gripper_controller

- **Overview:** Listed in the [arms_ros2_control README](https://github.com/fiveages-sim/arms_ros2_control/blob/main/README.md).
- **Launch configuration:** Attach a gripper at launch with `type` / `left_type` / `right_type` (and optional `robot_profile` / `use_profile_eef`) from [robot_common_launch](../descriptions/2-common.md); see [End-effectors on OCS2 Arm Controller](2-ocs2_arm_controller.md).
- **Upstream pin:** [`9a1da3ba`](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/controller/adaptive_gripper_controller/README.md). To refresh the pin and recompute `:start-line:` / `:end-line:`, see [Documentation Build](../../5-developer/2-docs_build.md#vendored-upstream-readme).

### 1.1 Three command channels

- Each channel takes effect immediately.
- Joint limits and open/close positions come from `/robot_description` (the closer URDF limit to the initial position is closed).
- Example names: controller `left_gripper_controller`, joint `left_gripper_joint`.

| Topic | Type | Force feedback | Typical use |
|-------|------|----------------|-------------|
| `/left_gripper_joint/position_command` | `std_msgs/Float64` | Off | Direct stroke (rad or m), clamped to URDF limits |
| `/left_gripper_controller/target_command` | `std_msgs/Int32` | On when closing (`0`) | `0` fully closed; `1` fully open (no feedback) |
| `/left_gripper_controller/target_percent` | `std_msgs/Float64` (`0.0`–`1.0`) | Auto: on while closing, off while opening | Linear blend closed↔open |

The README topic summary (Chinese source, same commit):

```{include} ../../_vendored/arms_ros2_control/adaptive_gripper_controller/README.md
:start-line: 170
:end-line: 181
```

### 1.2 Force feedback

Applies only when all of these hold (README):

- The command used the switch (`target_command`) or percent (`target_percent`) channel
- `use_effort_interface: true` and the hardware effort interface is bound
- Motion is in the **closing** direction
- Feedback has not fired yet for the current command (a new command resets the flag)

Behavior when active:

- **Trigger**: `|current_effort| > force_threshold`.
- **New target**: current + (original − current) × `force_feedback_ratio`. `0.0` stops here; `1.0` continues to the original target; default `0.5`.

YAML keys in the README (see [Controller ROS 2 parameters](8-ros2_parameters.md) for startup vs runtime behavior):

- `joint`
- `use_effort_interface` (default `true`)
- `force_threshold` (default `0.1`)
- `force_feedback_ratio` (default `0.5`)

Python ([ros2_robot_interface](../python_apps/1-ros2_robot_interface.md)):

- `left_gripper_handler.send_joint_positions`: direct stroke (force feedback off)
- `send_target_command`: `0` / `1`
- `send_position_percent`: `0`–`1`
- On a dexterous hand, the same `target_command` / `target_percent` names go to the [Basic Joint Controller](7-basic_joint_controller.md) Home-config blend.

## 2. Teleop command nodes

Teleop and target management run as standalone ROS 2 nodes in `command/` (`arms_target_manager`, `arms_teleop`, …). Demo launch starts `arms_target_manager` when `enable_arms_target_manager` is `true`.

`arms_target_manager` details:

- **Topics:** Owns `/left_target` / `/stamped` / `/twist` / `/relative` (and right / dual / WBC body-head). See the tables in [FSM and Topics](../../3-concepts/4-fsm_and_topics.md).
- **WBC topics:** Body/head Cartesian topics are available with `ocs2_wbc_controller` and the full body launch/config.
- **README:** [arms_target_manager](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/README.md).

## 3. Related

- [Controller ROS 2 parameters](8-ros2_parameters.md) — gripper keys and `arms_target_manager` node params
- [OCS2 Arm Controller](2-ocs2_arm_controller.md)
- [Basic Joint Controller](7-basic_joint_controller.md)
- [ros2_control here](../../3-concepts/1-ros2_control_here.md)
- [FSM and Topics](../../3-concepts/4-fsm_and_topics.md)
- [ros2_robot_interface](../python_apps/1-ros2_robot_interface.md)
