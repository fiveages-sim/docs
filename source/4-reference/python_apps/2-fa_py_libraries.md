# fa-py-libraries

Python utilities umbrella for FiveAges Sim.

**Repository:** [fiveages-sim/fa-py-libraries](https://github.com/fiveages-sim/fa-py-libraries)

## 1. Purpose

Aggregates Python utilities:
- ros2_robot_interface
- ros2-viser (Viser 3D visualization; Python package `ros2_viser`)
- VR pose publisher
- xr_hand_retarget (optical hand → dexterous-hand joints)

- Default environment: **Python 3.12** (`./init.sh env 3.12`).
- **Primary launcher** for Viser: `./run.sh viser`.

## 2. Installation

:::{code-block} bash
git clone https://github.com/fiveages-sim/fa-py-libraries.git
cd fa-py-libraries
./init.sh all
:::

`./init.sh all` runs the following steps:

1. Initializes submodules.
2. Creates a Python **3.12** environment (using `backend`: `uv` or `conda` from `.fa-env.toml`).
3. Installs `ros2_robot_interface`, `ros2-viser`, `vr_pose_publisher`, and `xr_hand_retarget`.

Environment configuration:

- Switch backend: `./init.sh set-backend uv`.
- Personal overrides: `.fa-env.local.toml`.

## 3. Usage

### 3.1 Interactive Menu

:::{code-block} bash
./run.sh
:::

`./run.sh` activates the environment, sources `[ros2].workspace` if set, and opens an interactive menu for:

- Viser
- VR teleop (Vuer / XRoboToolkit)
- VR bag record/playback
- Interface joint record/playback
- Library versions

### 3.2 Direct Commands

Commands from the fa-py-libraries README:

| Command | What it does |
|---------|----------------|
| `./run.sh viser` | ros2-viser (primary Viser entry) |
| `./run.sh vr` | vr_pose_publisher (Vuer/WebXR) |
| `./run.sh vr-xrt` | XRoboToolkit controller path (same as `controller`) |
| `./run.sh vr-xrt wrist` | optical-wrist 6DoF + dexterous hands; `--no-hands` for wrist only |
| `./run.sh vr-hand` | pick a hand, then the wrist path |
| `./run.sh vr-xrt-service` | start XRoboToolkit PC Service (`stop` to shut down) |
| `./run.sh vr-record` | record `/teleop/*` bags |
| `./run.sh record` / `playback` | interface joint snapshot JSON |

```{admonition} Pico Enterprise vs consumer
:class: note

- Headset SKU notes and hand-tracking steps are documented in [VR Teleop](../../2-how_to/5-teleoperation/6-vr_teleop.md) ({ref}`Hand tracking <vr-hand-tracking>`).
- Pico **Enterprise** supports USB shared networking (USB 网络共享) and uses a **different App** from Pico **consumer**.
```

## 4. Structure

:::{code-block} none
fa-py-libraries/
├── init.sh
├── run.sh
├── release.sh
├── .fa-env.toml
├── scripts/                 # fa-env.sh, vr-bag.sh
├── ros2_robot_interface/
├── ros2-viser/
├── vr_pose_publisher/
└── xr_hand_retarget/
:::

## 5. Subpackages

| Package | Purpose |
|---------|---------|
| ros2_robot_interface | Robot control API |
| ros2-viser | Viser library (start with `./run.sh viser`) |
| vr_pose_publisher | VR tracking bridge |
| xr_hand_retarget | Optical hand landmarks → dexterous-hand `q_des` |

## 6. Related

- [ros2_robot_interface](1-ros2_robot_interface.md)
- [ros2-viser](3-ros2_viser.md)
- [VR Teleop How-To](../../2-how_to/5-teleoperation/6-vr_teleop.md)
