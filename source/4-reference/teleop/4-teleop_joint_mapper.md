# teleop-joint-mapper

Maps DexCap arm joints to robot arm joints.

```{admonition} Access Required
:class: warning

This package requires private repository access.
```

**Repository:** teleop-joint-mapper (private)

## Purpose

Translates the left and right DexCap arm joint angles into dual-arm joint targets for the robot:

- Joint mapping with a per-joint sign and offset (`q_robot = sign * q_source + offset_k * pi/2`)
- Joint limits
- Trajectory interpolation (Ruckig or online)
- MOVEJ gating: by default the node publishes only while the FSM is in MOVEJ (state `4`)

The package maps the two arms only. It does not handle the waist, the gloves, grippers, or dexterous hands.

## Supported Mappings

| Source | Target Robot |
|--------|-------------|
| DexCap left and right arms | Tianji M6 CCS dual arm (14 joints) |
| DexCap left and right arms | Other arms, through a `profiles.<robot>` profile |

## Usage

```bash
ros2 launch teleop_joint_mapper teleop_joint_mapper.launch.py
```

The launch file takes a `config_file` argument. The default is the package `config/joint_mapper.yaml`.

## Topics

### Subscribed

| Topic | Type | Description |
|-------|------|-------------|
| `/dexcap/left_arm` | `sensor_msgs/msg/JointState` | Left DexCap arm joints |
| `/dexcap/right_arm` | `sensor_msgs/msg/JointState` | Right DexCap arm joints |
| `/joint_states` | `sensor_msgs/msg/JointState` | Current robot arm positions, used as the interpolation start |
| `/fsm_state` | `std_msgs/msg/Int32` | FSM state for MOVEJ gating |

### Published

| Topic | Type | Description |
|-------|------|-------------|
| `/ocs2_arm_controller/target_joint_position` | `std_msgs/msg/Float64MultiArray` | 14 dual-arm joint targets |

## Configuration

```yaml
teleop_joint_mapper:
  ros__parameters:
    source: dexcap
    robot: tianji

    left_arm_topic: /dexcap/left_arm
    right_arm_topic: /dexcap/right_arm
    robot_joint_states_topic: /joint_states
    fsm_state_topic: /fsm_state
    output_topic: /ocs2_arm_controller/target_joint_position
    movej_state: 4
    publish_rate: 1000.0
    input_timeout: 0.2
    require_robot_state: true

    interpolation_type: ruckig  # online | ruckig

    # q_robot = sign * q_source + offset_k * pi/2.
    # Joint 7 uses sign * (source joints 7+8+9) + offset_k * pi/2.
    profiles.tianji.left_sign: [-1.0, -1.0, -1.0, 1.0, -1.0, 1.0, 1.0]
    profiles.tianji.left_offset_k: [1.0, -1.0, 0.0, 0.0, -1.0, 0.0, 0.0]
    profiles.tianji.right_sign: [-1.0, -1.0, -1.0, 1.0, -1.0, -1.0, -1.0]
    profiles.tianji.right_offset_k: [-1.0, -1.0, 0.0, 0.0, 1.0, 0.0, 0.0]
```

Each profile also sets `lower_limits` and `upper_limits` (14 values each). `robot` selects the profile.

## Trajectory Smoothing

Ruckig generates the trajectory within the velocity, acceleration, and jerk limits. `interpolation_type: online` selects the online interpolator instead.

## Related

- [DexCap System](3-dexcap.md)
- [DexCap Teleop How-To](../../2-how_to/5-teleoperation/8-dexcap_teleop.md)
