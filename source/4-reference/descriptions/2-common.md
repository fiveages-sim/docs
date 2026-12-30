# robot-descriptions-common

Shared grippers, dexterous hands, sensor models, and **`robot_common_launch`**. Under the [robot_descriptions](https://github.com/fiveages-sim/robot_descriptions) umbrella, this repo is the **`common`** submodule.

**Repository:** [fiveages-sim/robot-descriptions-common](https://github.com/fiveages-sim/robot-descriptions-common)

```{admonition} Source of truth
:class: important

- Repo inventory / xacro include / launch file list: [README.md](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/README.md)
- Launch args / profile merge / `hardware:=`: [`robot_common_launch/README.md`](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/robot_common_launch/README.md)
- GitHub Release `.deb`: [README.deb.md](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/README.deb.md)
- Package names are the folder names in the repository tree.
```

Attach an end-effector with the `type`, `left_type`, and `right_type` launch arguments (see below).

## 1. Layout

Folders on `main` (browse the repo):

:::{code-block} none
common/                          # umbrella checkout path
├── gripper/                     # one ROS package per brand
├── dexhands/
├── sensor_models/               # single package: meshes + URDF
├── component_models/            # single package: shared component meshes + xacro
└── robot_common_launch/
    ├── config/                  # RViz, Nav2, …
    ├── launch/
    ├── worlds/
    └── xacro/
:::

The `dexhands/` directory also contains `xhand1_description` and `ruiyan_description`.

## 2. Grippers (`gripper/`)

From the [repo README](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/README.md):

| Brand | Package | Models |
|-------|---------|--------|
| ChangingTek | `gripper/changingtek_description` | AG2F90-C, AG2F120S |
| DH | `gripper/dh_description` | PGC_140_50 |
| Robotiq | `gripper/robotiq_description` | 2F-85 |
| Inspire | `gripper/inspire_description` | EG2-4C2 (hands RH56E2 / RH56F2 live here too) |
| Jodell | `gripper/jodell_description` | RG75-300 |
| Hitbot | `gripper/hitbot_description` | Z-EFG-100 |
| Eincinx | `gripper/eincinx_description` | EPGI180 |
| Marvin | `gripper/marvin_gripper_description` | marvin_gripper, marvin_gripper45 |

Each gripper package includes URDF/xacro, meshes, ros2_control configs, and mount configs.

## 3. Dexterous hands (`dexhands/`)

| Brand | Package | Models |
|-------|---------|--------|
| BrainCo | `dexhands/brainco_description` | REVO1, REVO2 |
| LinkerHand | `dexhands/linkerhand_description` | O6, O7, L6, L10 |
| Inspire | `gripper/inspire_description` | RH56E2, RH56F2 |
| OyMotion | `dexhands/oymotion_description` | RoHand Gen2 |
| FreeDom | `dexhands/freedom_description` | V1, V2 |
| TheoHand | `dexhands/theohand_description` | STD16A |
| Wuji | `dexhands/wuji_description` | Hand2, Beta2 |

## 4. Sensors (`sensor_models/`)

URDF and meshes are included for:

- Intel RealSense D405
- Intel RealSense D435
- Orbbec Dabai
- Livox Mid-360

## 5. Use a component from xacro

README example (Robotiq). Copy an **existing** include from a real `{robot}_description`:

:::{code-block} xml
<xacro:include filename="$(find robotiq_description)/xacro/gripper.xacro"/>

<xacro:robotiq_gripper
  parent="arm_link_6"
  name="gripper">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:robotiq_gripper>
:::

## 6. `robot_common_launch`

Cross-robot launch entry, xacro mappings, and **machine profile** YAML (`robot_profile:=`). Downstream visualization, `controller_manager`, and controller packages generate `robot_description` and planning URDF through this API.

```{admonition} Mechanism
:class: note

`robot_profile:=/path/to/profile.yaml` → `load_robot_profile` / `normalize_robot_profile` → `build_xacro_mappings` (or `build_visualization_xacro_mappings`) → xacro → `robot_description` / planning URDF.

Implementation: [`launch_arg_utils.py`](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/robot_common_launch/robot_common_launch/common/launch_arg_utils.py). Any launch that forwards `robot_profile` (e.g. `create_robot_profile_launch_arguments()`) uses the same path.
```

### 6.1 Merge priority

**Launch CLI > `robot_profile` YAML > xacro defaults**

| YAML section | When `robot_profile:=` is set | Notes |
|--------------|-------------------------------|-------|
| `platform` | Always | Chassis / dual-arm kit / `variant` / `chassis_joints_movable` → xacro |
| `defaults.end_effectors` | Only if `use_profile_eef:=true` (**default**) | End-effector keys; turn off to force CLI `type` / `left_type` / `right_type` |
| `defaults.ft` | Always | Force-torque; **not** gated by `use_profile_eef` |
| `defaults.tcp_offset` | Always | Virtual tip offset; expressions evaluated before mappings |
| `hardware` | Only `hardware:=real` | Real-robot xacro (serial, `arm_ctrl_mode`, …) |
| `control.patch` | Always | Deep-merged into ros2_control config |

Profile schema (README):

:::{code-block} none
platform:
  chassis: <key>
  arms: <key>                 # dual-arm kit; {key}_description or a _vN suffix
  variant: <key>
  chassis_joints_movable: "true"|"false"

defaults:
  end_effectors:
    type: <eef_key>            # symmetric; or write left / right
:::

### 6.2 End-effectors (`type` / `left_type` / `right_type`)

| Argument | Meaning |
|----------|---------|
| `type` | Symmetric end-effector key, **or** arm topology `left` / `right` / `dual`. Topology does **not** expand into `left_type` / `right_type`. |
| `left_type` / `right_type` | Per-side EEF keys. `create_eef_side_launch_arguments()` description examples: `rg75`, `ag2f90_c`, `linkerhand_o7`. Use together for asymmetric setups; **do not pass `type:=`** then. |
| `use_profile_eef` | Apply `defaults.end_effectors` from the profile (default `true`) |
| `robot_profile` | Path to a machine-profile YAML |

- Default: `use_profile_eef:=true` applies profile `defaults.end_effectors`.
- Set **`use_profile_eef:=false`** to ignore `defaults.end_effectors` and force CLI `type` / `left_type` / `right_type`, while keeping `platform`, `ft`, and `tcp_offset` from the profile.

README example (CLI EEF, profile still used for the rest):

:::{code-block} bash
ros2 launch <pkg> <file>.launch.py \
  robot_profile:=/path/to/machine_profile.yaml \
  use_profile_eef:=false \
  left_type:=rg75 right_type:=linkerhand_o7
:::

### 6.3 Force-torque and TCP offset

These settings apply independently of `use_profile_eef`.

| Argument | Meaning |
|----------|---------|
| `ft` / `left_ft` / `right_ft` | Force-torque keys; override profile `defaults.ft` |
| `tcp_offset_xyz` / `tcp_offset_rpy` | Symmetric TCP offset |
| `left_tcp_offset_*` / `right_tcp_offset_*` | Per-side TCP offset |

- Profile `defaults.ft.type` accepts `none`, `kwr75_485`, or `kwr75_usb` (or per-side `left` / `right`).
- `end_effectors`, `ft`, and `tcp_offset` all accept a symmetric key that expands to both sides; a missing side falls back to the symmetric value.
- TCP strings (`${PI/2}`, `pi/2`, `radians(90)`, numbers) are evaluated **before** xacro, and an expression that fails to evaluate raises an error.
- Virtual tip requires `left_ee_frame` / `right_ee_frame` in `control.patch` (or controller params), such as `left_tcp_offset`.

:::{code-block} bash
ros2 launch robot_common_launch humanoid.launch.py robot:=<robot_name> \
  robot_profile:=/path/to/machine_profile.yaml \
  ft:=kwr75_485 \
  tcp_offset_rpy:="0 0 ${PI/2}"
:::

### 6.4 Platform slots (`chassis` / `arms` / `variant` / `chassis_joints_movable`)

From the [`robot_common_launch` README](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/robot_common_launch/README.md) (platform slots):

- **Resolution priority:** **CLI > profile `platform.*` > that robot’s `xacro/robot.xacro` default**.
- **Empty string:** omits the argument when calling xacro.

| Argument | Role |
|----------|------|
| `chassis` | Chassis model (robot-specific) |
| `arms` | Swappable dual-arm kit. Does **not** merge `config/ros2_control/{arms}.yaml` (that overlay is `variant`) |
| `variant` | Platform variant (appearance, column, …). May merge `config/ros2_control/{variant}.yaml` if the file exists |
| `chassis_joints_movable` | Whether chassis joints are movable (`true` / `false`) |

Declaration helpers:

- `create_platform_launch_arguments()` declares `chassis`, `arms`, and `chassis_joints_movable` on humanoid, `component`, and OCS2 `full_body`, `split_body`, and `demo` launches. Bare manipulator launches omit that set.
- `create_robot_profile_launch_arguments()` declares `variant`.

README examples:

:::{code-block} bash
ros2 launch robot_common_launch humanoid.launch.py robot:=fiveages_w1 arms:=ar5_ccs
ros2 launch robot_common_launch humanoid.launch.py robot:=fiveages_w2r arms:=ar5_srs
:::

### 6.5 ros2_control config merge

[`load_robot_config`](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/robot_common_launch/robot_common_launch/common/robot_utils.py):

:::{code-block} none
common.yaml
  → <type>.yaml / ros2_controllers.yaml
  → {variant}.yaml          # opt-in: config/ros2_control/<variant>.yaml
  → EEF compose (if any)
  → {hardware}.yaml         # opt-in: config/ros2_control/<hardware>.yaml
  → control.patch (profile)
:::

The `{hardware}.yaml` overlay is applied **after** end-effector composition, preserving gripper keys added by `{hardware}.yaml`.

How `<type>.yaml` is chosen:

- **Symmetric** EEF (`type` only, or `left_type` equals `right_type`): `<type>.yaml` is used when that file exists; otherwise `ros2_controllers.yaml`.
- **Asymmetric** (`left_type` ≠ `right_type`): the base file is `ros2_controllers.yaml`, followed by **EEF compose** from [`eef_control_registry.yaml`](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/robot_common_launch/config/eef_control_registry.yaml) and per-side templates (`control_compose.py`).

`hardware:=` selects the ros2_control hardware plugin through [`simulation_hardware.xacro`](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/robot_common_launch/xacro/ros2_control/simulation_hardware.xacro). Accepted values are `mock_components`, `gz`, `isaac`, `isaac_sim`, `motrix_sim`, and `real`:

| `hardware:=` | Plugin |
|--------------|--------|
| `mock_components` | `mock_components/GenericSystem` |
| `gz` | `gz_ros2_control/GazeboSimSystem` |
| `isaac` | `topic_based_ros2_control/TopicBasedSystem` (topic bridge `/isaac/joint_*`) |
| `isaac_sim` | `isaacsim_ros2_control/IsaacSimSystem` (in-process) |
| `motrix_sim` | `motrix_ros2_control/MotrixSystem` (in-process MotrixSim) |
| `real` | The robot's own real-hardware block |

- **`isaac_sim`:** FaSim sets it from `ROS2ControlLaunch`. It can reuse `isaac.yaml` (`emit_control` passes `hardware_yaml=isaac`).
- **Simulation time:** `use_sim_time` defaults to `true` for `gz`, `isaac`, `isaac_sim`, and `motrix_sim`.
- **Overlays:** `{hardware}.yaml` is merged when the file exists.
- **Profile `hardware:` block:** serial, `arm_ctrl_mode`, and similar keys in a machine profile form a separate layer and apply when `hardware:=real`.

### 6.6 Launch entries

Launch files under `robot_common_launch/launch/`:

| Purpose | Launch files |
|---------|--------------|
| Visualization | `visualize/visualize.launch.py`, `visualize/humanoid.launch.py`, `visualize/manipulator.launch.py`, `visualize/gripper.launch.py`, `visualize/hand.launch.py`, `visualize/component.launch.py` |
| Control | `control/controller_manager.launch.py`, `control/diff_drive.launch.py`, `control/cartesian_controller.launch.py`, `control/hardware_visualize.launch.py` |
| Manipulation | `manipulation/manipulator_ocs2.launch.py`, `manipulation/humanoid_ocs2.launch.py` |
| Navigation | `navigation/navigation.launch.py`, `navigation/cartographer.launch.py`, `navigation/navigation_cartographer.launch.py`, `navigation/navigation_slam.launch.py`, `navigation/navigation_isaac_gt.launch.py`, `navigation/amr_rctk.launch.py` |

`navigation_isaac_gt.launch.py` is the default Nav2 launch cited by [robot_action_composer ROS2_STACK.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/ROS2_STACK.md).

`robot_common_launch` README invoke table (same package; build and source first):

:::{code-block} bash
colcon build --packages-up-to robot_common_launch --symlink-install
source install/setup.bash
:::

| Scene | Launch |
|-------|--------|
| Visualization | `visualize.launch.py` / `humanoid.launch.py` / `manipulator.launch.py` |
| Gripper / hand | `gripper.launch.py` / `hand.launch.py` |
| Component | `component.launch.py` |
| Controller manager | `controller_manager.launch.py` |
| Navigation | `navigation*.launch.py` |

Repo README examples:

:::{code-block} bash
ros2 launch robot_common_launch gripper.launch.py
ros2 launch robot_common_launch manipulator_ocs2.launch.py
ros2 launch robot_common_launch navigation_slam.launch.py
:::

OCS2 `demo`, `split_body`, and `full_body` also declare the first-class EEF and profile arguments via `create_robot_profile_launch_arguments()` and `create_platform_launch_arguments()`.

## 7. GitHub Release `.deb`

- **Package:** `ros-jazzy-robot-descriptions-common` (distributed as a GitHub Release `.deb`)
- **Workflow:** [`.github/workflows/build-common-deb.yml`](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/.github/workflows/build-common-deb.yml)
- **Rules:** [README.deb.md](https://github.com/fiveages-sim/robot-descriptions-common/blob/main/README.deb.md)

**Primary installation path** (in `open-deploy-ws` or `fa-deploy-ws`):

- Run `./init_repo.sh` and choose `d` for common, or
- Run `./scripts/install_core_debs.sh --only common`.

README.deb.md example:

:::{code-block} bash
gh release download pre-release --repo fiveages-sim/robot-descriptions-common --pattern '*_amd64.deb'
sudo dpkg -i ros-jazzy-robot-descriptions-common_*.deb
:::

## 8. Related

- [robot_descriptions](1-robot_descriptions.md) — umbrella path `common`
- [Switch Robot](../../2-how_to/1-basic_operations/2-switch_robot.md)
- [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md)
- [ocs2_arm_controller](../controllers/2-ocs2_arm_controller.md)
- [Naming Conventions](../../3-concepts/3-naming_conventions.md)
