# Teleoperation Reference

This section documents the teleoperation systems.

## 1. Overview

The stack supports several teleoperation inputs, each with its own role:

- Supplying **end-effector pose**
- Following in **joint space**
- Driving **fingers or grippers**
- Sending **enable / pause / FSM** assists

For a first run, use [VR](../../2-how_to/5-teleoperation/6-vr_teleop.md) or a [game controller](../../2-how_to/5-teleoperation/9-joystick_teleop.md).

| Method | Input | Role |
|--------|-------|------|
| VR | Headset (Pico Enterprise / consumer, Meta Quest), controllers or optical hand tracking | Controller path (`./run.sh vr`, `./run.sh vr-xrt`): end-effector pose, triggers, FSM and pause buttons. Hand tracking (`./run.sh vr-xrt wrist`, `./run.sh vr-hand`): optical-wrist 6DoF and bare-hand gestures — {ref}`Hand tracking <vr-hand-tracking>`. |
| Game controller | Joystick / gamepad (`arms_teleop`) | Arm velocity via `control_input` → twist; chassis `/cmd_vel` in chassis mode |
| Isomorphic | Master–slave (HighTorque Panthera HT) | Joint-space following |
| DexCap (private) | Exoskeleton + gloves | Waist/arm joints from the exoskeleton; finger joints from the gloves. Arm FK poses: {ref}`teleop-pose-stream` |
| Wuji gloves (private) | Gloves, optional Vive Tracker | Finger / hand joints; optional arm pose from Vive Tracker |
| Vive Tracker (private) | SteamVR Vive Tracker (`vive_tracker_teleop`) | Arm end-effector pose |
| Foot pedal | USB pedal (`arms_teleop`, SayoDevice CM6K) | Assist only: events on relative `teleop/controller_state`. Current mode is `teleop/mode_state`. |

```{admonition} VR Headset Recommendation
:class: tip

For VR teleoperation:

- **Pico** and **Meta Quest** are the primary tested headsets. Both can use **WebXR** (`./run.sh vr`) and **XRoboToolkit** (`./run.sh vr-xrt`).
- **Pico Enterprise** is the preferred Pico SKU. It supports **USB tethering** (`USB 网络共享` in the headset UI) and uses its own dedicated headset app, separate from the Pico consumer app.
```

## 2. In This Section

```{toctree}
:maxdepth: 1

8-topics_and_data
1-vr_pose_publisher
2-drag_teleop
3-dexcap
4-teleop_joint_mapper
5-wuji_glove
6-vive_tracker
7-wuji_hand_hi
```

## 3. Topic contracts

- Topic, type, QoS, namespace, and fields: {ref}`Teleop topics and data <teleop-topics-and-data>`
- Shared end-effector poses: {ref}`teleop-pose-stream`
- Wuji glove finger topics: [wuji_glove_teleop](5-wuji_glove.md)
