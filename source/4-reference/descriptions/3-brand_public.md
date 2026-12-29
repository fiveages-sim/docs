# Brand Packages (Public)

Public robot description packages for specific brands.

Brand **EN/ZH** labels follow [robot_usds README_zh-CN.md §3.1](https://github.com/fiveages-sim/robot_usds/blob/main/README_zh-CN.md#31-中文简称与英文标识对照). Display names used in this docs set (方舟无限 = **ARX**):

| 中文简称 | English brand / identifier |
|----------|----------------------------|
| 越疆 | Dobot |
| 方舟无限 | ARX |
| 银河通用 | Galbot |
| 高擎 | HighTorque, Panthera |
| 第五纪 | FiveAges |
| 天机智能 | Tianji, Gento |
| 智元 | Agibot |
| 因时 | Inspire |
| 舞肌 | Wuji |
| 法奥 | Fairino |
| 珞石 | Rokae |
| 优必选 | Ubtech |

Tianji, Rokae, and Gento **description remotes** are public HTTPS repos; Fairino and Agibot G2 remotes stay private. See [Vendor arms](6-vendor_arms.md).

## Dobot (越疆)

**Repository:** [fiveages-sim/robot-descriptions-dobot](https://github.com/fiveages-sim/robot-descriptions-dobot)

### Robots

| Robot | Package | DOF | Payload |
|-------|---------|-----|---------|
| CR5 | `dobot_cr5_description` | 6 | 5 kg |
| CR10 | `dobot_cr10_description` | 6 | 10 kg |

### Usage

```bash
ros2 launch ocs2_arm_controller demo.launch.py robot:=cr5
```

### Parameters

| Parameter | Values |
|-----------|--------|
| `robot` | `cr5` (`demo.launch.py` default). Package: `dobot_cr5_description` |

End-effectors: `type` / `left_type` / `right_type` via [robot_common_launch](2-common.md).

## ARX (方舟无限)

**Repository:** [fiveages-sim/robot-descriptions-arx](https://github.com/fiveages-sim/robot-descriptions-arx)

### Robots

| Robot | Package | Type | Real Hardware |
|-------|---------|------|---------------|
| X5 | `arx_x5_description` | Arm | Co-debug in `arx-lift2s` |
| **Acone** / **AC One** | `arx_acone_description` | **Dual-arm** | `quick_start` co-debug |
| **Lift 2S** | `arx_lift2s_description` | Full-body (arms + lift + chassis) | Branch `arx-lift2s` |

```{admonition} Real Hardware Ready
:class: tip

**ARX Lift 2S** is the full-body mobile manipulator. **Acone** / **AC One** is **dual-arm**. See [ARX Lift 2S](../../2-how_to/6-deployment/9-go_real_hardware/1-arx_lift2s.md).
```

### Usage

```bash
# Acone (dual-arm). For the full-body ARX Lift 2S, see the dedicated how-to.
ros2 launch ocs2_arm_controller demo.launch.py robot:=arx_acone
```

### CAN Configuration

ARX robots use CAN bus. Ensure interface is configured:

```bash
sudo ip link set can0 type can bitrate 1000000
sudo ip link set can0 up
```

## Galbot (银河通用)

**Repository:** [fiveages-sim/robot-descriptions-galbot](https://github.com/fiveages-sim/robot-descriptions-galbot)

### Robots

| Robot | Package | Type |
|-------|---------|------|
| G1 | `galbot_g1_description` | Mobile manipulator |

### Usage

```bash
ros2 launch ocs2_arm_controller demo.launch.py robot:=galbot_g1
```

### Features

- Mobile base with arm
- Integrated navigation
- Multiple arm configurations

## HighTorque (高擎)

**Repository:** [fiveages-sim/panthera_ht_description](https://github.com/fiveages-sim/panthera_ht_description) (umbrella path `manipulator/HighTorque/panthera_ht_description`)

### Robots

| Robot | Package | Type | Real Hardware |
|-------|---------|------|---------------|
| **Panthera HT** | `panthera_ht_description` | Dual-arm manipulator | Branch `panthera-ht` |

```{admonition} Real Hardware Ready
:class: tip

**HighTorque Panthera HT** real-hardware deploy is the `panthera-ht` branch. See [HighTorque Panthera HT](../../2-how_to/6-deployment/9-go_real_hardware/2-panthera_ht.md). Launch name in that README is `panthera_ht`.
```

### Usage

```bash
ros2 launch ocs2_arm_controller demo.launch.py robot:=panthera_ht
```

### Features

- Isomorphic master–slave teleop (real hardware)
- Serial communication
- Gravity compensation on the master role

## Quadruped

**Repository:** [fiveages-sim/robot-descriptions-quadruped](https://github.com/fiveages-sim/robot-descriptions-quadruped)

Umbrella path: `quadruped/`.

| Brand | Models | Package |
|-------|--------|---------|
| Unitree | A1, Aliengo, Go1, Go2, B2 | `unitree/*_description` |
| Deep Robotics | Lite3, X30 | `deep_robotics/lite3_description`, `deep_robotics/x30_description` |
| Xiaomi | CyberDog | `magiclab/cyberdog_description` |
| MagicLab | MagicDog | `magiclab/magicdog_description` |
| ZsiBot | ZSL-1 | `zsibot/zsl1_description` |

Each package can be visualized on its own:

:::{code-block} bash
ros2 launch <robot_description_package> display.launch.py
:::

## Package layout

Brand packages such as `arx_acone_description` keep their files under `xacro/`, `xacro/ros2_control/`, and `config/ocs2/`. To create a package, see [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md). Umbrella submodule paths: [robot_descriptions](1-robot_descriptions.md).
