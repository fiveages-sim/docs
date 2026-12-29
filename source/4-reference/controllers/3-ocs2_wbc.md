# OCS2 WBC Controller

Whole-body MPC — **whole-body control** (`ocs2_wbc_controller`) — for wheeled dual-arm robots, using `ocs2_wheel_humanoid`.

```{admonition} Run from deb, or clone the source to edit
:class: note

- **Run directly (deb)**: Install `ocs2_wbc_controller` without opening the private repository via the GitHub Release package `ros-jazzy-arms-ros2-control`, which ships together with `ocs2_humanoid` and `lina_planning` ([arms deb notes](https://github.com/fiveages-sim/arms_ros2_control/blob/main/README.deb.md)). In `open-deploy-ws` or `fa-deploy-ws`, choose `d` for arms in `./init_repo.sh`, or run `./scripts/install_core_debs.sh --only arms`.
- **Read or edit source**: Clone the private repository [ocs2-wbc-controller](https://github.com/fiveages-sim/ocs2-wbc-controller) under `controller/ocs2_wbc_controller` in [arms_ros2_control](https://github.com/fiveages-sim/arms_ros2_control). Additional topics and FSM values are documented in that repository's README.
- **Package notes**: The install script installs the standard package, not `ros-jazzy-arms-ros2-control-full`. The package is not on Ubuntu or ROS apt. The public loader is `full_body.launch.py`.
```

## Role

- Unified **whole-body control** stack: a single `ocs2_wbc_controller` instead of arm MPC plus separate body/head joint controllers.
- Motion library: `ocs2_wheel_humanoid` (see [ocs2-humanoid](4-ocs2_humanoid.md)).

Contrast with **split-body control**: [OCS2 Arm Controller](2-ocs2_arm_controller.md) + [Basic Joint Controller](7-basic_joint_controller.md) via `split_body.launch.py`.

## Launch (from `ocs2_arm_controller`)

There is no public README listing a `ros2 launch ocs2_wbc_controller …` entry point. The in-tree path that loads this controller is:

:::{code-block} bash
ros2 launch ocs2_arm_controller full_body.launch.py robot:=<robot>
:::

- **Controller spawning**: `full_body.launch.py` (`launch_mode` `full_body`) spawns `ocs2_wbc_controller` when the robot’s `controller_manager` type is `ocs2_wbc_controller/Ocs2WbcController`. (For split-body control, use `split_body.launch.py` instead.)
- **Profile & end-effector arguments**: Declares `type` and `create_robot_profile_launch_arguments()` (`left_type` / `right_type`, `use_profile_eef`). For end-effector details, see [OCS2 Arm Controller](2-ocs2_arm_controller.md) and [robot_common_launch](../descriptions/2-common.md).
- **Planning URDF**: Uses the same xacro path (`planning_urdf_path`); static `urdf/{robot}_{robot_type}.urdf` lookup was removed.

## Public command surface

In whole-body control, use the following public interfaces to send targets, switch modes, and monitor state:

| Command / Topic | Type | Purpose | Details |
| :--- | :--- | :--- | :--- |
| `/body_target*`, `/head_target*` | — | Cartesian body and head target commands | [arms_target_manager](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/README.md) |
| `/mode_command` | `std_msgs/String` | Request whole-body mode changes | {ref}`how to switch modes <wbc-mode-command>` |
| `/ocs2_wbc_controller/current_state` | `WbcCurrentState` | Report current active modes and state feedback | {ref}`current-state fields and values <wbc-current-state>` |
| Shared actions / services | — | Shared action and service definitions across controllers | [`arms_ros2_control_msgs` README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_ros2_control_msgs/README.md) |

Complete topic tables are listed in [FSM and Topics](../../3-concepts/4-fsm_and_topics.md). Additional controller-specific FSM states are documented in the private `ocs2-wbc-controller` package README.

:::{admonition} Whole-body (WBC) availability
:class: warning

- **Required setup**: These interfaces are only active when `ocs2_wbc_controller` is installed and launched with the robot's whole-body launch and config (`full_body.launch.py`).
- **Not started in demo or split-body modes**: `demo.launch.py` and split-body control (`split_body.launch.py`) do not start these topics.
- **Robot-dependent capabilities**: Capability bits (`WbcCapability`) depend on the specific robot configuration.
:::

:::{admonition} Taku robot notes (whole-body vs. split-body)
:class: note

- **Split-body mock**: Public Taku mock uses `split_body.launch.py robot:=taku` (arm MPC, body and head basic controllers, and grippers).
- **Whole-body requirements**: Running `full_body.launch.py robot:=taku` requires `ocs2_wbc_controller` from the `ros-jazzy-arms-ros2-control` deb or a source checkout; shipping `config/ocs2/fixed_base_tcp.info` alone is not enough.
- **Head modes**: With that config and the controller installed, Taku full-body default `headMode` is `HEAD_GAZE` (gaze on `head_camera_mid_optical_frame`), and `target_manager.yaml` sets `enable_head_control: false`. Head 6D tracking (`HEAD_TRACKING`) is available when `head_tracking_ee_enabled` is true.
- **Rest position**: Taku’s body-relative rest is around x≈−0.21, not Bot2 `[0, 0.25]`.
:::

## Related

- [Controller ROS 2 parameters](8-ros2_parameters.md) — public overlay keys; full parameter list is in the private package README
- [OCS2 Arm Controller](2-ocs2_arm_controller.md) — split-body control / `split_body.launch.py`
- [Basic Joint Controller](7-basic_joint_controller.md)
- [ocs2-humanoid](4-ocs2_humanoid.md) — `ocs2_wheel_humanoid`
- [FSM and Topics](../../3-concepts/4-fsm_and_topics.md)
- [ros2_robot_interface](../python_apps/1-ros2_robot_interface.md)
- [分体控制 vs 全身控制](../../3-concepts/7-split_vs_wbc.md)
