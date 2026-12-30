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

Tianji, Rokae, Gento, and Agibot G2 **description remotes** are public HTTPS repos; the Fairino remote stays private. See [Vendor arms](6-vendor_arms.md).

## 1. Dobot (越疆)

**Repository:** [fiveages-sim/robot-descriptions-dobot](https://github.com/fiveages-sim/robot-descriptions-dobot)

### 1.1 Robots

| Robot | Package | DOF | Payload |
|-------|---------|-----|---------|
| CR5 | `dobot_cr5_description` | 6 | 5 kg |
| CR10 | `dobot_cr10_description` | 6 | 10 kg |

### 1.2 Usage

```bash
ros2 launch ocs2_arm_controller demo.launch.py robot:=cr5
```

### 1.3 Parameters

| Parameter | Values |
|-----------|--------|
| `robot` | `cr5` (`demo.launch.py` default). Package: `dobot_cr5_description` |

End-effectors: `type` / `left_type` / `right_type` via [robot_common_launch](2-common.md).

## 2. ARX (方舟无限)

**Repository:** [fiveages-sim/robot-descriptions-arx](https://github.com/fiveages-sim/robot-descriptions-arx)

### 2.1 Robots

| Robot | Package | Type | Real Hardware |
|-------|---------|------|---------------|
| X5 | `arx_x5_description` | Arm | Co-debug in `arx-lift2s` |
| **Acone** / **AC One** | `arx_acone_description` | **Dual-arm** | `quick_start` co-debug |
| **Lift 2S** | `arx_lift2s_description` | Full-body (arms + lift + chassis) | Branch `arx-lift2s` |

```{admonition} Real Hardware Ready
:class: tip

- **ARX Lift 2S** is the full-body mobile manipulator.
- **Acone** / **AC One** is **dual-arm**.
- See [ARX Lift 2S](../../2-how_to/6-deployment/9-go_real_hardware/1-arx_lift2s.md).
```

### 2.2 Usage

```bash
# Acone (dual-arm). For the full-body ARX Lift 2S, see the dedicated how-to.
ros2 launch ocs2_arm_controller demo.launch.py robot:=arx_acone
```

### 2.3 CAN Configuration

ARX robots use the CAN bus. Ensure the interface is configured:

```bash
sudo ip link set can0 type can bitrate 1000000
sudo ip link set can0 up
```

## 3. Galbot (银河通用)

**Repository:** [fiveages-sim/robot-descriptions-galbot](https://github.com/fiveages-sim/robot-descriptions-galbot)

### 3.1 Robots

| Robot | Package | Type |
|-------|---------|------|
| G1 | `galbot_g1_description` | Mobile manipulator |

### 3.2 Usage

```bash
ros2 launch ocs2_arm_controller demo.launch.py robot:=galbot_g1
```

### 3.3 Features

- Mobile base with arm
- Integrated navigation
- Multiple arm configurations

## 4. HighTorque (高擎)

**Repository:** [fiveages-sim/robot-descriptions-ht](https://github.com/fiveages-sim/robot-descriptions-ht) (umbrella path `manipulator/HighTorque/panthera_ht_description`)

### 4.1 Robots

| Robot | Package | Type | Real Hardware |
|-------|---------|------|---------------|
| **Panthera HT** | `panthera_ht_description` | Dual-arm manipulator | Branch `panthera-ht` |

```{admonition} Real Hardware Ready
:class: tip

- **HighTorque Panthera HT** real-hardware deployment uses the `panthera-ht` branch.
- The launch name in that README is `panthera_ht`.
- See [HighTorque Panthera HT](../../2-how_to/6-deployment/9-go_real_hardware/2-panthera_ht.md).
```

### 4.2 Usage

```bash
ros2 launch ocs2_arm_controller demo.launch.py robot:=panthera_ht
```

### 4.3 Features

- Isomorphic master–slave teleop (real hardware)
- Serial communication
- Gravity compensation on the master role

## 5. Quadruped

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

## 6. Package layout

- Brand packages such as `arx_acone_description` keep their files under `xacro/`, `xacro/ros2_control/`, and `config/ocs2/`.
- To create a package, see [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md).
- For umbrella submodule paths, see [robot_descriptions](1-robot_descriptions.md).
