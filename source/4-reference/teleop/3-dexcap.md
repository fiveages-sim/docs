# DexCap System

DexCap V4 exoskeleton and glove teleoperation system.

```{admonition} Access Required
:class: warning

DexCap components require private repository access.
```

## 1. Components

| Component | Repository | Purpose |
|-----------|------------|---------|
| dexcap-ros2-control | Private | V4 exoskeleton and glove driver |
| dexcap_teleop_ws | Private | Deployment workspace (includes `dexcap_teleop`) |
| teleop-joint-mapper | Private | Joint mapping |

## 2. dexcap-ros2-control

### 2.1 Purpose

ROS 2 driver for the DexCap V4 exoskeleton and gloves:
- Waist, arm, and glove joint publication
- Calibration
- Mapper launches for grippers and LinkerHand O6

### 2.2 Topics

The driver publishes one `sensor_msgs/msg/JointState` topic per joint group:
- `teleop_joint_mapper` reads the arm topics.
- `dexcap_cartesian_teleop` reads the arm and waist topics.

| Topic | Type | Description |
|-------|------|-------------|
| `/dexcap/waist` | `sensor_msgs/msg/JointState` | Waist joints |
| `/dexcap/left_arm` | `sensor_msgs/msg/JointState` | Left arm joints |
| `/dexcap/right_arm` | `sensor_msgs/msg/JointState` | Right arm joints |
| `/dexcap/left_hand` | `sensor_msgs/msg/JointState` | Left glove, 21 joints |
| `/dexcap/right_hand` | `sensor_msgs/msg/JointState` | Right glove, 21 joints |

### 2.3 Usage

```bash
ros2 launch dexcap_ros2_control dexcap_driver.launch.py
```

Optional `start_upper_body`, `start_left_hand`, and `start_right_hand` flags are documented in the private package README.

## 3. dexcap_teleop_ws

Deployment workspace for DexCap teleoperation.

### 3.1 Setup

Follow the **private workspace README** for its initialization and setup scripts.

## 4. Related

- [DexCap Teleop How-To](../../2-how_to/5-teleoperation/8-dexcap_teleop.md)
- [teleop-joint-mapper](4-teleop_joint_mapper.md)
