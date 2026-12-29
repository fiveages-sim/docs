# FSM and Topics

Finite-state machines in this stack live in [arms_ros2_control](https://github.com/fiveages-sim/arms_ros2_control). Shared primitives are in `libraries/arms_controller_common/` (`StateHome`, `StateHold`, `StateMoveJ`, `FSMCommandPublisher`). Cartesian EE topics are owned by [`arms_target_manager`](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/README.md) (`PoseBasedReferenceManager`).

```{admonition} Source of truth
:class: important

`/fsm_command` is **`std_msgs/Int32`**, not `String`, and not wheeled-arm strings such as `stand` / `walk` / `arm_teleop`.

`/fsm_state` is also **`std_msgs/Int32`** (latched) — [ros2_robot_interface API_REFERENCE](https://github.com/fiveages-sim/ros2_robot_interface/blob/main/API_REFERENCE.md) and the [panthera-ht README](https://github.com/fiveages-sim/open-deploy-ws/blob/panthera-ht/README.EN.md).

`/mode_command` is **`std_msgs/String`** on the WBC stack (`send_mode_command` in ros2_robot_interface: `BODY_TRACKING`, `ARMS_COUPLED`, `BASE_LOCK`, …). It is **not** an FSM String and not a stand-in for `/fsm_command`.

Cartesian EE goals are `/left_target`, `/left_target/stamped`, `/left_target/twist`, and `/left_target/relative` (and the right / dual counterparts), not a stack-wide `/target_pose`. Per-controller extras: the controller pages and package READMEs. Python mapping: [ros2_robot_interface](../4-reference/python_apps/1-ros2_robot_interface.md).
```

## `/fsm_command` (`std_msgs/Int32`)

`FSMCommandPublisher` publishes `std_msgs/Int32` on `/fsm_command`. Shared integers:

| Value | Constant / label | Role |
|-------|------------------|------|
| `1` | `FSM_HOME` / HOME | Move to a preset home configuration |
| `2` | `FSM_HOLD` / HOLD | Hold; safe stop. Typical return path from OCS2 / MOVEJ |
| `3` | `FSM_OCS2` / OCS2 | Arm / WBC MPC (Cartesian targets). On **standalone** `basic_joint_controller`, `3` is a **legacy MOVEJ alias** |
| `4` | `FSM_MOVEJ` / MOVEJ | Direct joint-position mode (canonical MOVEJ on mixed OCS2/WBC stacks) |
| `5` | `FSM_COMPLIANCE` | Compliance / FT force mode in ros2_robot_interface (`enter_compliance()`). Must go through HOLD |
| `100` | `switch_command_base` (default) | While already in HOME: cycle to the next `home_*` configuration ([basic_joint_controller](../4-reference/controllers/7-basic_joint_controller.md)) |
| `101`, `102`, … | `switch_command_base + 1 + index` | While in HOME: select configuration index `0`, `1`, … |

Exact transitions depend on the **running controller**:

| Controller | States | Commands |
|------------|--------|----------|
| [Basic Joint Controller](../4-reference/controllers/7-basic_joint_controller.md) | HOME / HOLD / MOVEJ | README: `1` HOME, `2` HOLD, `4` MOVEJ (canonical); `3` is a **legacy MOVEJ alias** when this controller is standalone, and means **OCS2** on mixed OCS2/WBC stacks |
| [OCS2 Arm Controller](../4-reference/controllers/2-ocs2_arm_controller.md) | HOME / OCS2 / HOLD | README integers: `1` HOME, `2` HOLD, `3` **OCS2**. Operators and `ros2_robot_interface` send them on **`/fsm_command`**. Starts in HOLD; OCS2 returns only to HOLD. Shared `FSMCommandPublisher` also defines `4` MOVEJ |
| [OCS2 WBC Controller](../4-reference/controllers/3-ocs2_wbc.md) | 全身 stack | Binary in `ros-jazzy-arms-ros2-control`. Extra states are in the source README. Public Python still uses the same `/fsm_command` integers plus `/mode_command` strings |

On mixed stacks, head / split-waist `basic_joint_controller` treats **`3` and `4` as MOVEJ**, while the arm / WBC controller treats **`3` as OCS2** and **`4` as MOVEJ**.

The [ocs2_arm_controller README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/controller/ocs2_arm_controller/README.md) still names `/control_input` for those 1/2/3 integers. That is **not** the stack-wide FSM topic. Joystick `control_input` (`arms_ros2_control_msgs/Inputs`) on `arms_target_manager` is a different message: it is scaled into `/left_target/twist` / `/right_target/twist`.

:::{code-block} bash
ros2 topic pub --once /fsm_command std_msgs/msg/Int32 "data: 2"   # HOLD
:::

Split vs whole-body launches (and the Lift2S `quick_start` **split body** / **full body** menu) are on [分体控制 vs 全身控制](7-split_vs_wbc.md). Teleop is a separate interface, not an extra FSM state — [Isomorphic Teleop](../2-how_to/5-teleoperation/7-isomorphic_teleop.md).

## Status and command topics

Names below are those the public [ros2_robot_interface](https://github.com/fiveages-sim/ros2_robot_interface) config and API_REFERENCE subscribe / publish, plus the public controller READMEs. `connect()` rewrites split vs WBC joint prefixes when both are present (WBC wins).

### State

| Topic | Type | Typical use |
|-------|------|-------------|
| `/joint_states` | `sensor_msgs/JointState` | All joints (arms, head, waist, grippers) |
| `/left_current_pose`, `/right_current_pose` | `geometry_msgs/PoseStamped` | Current EE pose (`frame_id` is **base**, or WBC wheeled world — not the EE link) |
| `/left_current_target`, `/right_current_target` | `geometry_msgs/PoseStamped` | Active Cartesian command echo; arrival checks (`check_arrival()`) |
| `/body_current_pose` | `geometry_msgs/PoseStamped` | WBC current body pose |
| `/body_current_target` | `geometry_msgs/PoseStamped` | WBC body command echo (`body_target_enabled`) |
| `/head_current_target` | `geometry_msgs/PoseStamped` | WBC Head 6D final-target echo; `arms_target_manager` subscribes only |
| `/ocs2_wbc_controller/wbc_capabilities` | `arms_ros2_control_msgs/WbcCapability` | Which WBC constraints this robot has configured |
| `/ocs2_wbc_controller/current_state` | `arms_ros2_control_msgs/WbcCurrentState` | WBC constraint snapshot; used to confirm `/mode_command` |

```bash
ros2 topic echo /joint_states
ros2 topic echo /left_current_pose
ros2 topic echo /left_current_target
```

### Cartesian arm targets (`arms_target_manager`)

Left arm; right arm is symmetric (`/right_target…`). From the [arms_target_manager README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/README.md) `PoseBasedReferenceManager` table.

Unstamped `/left_target` replaces the current EE goal with **one** pose (VR / high-rate teleop). Stamped `/left_target/stamped` runs TF into the controller frame and interpolates a **MoveL** sequence (vision pick / RViz absolute). Far unstamped jumps can jerk.

| Topic | Type | Typical use |
|-------|------|-------------|
| `/left_target`, `/right_target` | `geometry_msgs/Pose` | Immediate absolute pose in `base_frame` |
| `/left_target/stamped`, `/right_target/stamped` | `geometry_msgs/PoseStamped` | Absolute **MoveL**; non-base `frame_id` is TF’d to base |
| `/left_target/twist`, `/right_target/twist` | `geometry_msgs/Twist` | **Velocity stream** (m/s, rad/s) in base; latch + `dt` integrate. Joystick `control_input` is mapped here |
| `/left_target/relative`, `/right_target/relative` | `geometry_msgs/TwistStamped` | **One-shot relative** increment (m, rad) + MoveL; `header.frame_id` is the increment frame (base / EE / other TF) |
| `/dual_target/stamped` | `nav_msgs/Path` | Dual-arm; Path poses `[left, right]` (optional body as a third pose on WBC). MOVEJ dual send ignores a body pose if three are present |
| `/target_path` | `nav_msgs/Path` | Dual-arm waypoint path (Python API marks this topic deprecated in favor of the `execute_path` service) |

`relative` uses **TwistStamped**: `twist` is a displacement increment, not a velocity. Non-base `frame_id` rotates `linear` / `angular` into base before composing. `twist` stays a bare `Twist` (velocity, base only). `angular.{x,y,z}` is roll / pitch / yaw (`R' = RΔ(yaw)·RΔ(pitch)·RΔ(roll)·R`).

### Body targets (whole-body OCS2)

Publish to the `/body_target*` topics to control the torso in Cartesian space on the **whole-body / WBC** stack (`full_body.launch.py` with `body_target_enabled`).

| Topic | Type | Typical use |
|-------|------|-------------|
| `/body_target` | `geometry_msgs/Pose` | Immediate absolute body pose |
| `/body_target/stamped` | `geometry_msgs/PoseStamped` | Absolute body **MoveL** (RViz TRACKING) |
| `/body_target/relative` | `geometry_msgs/TwistStamped` | Apply a one-shot relative body increment with **MoveL** (`frame_id` = base / `body_frame`) |
| `/body_current_target` | `geometry_msgs/PoseStamped` | Read back the active body command (echo only) |

- **Python helpers**: `send_body_target*` and `send_body_relative` automatically publish `BODY_TRACKING` to `/mode_command` (skipped if already in `BODY_TRACKING`).
- **Combined dual-arm target**: On WBC, `/dual_target/stamped` can carry an optional **third** pose for the body. In `MOVEJ`, dual-arm sends ignore that third pose.
- **Split-body contrast**: **Split-body** (`split_body.launch.py`) does not use these Cartesian topics. Control the waist through [basic_joint_controller](../4-reference/controllers/7-basic_joint_controller.md) joint topics (such as `/body_joint_controller/target_joint_position`) instead.

:::{admonition} Whole-body (WBC) prerequisites
:class: warning

- **Controller package**: `/body_target*`, `/head_target*`, `/mode_command`, and `WbcCurrentState` (`/ocs2_wbc_controller/current_state`) require **`ocs2_wbc_controller`** (type `ocs2_wbc_controller/Ocs2WbcController`), available from the `ros-jazzy-arms-ros2-control` `.deb` package or a source checkout. Extra FSM states stay in the source README.
- **Whole-body launch**: Start the robot with `full_body.launch.py`. Default mock demos (`demo.launch.py`) and split-body launches (`split_body.launch.py`) do **not** provide WBC features.
- **Robot capabilities**: Active constraints depend on the robot's `WbcCapability` flags (mobile base, body relative, head 6D, midpoint gaze; see the [msgs README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_ros2_control_msgs/README.md)).
:::

:::{admonition} Robot-specific notes: Taku
:class: note

- **Public mock vs. WBC**: Public Taku mock runs `split_body.launch.py robot:=taku` (arm MPC + body/head `basic_joint_controller` + `adaptive_gripper_controller`), which is not WBC. Running `full_body.launch.py robot:=taku` requires `ocs2_wbc_controller` from `ros-jazzy-arms-ros2-control` or source; shipping `config/ocs2/fixed_base_tcp.info` in the public description package alone is not enough.
- **Default head behavior**: When WBC is installed, Taku whole-body defaults `headMode` to `HEAD_GAZE` (gaze frame `head_camera_mid_optical_frame`), and `target_manager.yaml` sets `enable_head_control: false` so the head follows OCS2 rather than a joint-space marker. Split-body still teleoperates the head via `head_joint_controller`. Head 6D tracking (`HEAD_TRACKING`) is available only when the controller reports `head_tracking_ee_enabled`.
- **Body-relative rest pose**: Taku rests around `x ≈ −0.21` (unlike Bot2 at `[0, 0.25]`).
:::

### Head 6D targets (whole-body OCS2)

Switch the WBC head mode to `HEAD_TRACKING` in **OCS2** and publish to `/head_target*` to command the head's 6D pose (XYZ + RPY).

| Topic | Type | Typical use |
|-------|------|-------------|
| `/head_target` | `geometry_msgs/Pose` | Stream continuous 6D head poses (final target) |
| `/head_target/stamped` | `geometry_msgs/PoseStamped` | Send a one-shot 6D head pose with trajectory interpolation |
| `/head_current_target` | `geometry_msgs/PoseStamped` | Read back the final head target (`arms_target_manager` subscribes to this echo only) |

- **RViz 6D marker**: `arms_target_manager` shows the 6D head marker only while the FSM is **OCS2** and `WbcCurrentState.head_state` is **`HEAD_TRACKING`** (valid `head_state` constants: `HEAD_DISABLED`, `HEAD_TRACKING`, `HEAD_GAZE`, `HEAD_FORWARD`). Leaving `HEAD_TRACKING`—including switching to `HEAD_GAZE` (midpoint gaze)—removes the marker.
- **Split-body and joint control**: `split_body` never activates this 6D marker. Command split-body head joints on `/head_joint_controller/target_joint_position` (or via Python `send_head_joint_positions`, which drives head joints rather than `/head_target`).

### MOVEJ + stamped → IK MoveL

`PoseBasedReferenceManager` is the sole holder of `left` / `right` / `dual_target/stamped` and the TF buffer. While FSM is **OCS2**, stamped writes the Cartesian reference buffer. While FSM is **not** OCS2, stamped is forwarded to `StateMoveJ.startLinearTrajectory` (lina **MoveL** + per-point IK), same semantics as `execute_linear`. Empty vel/acc/jerk fall back to controller `cartesian_defaults` (README defaults: `max_linear_velocity=0.25`, `ik_type=AUTO`, `time_mode=false`). Without [lina_planning](../4-reference/controllers/5-lina_planning.md) the MOVEJ side is a no-op.

This IK MoveL path is on **`ocs2_arm_controller`**. `ocs2_wbc_controller` MOVEJ is **joint-only** (no IK MoveL). `full_body.launch.py` sets `enable_movej_cartesian_markers:=false` on WBC, so MOVEJ arm markers stay hidden. Python `send_target_stamped` publishes the same stamped topic; keep FSM at MOVEJ (turn off pose auto-switch to OCS2) for the IK path. The RViz Joint panel MOVEJ path still publishes joint arrays only.

### MoveJ

| Topic | Type | Typical use |
|-------|------|-------------|
| `/ocs2_wbc_controller/target_joint_position/left` (and `/right`, `/body`, `/head`) | `std_msgs/Float64MultiArray` | 全身 / `full_body.launch.py` |
| `/ocs2_arm_controller/target_joint_position/left` (and `/right`) | `std_msgs/Float64MultiArray` | 分体 arms / `split_body.launch.py` |
| `/ocs2_arm_controller/target_joint_position` | `std_msgs/Float64MultiArray` | Single-arm OCS2 |
| `/body_joint_controller/target_joint_position` | `std_msgs/Float64MultiArray` | 分体 waist |
| `/head_joint_controller/target_joint_position` | `std_msgs/Float64MultiArray` | Head (`basic_joint_controller`) |
| `/{controller}/target_joint_trajectory` | `trajectory_msgs/JointTrajectory` | Multi-waypoint MoveJ. Split examples: `/body_joint_controller/…`, `/head_joint_controller/…`. WBC: `/ocs2_wbc_controller/target_joint_trajectory` |

### Gripper (`adaptive_gripper_controller`)

Three independent channels; each command takes effect immediately. From the [adaptive_gripper_controller README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/controller/adaptive_gripper_controller/README.md). Example names: controller `left_gripper_controller`, joint `left_gripper_joint`.

| Topic | Type | Typical use |
|-------|------|-------------|
| `/left_gripper_joint/position_command` | `std_msgs/Float64` | Direct stroke (rad or m). **No** force feedback. Clamped to URDF limits |
| `/left_gripper_controller/target_command` | `std_msgs/Int32` (`0`/`1`) | `0` close **with** force feedback; `1` open, no feedback |
| `/left_gripper_controller/target_percent` | `std_msgs/Float64` (`0.0`–`1.0`) | Linear blend closed↔open. Closing direction enables force feedback; opening does not |

Force feedback runs only on the switch / percent channels, when `use_effort_interface` is true, the motion is **closing**, and `|effort| > force_threshold`. Then the remaining stroke is scaled by `force_feedback_ratio` (`0.0` stop here, `1.0` continue to the original target). Direct `position_command` never uses that path.

### Hand (`basic_joint_controller`)

Requires `target_command_enabled` and MOVEJ. Open/close poses are Home configurations.

| Topic | Type | Typical use |
|-------|------|-------------|
| `/{hand_controller}/target_command` | `std_msgs/Int32` (`0`/`1`) | `0` close pose, `1` open pose |
| `/{hand_controller}/target_percent` | `std_msgs/Float64` (`0.0`–`1.0`) | Per-joint blend between those two Home configs |

Open/close and the percent blend are these two topics. A hand node that mirrors the operator, pauses with an arm, or follows the VR gripper’s percent vs open/close flag reads that from `teleop/mode_state` (`TeleopModeState`) in the same robot namespace. The change event is `teleop/controller_state`. {ref}`teleop-mode-status`.

### Waist (`basic_joint_controller`)

Requires `waist_lifting_enabled` and MOVEJ. README topics are namespaced to the controller (often `/body_joint_controller/…` on 分体). [API_REFERENCE](https://github.com/fiveages-sim/ros2_robot_interface/blob/main/API_REFERENCE.md) maps the same names under `/ocs2_wbc_controller/…` on 全身.

| Topic | Type | Typical use |
|-------|------|-------------|
| `/{controller}/waist_lifting` | `std_msgs/Float64` | Height delta (m) from the current pose |
| `/{controller}/waist_lifting_pose_relative` | `std_msgs/Float64MultiArray` | Local `[dx, dz, dphi]` (no world/ground TF) |
| `/{controller}/waist_lifting_pose_absolute` | `std_msgs/Float64MultiArray` | Absolute `[x, z, phi]` (TF frames configurable) |
| `/{controller}/waist_lifting_command` | `std_msgs/Float64` | Lifting velocity factor `[-1, 1]` |
| `/{controller}/waist_turning_command` | `std_msgs/Float64` | Turning velocity factor `[-1, 1]` |

Waist absolute-pose defaults match **FiveAges W2** (`base_footprint` / `body_base`). README example for **ARX Lift / Lift 2S**: `waist_lifting_type: single_joint` with `base_link` / `lift_link`. Height-only commands (`waist_lifting`, `waist_lifting_command`, `target_joint_position`) do **not** use those frames.

Python method names for every row that API_REFERENCE documents: [ros2_robot_interface](../4-reference/python_apps/1-ros2_robot_interface.md).

:::{admonition} Lift 2S vendor `/body_control`
:class: note

ARX Lift 2S vendor chassis/lift (`/body_control`) is a **different** stack from these OCS2 / `basic_joint_controller` topics. `ros2_robot_interface` uses the body joint topics in the MoveJ table, not that vendor command.
:::

(vr-published-topics)=
## Teleop pose stream

The shared end-effector poses, the headset pose, sticks, and triggers are on {ref}`Teleop topics and data <teleop-pose-stream>`. The headset, the exoskeleton, and Vive Tracker publish the poses. The foot pedal sends the same event codes on `teleop/controller_state`.

## Topic vs Action vs Service

Same motion can exist as a **topic** (fire-and-forget), an **action** (goal, progress feedback, result), and sometimes a **service** (one-shot RPC). Definitions: [`arms_ros2_control_msgs` README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_ros2_control_msgs/README.md). Which names a controller actually advertises is on that controller; the tables below list the types in that README.

| Kind | Behaviour | Example |
|------|-----------|---------|
| Topic | Publish and continue; no result | `/left_target/stamped`, `/{controller}/target_joint_trajectory` |
| Action | Send a goal; wait for result (and optional `progress`) | `ExecuteLinear`, `JointTrajectory`, `WaistLiftingPose` |
| Service | One request / response | `ExecutePath`, `KinematicsService` |

Python wrappers: [ros2_robot_interface](../4-reference/python_apps/1-ros2_robot_interface.md). Several srv types in the msgs README have **no** Python method.

(wbc-mode-command)=
## Switch whole-body modes (`/mode_command`)

Publish mode strings (`std_msgs/String`) to `/mode_command` to switch tasks and constraints on the **whole-body / WBC** stack (`ocs2_wbc_controller`). Read `/ocs2_wbc_controller/current_state` to confirm mode changes, and use `/fsm_command` (`std_msgs/msg/Int32`) to switch the main FSM. Default mock demos and split-body launches do not run `ocs2_wbc_controller`.

Follow this sequence to switch modes (adjust topic prefixes if the controller runs in a namespace):

1. **Check supported capabilities**: Inspect `/ocs2_wbc_controller/wbc_capabilities`. If a mode's `WbcCapability` bit is `false`, the controller ignores the command. These bits come from the robot's OCS2 task `.info` file (for example `headMidpointGaze`, `headTrackingEE`, `headCoupling`, and `homeJointReference`).

   ```bash
   ros2 topic echo /ocs2_wbc_controller/wbc_capabilities
   ```

2. **Enter OCS2 and request the mode**: Switch the FSM to **OCS2** (`3`) if needed, publish a command string from the tables below, and verify the matching field on `/ocs2_wbc_controller/current_state`:

   ```bash
   ros2 topic pub --once /fsm_command std_msgs/msg/Int32 "data: 3"
   ros2 topic pub --once /mode_command std_msgs/msg/String "data: 'BODY_TRACKING'"
   ros2 topic echo /ocs2_wbc_controller/current_state
   ```

   You can also publish `/mode_command` while in **HOLD** or **MOVEJ**; entering **OCS2** keeps the mode you pre-selected. Leaving **OCS2** or activating the controller restores the default mode.

3. **Switch modes from Python (optional)**: Call `send_mode_command(...)`, then verify with `wait_until_mode_commands_applied(...)`. When changing multiple modes, publish all commands first and wait once on the combined list instead of waiting after each call. (The RViz OCS2 panel publishes the same strings when capabilities are enabled.)

   ```python
   interface.send_fsm_command(3)  # OCS2
   interface.send_mode_command("BODY_TRACKING")
   interface.send_mode_command("BASE_LOCK")
   ok = interface.wait_until_mode_commands_applied(
       ["BODY_TRACKING", "BASE_LOCK"],
       timeout=5.0,
   )
   ```

A change in `current_state` confirms that the mode is selected or the task is active—not that the robot has reached its target pose. See the worked [mode-command check example](https://github.com/fiveages-sim/ros2_robot_interface/blob/main/examples/test/01_mode_and_fsm/check_mode_commands.py) and the `MODE_COMMAND_TO_WBC_EXPECT` mapping in the [interface source](https://github.com/fiveages-sim/ros2_robot_interface/blob/main/ros2_robot_interface/ros_interface.py).

### Body

| `/mode_command` | Feedback when accepted | Capability |
|-----------------|------------------------|------------|
| `BODY_FREE` | `body_state` = `0` (`BODY_FREE`) | — |
| `BODY_RELATIVE` | `body_state` = `1` (`BODY_VERTICAL`) | `has_body_relative_constraint`. `BODY_VERTICAL` is a backward-compatible alias. |
| `BODY_TRACKING` | `body_state` = `2` (`BODY_TRACKING`) | `body_tracking_ee_enabled` |
| `BODY_LOCK` | `body_state` = `3` (`BODY_LOCKED`) | `has_waist_lock` |
| `BODY_CUSTOM_LOCK` | `body_state` = `5` (`BODY_CUSTOM_LOCKED`) | `has_custom_joint_lock` |

### Base

| `/mode_command` | Feedback when accepted | Capability |
|-----------------|------------------------|------------|
| `BASE_LOCK` | `base_state` = `0` (`BASE_LOCKED`) | `has_mobile_base` |
| `BASE_UNLOCK` | `base_state` = `1` (`BASE_UNLOCKED`) | `has_mobile_base` |

### Head

Head modes are mutually exclusive and independent of the body mode. `head_midpoint_gaze_active` turns `true` while `HEAD_GAZE` is active; send `HEAD_DISABLE` to stop gaze.

| `/mode_command` | Feedback when accepted | Capability |
|-----------------|------------------------|------------|
| `HEAD_DISABLE` | `head_state` = `0` (`HEAD_DISABLED`); `head_midpoint_gaze_active` = `false` | — |
| `HEAD_TRACKING` | `head_state` = `1` (`HEAD_TRACKING`) | `head_tracking_ee_enabled` (`headTrackingEE` section). Publish a target on `/head_target` or `/head_target/stamped` afterward, or the head will not move. |
| `HEAD_GAZE` | `head_state` = `2` (`HEAD_GAZE`); `head_midpoint_gaze_active` = `true` | `head_midpoint_gaze_enabled` (top-level `headMidpointGaze` section: `activate`, `cameraFrame`, and camera parameters). Indicates an active task, not target alignment or reachability. |
| `HEAD_FORWARD` | `head_state` = `3` (`HEAD_FORWARD`) | `has_head_coupling` (`headCoupling` section). `body_state` still reports your selected body mode, while the former lock-head constraints temporarily override it. Leaving `HEAD_FORWARD` restores that body mode. |

### Arms

Enable or disable individual arms only while the arms are independent; `LEFT_ARM_*` and `RIGHT_ARM_*` are ignored when coupled. `ARMS_COUPLED` requires both arms to be enabled.

| `/mode_command` | Feedback when accepted | Capability |
|-----------------|------------------------|------------|
| `ARMS_INDEPENDENT` | `bimanual_state` = `0` (`BIMANUAL_INDEPENDENT`) | — |
| `ARMS_COUPLED` | `bimanual_state` = `1` (`BIMANUAL_COUPLED`) | `has_bimanual_coupling`, with both arms enabled |
| `LEFT_ARM_ENABLE` / `LEFT_ARM_DISABLE` | `left_arm_state` = `1` (`ARM_ENABLED`) or `0` (`ARM_DISABLED`) | Arms must be independent |
| `RIGHT_ARM_ENABLE` / `RIGHT_ARM_DISABLE` | `right_arm_state` = `1` (`ARM_ENABLED`) or `0` (`ARM_DISABLED`) | Arms must be independent |

### HOME joint reference

| `/mode_command` | Feedback when accepted |
|---|---|
| `HOME_JOINT_ON` | `home_joint_reference_enabled` = `true` |
| `HOME_JOINT_OFF` | `home_joint_reference_enabled` = `false` |

- **Constraint switch**: `HOME_JOINT_ON` and `HOME_JOINT_OFF` toggle the HOME joint-reference constraint (not the FSM `HOME` state). Confirm changes on `home_joint_reference_enabled`. You can toggle it in **HOLD**, **MOVEJ**, or **OCS2**, though entering **OCS2** first is standard.
- **Capability and limits**: Requires `has_home_joint_reference` (`homeJointReference` section); if `false`, the controller ignores the command. If `HOME_JOINT_ON` is rejected (for example, when the current home reference lies outside URDF joint limits), `home_joint_reference_enabled` stays `false`.
- **Body presets**: The controller also accepts `PRESET:HM_*` strings, which set body, arms, and base modes together while leaving the head mode unchanged. Verify preset results on `current_state` (the Python helpers cover the individual mode strings in the tables above).

(wbc-current-state)=
## Read the current WBC modes (`current_state`)

Subscribe to `/ocs2_wbc_controller/current_state` (`arms_ros2_control_msgs/msg/WbcCurrentState`) to monitor active WBC modes and constraints. These fields are separate from `/fsm_state` and do not report joint positions or motion completion.

With the whole-body controller running and the workspace sourced, inspect the live topic and message definition (adjusting for namespaces if needed):

```bash
ros2 topic echo /ocs2_wbc_controller/current_state
ros2 interface show arms_ros2_control_msgs/msg/WbcCurrentState
```

The table below matches the current [`WbcCurrentState.msg` definition](https://github.com/fiveages-sim/arms_ros2_control/blob/main/command/arms_ros2_control_msgs/msg/WbcCurrentState.msg) and [message package README](https://github.com/fiveages-sim/arms_ros2_control/blob/main/command/arms_ros2_control_msgs/README.md):

| Field | Type | Values and meaning |
|---|---|---|
| `base_state` | `uint8` | Base mode: `0` = `BASE_LOCKED` (locked); `1` = `BASE_UNLOCKED` (unlocked). |
| `body_state` | `uint8` | Selected body mode: `0` = `BODY_FREE` (free); `1` = `BODY_VERTICAL` (vertical); `2` = `BODY_TRACKING` (tracking); `3` = `BODY_LOCKED` (locked); `5` = `BODY_CUSTOM_LOCKED` (custom joint lock). Value `4` (former lock-head) is no longer published. |
| `bimanual_state` | `uint8` | Arm coordination: `0` = `BIMANUAL_INDEPENDENT` (independent); `1` = `BIMANUAL_COUPLED` (coupled). |
| `left_arm_state` | `uint8` | Left arm in WBC: `0` = `ARM_DISABLED` (disabled); `1` = `ARM_ENABLED` (enabled). |
| `right_arm_state` | `uint8` | Right arm in WBC: `0` = `ARM_DISABLED` (disabled); `1` = `ARM_ENABLED` (enabled). |
| `home_joint_reference_enabled` | `bool` | HOME joint-reference constraint switch: `true` = on; `false` = off (does not indicate FSM `HOME`). |
| `head_state` | `uint8` | Head mode: `0` = `HEAD_DISABLED` (disabled); `1` = `HEAD_TRACKING` (6D pose tracking); `2` = `HEAD_GAZE` (gaze at the midpoint between the two end effectors); `3` = `HEAD_FORWARD` (former lock-head head/waist coupling and waist constraints). |
| `head_midpoint_gaze_active` | `bool` | Midpoint-gaze task status: `true` only while `HEAD_GAZE` is active, regardless of `body_state`. Does not guarantee target alignment or reachability. |

### Interpret the feedback

- **Read `head_state` and `body_state` together**: In `HEAD_FORWARD`, `body_state` continues to report your selected body mode while the former lock-head constraints temporarily override it. Leaving `HEAD_FORWARD` restores that body selection.
- **Capability vs. active state**: `WbcCapability` tells you whether a feature is configured, whereas `WbcCurrentState` tells you whether it is active right now (for example, `head_midpoint_gaze_enabled` vs. `head_midpoint_gaze_active`, and `has_home_joint_reference` vs. `home_joint_reference_enabled`).
- **Verify command acceptance**: Always check `current_state` after publishing `/mode_command` instead of assuming a request took effect. Keep in mind that `base_state: 0` reports a locked base, and `head_state: 2` with `head_midpoint_gaze_active: true` reports an active gaze task—not that the head has finished aligning.
- **Message version mismatches**: If your installed message differs from this table, check the `arms_ros2_control_msgs` version. After upgrading messages, rebuild dependent source packages, source the updated workspace, and restart all publishers and subscribers.

## Actions

From the msgs README. Default **arm** action names on `ROS2RobotInterfaceConfig` point at `ocs2_arm_controller`; override the config if the controller has a namespace. Waist action name is auto-detected (`/ocs2_wbc_controller/waist_lifting_pose` or `/body_joint_controller/waist_lifting_pose`).

| Name | Type | Typical path | Role |
|------|------|--------------|------|
| `ExecuteLinear` | action | `/ocs2_arm_controller/execute_linear` | Parameterized MoveL (`LinearMessage` goal) |
| `MovecUseIK` | action | `/ocs2_arm_controller/execute_circle_use_ik` | MoveC (`CircleMessage`; three-point or parametric) |
| `JointTrajectory` | action | `/ocs2_arm_controller/joint_trajectory_with_para` | Parameterized MoveJ (`JointWaypoint[]`) |
| `WaistLiftingPose` | action | `…/waist_lifting_pose` | Waist pose; goal `MODE_ABSOLUTE=0` / `MODE_RELATIVE=1` |

Python: `execute_movel_action`, `execute_movec_action_three_point` / `execute_movec_action_parametric`, `execute_joint_trajectory_action` / `execute_dual_arm_movej_action`, `execute_waist_lifting_pose_absolute_action` / `execute_waist_lifting_pose_relative_action`. These block until a result or timeout. The matching topics (`*/stamped`, `target_joint_trajectory`, `waist_lifting_pose_*`) have **no** result.

`execute_movel_action` with `auto_switch_fsm=True` switches FSM to **MOVEJ**. Unstamped / stamped **topics** switch to **OCS2**.

## Services

From the msgs README. Service is a single request/response; action adds progress. Names a running controller advertises win.

| Name | Type | Role |
|------|------|------|
| `ExecuteLinear` | srv | Same `LinearMessage` as the action, without progress |
| `ExecuteCircle` | srv | `CircleMessage` |
| `MovecUseIK` | srv | `CircleMessage` (action of the same name has duration + progress) |
| `JointTrajectory` | srv | `joint_names` + `JointWaypoint[]` |
| `ExecutePath` | srv | Left/right `nav_msgs/Path` + `trajectory_duration` |
| `CartesianPath` | srv | Left/right `Path` + `duration` |
| `KinematicsService` | srv | FK / IK (`operation_type` `"fk"` / `"ik"`) |

Python wraps **`ExecutePath`** as `execute_path` / `execute_left_path` / `execute_right_path` (service name `execute_path`). The other srv types in that README have no `ros2_robot_interface` method — call them with ROS 2 clients if the controller advertises them.

## Related

- [VR Teleoperation](../2-how_to/5-teleoperation/6-vr_teleop.md)
- [Teleop topics and data](../4-reference/teleop/8-topics_and_data.md)
- [vr_pose_publisher](../4-reference/teleop/1-vr_pose_publisher.md)
- [Use Basic Joint Controller](../2-how_to/4-controllers/11-basic_joint.md)
- [basic_joint_controller](../4-reference/controllers/7-basic_joint_controller.md)
- [ocs2_arm_controller](../4-reference/controllers/2-ocs2_arm_controller.md)
- [ocs2-wbc-controller](../4-reference/controllers/3-ocs2_wbc.md)
- [Adaptive Gripper Controller](../4-reference/controllers/6-gripper_teleop_plugins.md)
- [Controllers reference](../4-reference/controllers/0-index.md)
- [ros2_robot_interface](../4-reference/python_apps/1-ros2_robot_interface.md)
- [arms_target_manager README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_target_manager/README.md)
- [arms_ros2_control_msgs README](https://github.com/fiveages-sim/arms_ros2_control/blob/9a1da3ba3747b3042866422c2269c1d49bb02f48/command/arms_ros2_control_msgs/README.md) — msg / srv / action types
