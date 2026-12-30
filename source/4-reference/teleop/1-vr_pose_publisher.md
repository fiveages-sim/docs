# vr_pose_publisher

VR pose bridge for teleoperation.

```{admonition} Access Note
:class: note

Available through fa-py-libraries (public) or as standalone (private).
```

## 1. Supported Headsets

| Headset | Support Level | Notes |
|---------|---------------|-------|
| **Pico Enterprise** | **Recommended** | USB tethering (`USB 网络共享`); its own headset app, separate from the consumer Pico app |
| **Pico consumer** | Supported | Consumer headset app; connects over Wi-Fi |
| **Meta Quest** | Supported | Good consumer availability |

```{admonition} Pico Enterprise vs consumer
:class: important

Pico **Enterprise** and Pico **consumer** are separate SKUs:

- Enterprise supports **USB shared networking (USB 网络共享)**.
- Each edition has its own headset App. Install the App that matches the headset.

fa-py-libraries documents XRoboToolkit as “XRoboToolkit App + PC Service” and WebXR as the browser path (`./run.sh vr` / `./run.sh vr-xrt`). See the **fa-py-libraries** README and the headset documentation for app installation.
```

## 2. Purpose

Bridges VR tracking data to ROS 2 topics:
- Head tracking
- Controller poses
- Button states

## 3. Modes

- Both Pico and Meta Quest support **WebXR (Vuer)** and **XRoboToolkit** backends.
- Launch from **fa-py-libraries** (run `./init.sh all` first).
- Select the backend with the `run.sh` subcommand (`vr` or `vr-xrt`).

### 3.1 Web Mode (WebXR/Vuer)

:::{code-block} bash
cd fa-py-libraries
./run.sh vr
:::

Opens a WebXR session accessible from the VR headset browser.

### 3.2 XRoboToolkit Mode

Native application — lower latency, recommended for production:

:::{code-block} bash
./init.sh install-xrobotoolkit-pc-service
./init.sh install-xrobotoolkit
./run.sh vr-xrt-service
./run.sh vr-xrt
:::

- Requires the **edition-matching** XRoboToolkit App on the headset (Enterprise ≠ consumer Pico App).
- Run `./run.sh vr-xrt-service stop` to shut down the PC Service.

## 4. Topics Published

`xr_target_node` publishes these root topics for both backends:

| Topic | Type |
|-------|------|
| `/teleop/head_pose` | `geometry_msgs/msg/Pose` |
| `/teleop/left_ee_pose` | `geometry_msgs/msg/Pose` |
| `/teleop/right_ee_pose` | `geometry_msgs/msg/Pose` |
| `/teleop/controller_state` | `std_msgs/msg/Int32` |
| `/teleop/thumbstick_axes` | `geometry_msgs/msg/Twist` |
| `/teleop/trigger_values` | `geometry_msgs/msg/Twist` |
| `/teleop/xrt_diag` | `std_msgs/msg/Int64MultiArray` |

Fields and rates are in {ref}`the teleop pose stream <teleop-pose-stream>`. The status latch is {ref}`Teleop topics and data <teleop-topics-and-data>`.

## 5. Configuration

Robot-side VR insertion is configured separately:

- Set `enable_vr: true` in the description’s `config/ocs2/target_manager.yaml` (most robots default to off).
- Configure `vr_update_rate` and `vr_follow_frame` in the same file.
- Button map (including WBC stop-one-arm vs VR pause) and follow-frame troubleshooting: {ref}`stop-one-arm-vs-stop-sending-vr-commands`.
- The latched mode for that session is `teleop/mode_state`: {ref}`teleop-mode-status`.

## 6. Network Setup

- **Pico Enterprise:** Enable USB tethering (`USB 网络共享`) in the headset settings to put the headset and the host PC on one network.
- **Pico consumer / Meta Quest:** Connect the headset and the host PC to the same Wi-Fi or LAN.

If the VR device is on a different network, check:
- Zenoh or DDS discovery
- Firewall settings
- Matching Domain IDs

## 7. Certificates

```{admonition} Security Note
:class: important

WebXR requires HTTPS. Certificates are user-generated and should not be committed to version control.
```

## 8. Related

- [VR Teleop How-To](../../2-how_to/5-teleoperation/6-vr_teleop.md)
- [FSM and Topics](../../3-concepts/4-fsm_and_topics.md)
