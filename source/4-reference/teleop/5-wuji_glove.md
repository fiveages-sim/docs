# wuji_glove_teleop

Wuji glove teleoperation. Arm poses from Vive trackers come from the separate [vive_tracker_teleop](6-vive_tracker.md) package.

```{admonition} Access Required
:class: warning

This package requires private repository access.
```

**Repository:** wuji_glove_teleop (private)

## 1. Purpose

Maps Wuji glove skeletons to dexterous-hand joint commands:
- Glove skeleton input for one or both hands
- Retargeting to the selected hand model
- Gating by FSM state and teleop events

Supported hand models (`hand_model`):

| `hand_model` | DOF |
|--------------|-----|
| `wuji_hand2` | 20 |
| `linkerhand_o6` / `o6` | 6 |
| `linkerhand_l6` / `l6` | 6 |
| `linkerhand_o7` / `o7` | 7 |

## 2. Components

| Component | Purpose |
|-----------|---------|
| `glove_adapter` | Reads the glove and publishes the hand skeleton |
| `hand_command_sink` | Retargets the skeleton and publishes hand joint commands |

## 3. Usage

Start the dexterous-hand controllers first, then the gloves:

```bash
./quick_start.sh launch glove_only   # one glove
./quick_start.sh launch dual_glove   # both gloves
```

Both entries start `wuji_glove_teleop_bringup` `teleop.launch.py`.

## 4. Topics

| Topic | Type | Direction | Description |
|-------|------|-----------|-------------|
| `/wuji_glove/{side}/hand_skeleton` | `wuji_glove_msgs/msg/HandSkeleton` | Published by `glove_adapter` | Glove skeleton for `left` or `right` |
| `/{side}_hand_controller/target_joint_position` | `std_msgs/msg/Float64MultiArray` | Published by `hand_command_sink` | Hand joint commands (`hand_command_topic`) |
| `/teleop/controller_state` | `std_msgs/msg/Int32` | Subscribed | Teleop event codes. Event `7` toggles mirror |
| `/teleop/mirror_mode` | `std_msgs/msg/Bool` | Subscribed | Mirror on or off |
| `/teleop/{side}/hand_enable` | `std_msgs/msg/Bool` | Subscribed | Debug enable for that hand |
| `/fsm_state` | `std_msgs/msg/Int32` | Subscribed | FSM state. Fingers publish in OCS2 (`3`) and MoveJ (`4`) |

When mirror is on, `hand_command_sink` publishes to the other side's command topic.

## 5. Configuration

Device and calibration settings are in `teleop_devices.yaml`:
- Gloves are found by scanning and matched by left/right side.
- Set the calibration user via `sdk_user_name` or `sdk_user_id`; `sdk_user_id` takes priority when both are set.

## 6. Related

- [wuji-ros2-control](7-wuji_hand_hi.md)
- [Vive Tracker](6-vive_tracker.md)
- {ref}`Teleop topics and data <teleop-topics-and-data>`
