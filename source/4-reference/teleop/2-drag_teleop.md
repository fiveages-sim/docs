# Isomorphic teleop (`drag_teleop_controller`)

Master–slave **isomorphic teleop** for the **HighTorque Panthera HT** dual arm, implemented in the `drag_teleop_controller` package.

**Repository:** [fiveages-sim/drag_teleop_controller](https://github.com/fiveages-sim/drag_teleop_controller)

**README:** [README.md](https://github.com/fiveages-sim/drag_teleop_controller/blob/main/README.md)

## 1. Purpose

This package provides one `ros2_control` controller plugin, started twice:

- `role:=master` — operator arm with Pinocchio gravity compensation (`τ_G = rnea(q, 0, 0)`) and optional force feedback.
- `role:=slave` — follower arm that tracks mapped master joints (`position` / `mit` / `effort`).

Signal mapping and joint control operate as follows:

- Joint mapping and power-conserving effort mapping are applied **before** publishing `teleop_states`.
- Arm joints (12) are commanded by this controller.
- Grippers use `adaptive_gripper_controller`.

## 2. Launch

Start the master and slave instances with `drag_teleop_controller.launch.py`:

```bash
# Mock
ros2 launch drag_teleop_controller drag_teleop_controller.launch.py \
  role:=master hardware:=mock_components
ros2 launch drag_teleop_controller drag_teleop_controller.launch.py \
  role:=slave hardware:=mock_components

# Real (see README for mode × hardware-interface requirements)
ros2 launch drag_teleop_controller drag_teleop_controller.launch.py \
  role:=master hardware:=real mode:=effort \
  hardware_control_mode:=effort
ros2 launch drag_teleop_controller drag_teleop_controller.launch.py \
  role:=slave hardware:=real mode:=mit
```

The default `robot` is `panthera_ht`. Namespaces use `/drag_teleop_{role}`.

## 3. Services

| Service | Type | Description |
|---------|------|-------------|
| `/drag_teleop_{role}/teleop_mode` | `drag_teleop_controller/srv/TeleopMode` | Runtime `position` / `mit` / `effort` |
| `/drag_teleop_{role}/teleop_feedback` | `drag_teleop_controller/srv/TeleopFeedback` | Master-only: `false` / `position` / `effort` |

## 4. Topics

| Topic | Direction | Description |
|-------|-----------|-------------|
| `/drag_teleop_master/teleop_states` | Publish (master) / Subscribe (slave) | Forward-mapped master state |
| `/drag_teleop_slave/teleop_states` | Publish (slave) / Subscribe (master) | Inverse-mapped slave state |

## 5. Launch arguments

| Argument | Default | Meaning |
|----------|---------|---------|
| `role` | (required) | `master` \| `slave` |
| `robot` | `panthera_ht` | `{robot}_description` package |
| `type` | `dual` | `single` \| `left` \| `right` \| `dual` |
| `hardware` | `mock_components` | `real` \| `real_usb` \| `mock_components` \| `gz` \| `isaac` |
| `mode` | (yaml) | `position` (slave only) \| `mit` \| `effort` |
| `feedback` | (yaml) | `false` \| `position` \| `effort` (master) |
| `moveJ_pub` | `false` | Master publishes OCS2 moveJ + gripper commands |
| `controller_params` | package yaml | e.g. `panthera_ht_2_panthera_ht.yaml` |

- Read the README for the mode × hardware command-interface matrix, control laws, and YAML keys.
- DexCap mapping is provided in a separate package: [`teleop-joint-mapper`](4-teleop_joint_mapper.md).

## 6. Related

- [Isomorphic Teleop How-To](../../2-how_to/5-teleoperation/7-isomorphic_teleop.md)
