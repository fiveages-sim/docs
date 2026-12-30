# Hardware Interfaces

This section documents ros2_control **hardware interfaces** — plugins that talk to the bus, vendor SDK, or simulation.

Public plugins live under [arms_ros2_control `hardwares/`](https://github.com/fiveages-sim/arms_ros2_control/blob/main/.gitmodules), plus in-tree `topic_based_ros2_control`.

- Use the plugin class from that robot’s `xacro/ros2_control/*.xacro`.
- Each public driver page has the intro (plugin class, repo) and its `<param>` tables.

## 1. Terminology

Full mapping: [Terminology](../../3-concepts/8-terminology.md).

| Chinese | English |
|---------|---------|
| 驱动层 | Hardware Interface (ros2_control official) |
| 控制器 | Controller |
| 分体控制 | Split body |
| 全身控制 | Full body / WBC |
| 夹爪 | gripper |
| 灵巧手 | dexterous hand |
| 仿真路径 | `mock_components` / `isaac` / `gz` (launch keys) |

Plugin class names, `type` / `left_type` / `right_type`, and `hardware:=` stay as code.

## 2. Overview

Hardware interfaces bridge ROS 2 controllers to the bus or vendor SDK:

:::{code-block} none
Controller Manager
       ↓
Hardware Interface Plugin
       ↓
CAN / TCP / Serial / Vendor SDK
:::

Launch `hardware:=` chooses which plugin the robot xacro instantiates: [ros2_control in This Stack](../../3-concepts/1-ros2_control_here.md).

```{admonition} Real hardware ready
:class: tip

**ARX Lift 2S** (full-body) and **Acone** / **AC One** (dual-arm) use [arx-ros2-control](4-arx.md) (CAN). **HighTorque Panthera HT** uses [ht-ros2-control](5-ht.md) (serial). See [ARX Lift 2S](../../2-how_to/6-deployment/9-go_real_hardware/1-arx_lift2s.md) and [HighTorque Panthera HT](../../2-how_to/6-deployment/9-go_real_hardware/2-panthera_ht.md).
```

(how-to-read-the-tables)=
## 3. How to read the tables

These are URDF / xacro `<param>` entries under `<ros2_control><hardware>`, loaded in the plugin `on_init`.

Plugins that also declare them as ROS 2 node parameters expose them to `ros2 param list`: ARX, HighTorque, Marvin, and some dexterous hands.

Each table shows whether a parameter applies at **Startup only** or at **Runtime**, using a **When** column, a section heading, or a note above the table.

| Tag | Meaning |
|-----|----------|
| **Startup only** | Read in `on_init`. Change the xacro and restart the hardware / `controller_manager`. |
| **Runtime** | The plugin applies `ros2 param set` / rqt changes while it is running (HighTorque re-reads its kp/kd values about every 200 ms). |

To build specific hardware plugins from source, see [`hardwares/README.md`](https://github.com/fiveages-sim/arms_ros2_control/blob/d50933d6862ad35ec7633ef522a134924827b115/hardwares/README.md) (`colcon build --packages-up-to …`).

How to inspect: [Configure ROS 2 controller parameters](../../2-how_to/4-controllers/12-ros2_parameters.md).

## 4. Simulation keys

`mock_components`, `gz`, and `isaac` are `hardware:=` launch values. The robot xacro maps each one to a simulation plugin:

| `hardware:=` | Plugin | Where it lives |
|--------------|--------|----------------|
| `mock_components` | `mock_components/GenericSystem` | ros2_control; Acone xacro |
| `gz` | `gz_ros2_control/GazeboSimSystem` | `ros-jazzy-gz-ros2-control` |
| `isaac` | `topic_based_ros2_control/TopicBasedSystem` | in-tree under `hardwares/topic_based_ros2_control` |
| `isaac_sim` | `isaacsim_ros2_control/IsaacSimSystem` | FaSim-Isaac in-process path; see [Isaac Sim](../../2-how_to/2-simulation/4-isaac_sim.md) |

How-to: [Gazebo Simulation](../../2-how_to/2-simulation/3-gazebo_sim.md), [Isaac Sim](../../2-how_to/2-simulation/4-isaac_sim.md). Joint layout and topic names come from that robot’s `xacro/ros2_control/*.xacro`. Isaac topic `<param>` table: [topic_based_ros2_control](1-topic_based.md).

## 5. In This Section

```{toctree}
:maxdepth: 1

1-topic_based
2-unitree
3-dobot
4-arx
5-ht
6-marvin
7-modbus
8-can
9-juxie
10-hardware_parameters
```

## 6. Public Hardware Interfaces

| Package | Bus | Plugins / robots |
|---------|-----|------------------|
| [topic_based_ros2_control](1-topic_based.md) | ROS 2 topics | Isaac topic bridge (`hardware:=isaac`). In-process Isaac (`hardware:=isaac_sim`) uses `isaacsim_ros2_control/IsaacSimSystem`; see [Isaac Sim](../../2-how_to/2-simulation/4-isaac_sim.md) |
| [unitree-ros2-control](2-unitree.md) | unitree_sdk2 | Unitree G1 / quadruped |
| [dobot-cr-ros2-control](3-dobot.md) | TCP | Dobot CR |
| [arx-ros2-control](4-arx.md) | CAN | ARX X5, Acone (dual-arm), Lift 2S |
| [ht-ros2-control](5-ht.md) | Serial (`ttyACM`) | HighTorque Panthera HT |
| [marvin-ros2-control](6-marvin.md) | Marvin SDK + RS485/CAN tools | Tianji Marvin |
| [modbus-ros2-control](7-modbus.md) | RS485 / Modbus RTU | Grippers, dexterous hands, KWR75 |
| [can-ros2-control](8-can.md) | SocketCAN / CAN FD | LinkerHand, Freedom V1, Inspire RH56 |
| [juxie-ros2-control](9-juxie.md) | CAN FD | JX CSP |
| [rokae-ros2-control](https://github.com/fiveages-sim/rokae-ros2-control) | TCP | Rokae collaborative arms. Parameters: [Configurable Hardware Parameters §2.2](10-hardware_parameters.md) |

## 7. Private Hardware Interfaces

The source of these packages is in private repositories. `inex_ros2_control`, `eyou_canfd_ros2_control`, and `wuji_ros2_control` ship in the `ros-jazzy-arms-ros2-control-full` deb; their features and configuration are described below.

| Package | Bus | Robots |
|---------|-----|--------|
| `eyou_ros2_control` | CANopen | Eyou harmonic drives |
| `eyou_canfd_ros2_control` | CAN FD | PHU CSP |
| `inex_ros2_control` | Custom | iNexus + LinkerHand |
| [`wuji_ros2_control`](../teleop/7-wuji_hand_hi.md) | Ethernet | Wuji Hand 2 |
| [`dexcap_ros2_control`](../../2-how_to/5-teleoperation/8-dexcap_teleop.md) | Custom | DexCap V4 |
| `fairino_ros2_control` | ART SDK | Fairino arms |

### 7.1 iNex (`inex_ros2_control`)

Plugin `inex_ros2_control/InexSystemHardware` controls one seven-axis Rokae AR5 arm per hardware instance through the iNexus client SDK.

- State interfaces: `position` (rad) and `velocity` (rad/s).
- Command interface: `position` (rad), streamed as ServoJ at 1 kHz.
- Modes: joint position and joint impedance. Both stream position targets.

The package also provides end-tool plugins:

- LinkerHand O6, L6, and O7, over the iNexus end-tool CAN passthrough or RS485 Modbus RTU
- AG2F-90D gripper, over the end-tool Modbus RTU

Select the end-tool link with `left_ee_drive_type` / `right_ee_drive_type` (`inex_can` or `inex_rs485`).

- Set the startup mode with `arm_ctrl_mode` (`position` or `joint_impedance`) and the joint stiffness with `inex_left_joint_stiffness` / `inex_right_joint_stiffness` under `hardware:` in `config/robot.local.yaml`.
- Switch between `POSITION` and `JOINT_IMPEDANCE` at runtime with the `ctrl_mode` parameter on `/<hardware_name>_mode_control`, or with the `set_joint_impedance` service.

Full list: [Configurable Hardware Parameters §2.3](10-hardware_parameters.md).

### 7.2 Eyou CAN FD (`eyou_canfd_ros2_control`)

Plugin `eyou_canfd_ros2_control/EyouHardware` drives up to 6 Eyou PHU joints over Linux SocketCAN (CAN FD) in cyclic synchronous position (CSP) mode.

- Command interface: `position` (rad).
- State interfaces: `position` (rad), `velocity` (rad/s), and `effort` (a ratio of the drive rated torque, not Nm).

Runtime behavior and ROS 2 interfaces:

- The CAN thread resamples position commands and uses Ruckig to generate a trajectory within the velocity, acceleration, and jerk limits.
- When commands stop or become invalid, the driver runs a controlled stop and holds position.
- `/eyou/status` reports the driver state.
- The `/eyou/clear_fault_and_enable` service (`std_srvs/Trigger`) requests recovery from `fault` or `holding`.

Configuration is in the robot `ros2_control` `<hardware>` block. `motor_ids` is required, and the joint order must match `motor_ids` and the per-axis lists. Full list: [Configurable Hardware Parameters §3.2](10-hardware_parameters.md).

### 7.3 Wuji Hand 2 (`wuji_ros2_control`)

Plugin `wuji_ros2_control/WujiHand2Hardware` drives the Wuji Hand 2 over Ethernet through the Wuji C SDK.

- 20 joints, ordered from thumb to little finger.
- Command interface: `position` (rad).
- State interfaces: `position` (rad), `velocity` (rad/s), and `effort`.
- `mit_kp`, `mit_kd`, and `effort_limit` are hardware node parameters and can be changed at runtime with `ros2 param set` or rqt.

On real hardware the driver scans for the hand and matches it by `hand_side`; the IP address is not set in YAML. Launch examples:

```bash
# Mock / simulation
ros2 launch basic_joint_controller hand.launch.py hand:=wuji type:=hand2

# Real Hand2, single hand
ros2 launch wuji_ros2_control hand2.launch.py hardware:=real direction:=1

# Real Hands2, both hands
ros2 launch wuji_ros2_control hands2.launch.py hardware:=real
```

See also [Wuji Hand hardware interface](../teleop/7-wuji_hand_hi.md).

## 8. Common operations

```bash
ros2 control list_hardware_interfaces
ros2 control list_controllers
ros2 topic echo /joint_states
```

A hardware `<param>` appears on `ros2 param list` when the plugin also declares it as a node parameter. To confirm the plugin and xacro, see [Configure ROS 2 controller parameters](../../2-how_to/4-controllers/12-ros2_parameters.md).

For controller-level configuration and OCS2 task files (`{robot}_description/config/ocs2/*.info`), see [Controller ROS 2 parameters](../controllers/8-ros2_parameters.md).

## 9. Related

- [Configurable Hardware Parameters](10-hardware_parameters.md)
- [Configure ROS 2 controller parameters](../../2-how_to/4-controllers/12-ros2_parameters.md)
- [Controller ROS 2 parameters](../controllers/8-ros2_parameters.md)
- [ros2_control in This Stack](../../3-concepts/1-ros2_control_here.md)
- [Terminology](../../3-concepts/8-terminology.md)
