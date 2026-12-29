# DexCap System

DexCap V4 exoskeleton and glove teleoperation system.

```{admonition} Access Required
:class: warning

DexCap components require private repository access.
```

## Components

| Component | Repository | Purpose |
|-----------|------------|---------|
| dexcap-ros2-control | Private | V4 exoskeleton and glove driver |
| dexcap_teleop_ws | Private | Deployment workspace (includes `dexcap_teleop`) |
| teleop-joint-mapper | Private | Joint mapping |

## dexcap-ros2-control

### Purpose

ROS 2 driver for the DexCap V4 exoskeleton and gloves:
- Waist, arm, and glove joint publication
- Calibration
- Mapper launches for grippers and LinkerHand O6

### Topics

The driver publishes one `sensor_msgs/msg/JointState` topic per joint group. `teleop_joint_mapper` and `dexcap_cartesian_teleop` read the arm topics; `dexcap_cartesian_teleop` also reads the waist topic.

| Topic | Type | Description |
|-------|------|-------------|
| `/dexcap/waist` | `sensor_msgs/msg/JointState` | Waist joints |
| `/dexcap/left_arm` | `sensor_msgs/msg/JointState` | Left arm joints |
| `/dexcap/right_arm` | `sensor_msgs/msg/JointState` | Right arm joints |
| `/dexcap/left_hand` | `sensor_msgs/msg/JointState` | Left glove, 21 joints |
| `/dexcap/right_hand` | `sensor_msgs/msg/JointState` | Right glove, 21 joints |

### Usage

```bash
ros2 launch dexcap_ros2_control dexcap_driver.launch.py
```

Optional `start_upper_body`, `start_left_hand`, and `start_right_hand` flags are in the private package README.

## dexcap_teleop_ws

Deployment workspace for DexCap teleoperation.

### Setup

Follow the **private workspace README** for its init / setup scripts.

## Related

- [DexCap Teleop How-To](../../2-how_to/5-teleoperation/8-dexcap_teleop.md)
- [teleop-joint-mapper](4-teleop_joint_mapper.md)
