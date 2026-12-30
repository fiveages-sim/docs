# robot_usds

USD robot asset superproject for Isaac Sim. In FaSim-Isaac, this tree is the `robots/` submodule.

**Repository:** [fiveages-sim/robot_usds](https://github.com/fiveages-sim/robot_usds)

Folder names use the English brand identifiers listed in [README_zh-CN.md §3.1](https://github.com/fiveages-sim/robot_usds/blob/main/README_zh-CN.md#31-中文简称与英文标识对照), such as **FiveAges**, **Galbot**, **ARX**, **HighTorque** / Panthera, and **Dobot**.

The [upstream README](https://github.com/fiveages-sim/robot_usds/blob/main/README.md) contains the gallery and the full model list. This page records how the tree is checked out and which paths are git submodules.

## 1. Purpose

`robot_usds` holds the robot USD models used in Isaac Sim, including in-tree brand folders and a small set of git submodules. Environment and project scenes sit beside it under FaSim `environment/`. See [Environment assets](5-env_assets.md).

## 2. Checkout

**Primary path** (inside FaSim-Isaac):

1. Run `./init.sh` operation 1 to initialize `robots/` according to `submodules_visibility.conf`.
2. Start Sim with `./run.sh`.
3. Open the USD from `robots/` or from a scene under `environment/`.

See [Isaac Sim](../../2-how_to/2-simulation/4-isaac_sim.md) for the full steps.

`submodules_visibility.conf` on FaSim-Isaac `main` marks:

| Path under `robots/` | Visibility in FaSim | GitHub remote |
|----------------------|---------------------|---------------|
| `humanoid/FiveAges/Gen1` | public | [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds) (public) |
| `humanoid/FiveAges/Gen2` | public | [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds) (public) |
| `humanoid/FiveAges/Gen3` | private | [fiveages-gen3-robot-usds](https://github.com/fiveages-sim/fiveages-gen3-robot-usds) (private; needs access) |
| `humanoid/Galbot` | public | [galbot-usds](https://github.com/fiveages-sim/galbot-usds) |
| `humanoid/Ubtech` | private | [ubtech-usds](https://github.com/fiveages-sim/ubtech-usds) (needs access) |

- Public rows start checked in operation 1.
- Private rows stay unchecked until you have access to open them.
- A later run adds only the rows you check.

:::{admonition} Manual fallback
:class: note

Use a standalone clone only for setups outside FaSim. After a plain clone, initialize the empty submodule directories at the paths in `.gitmodules`:

:::{code-block} bash
git clone https://github.com/fiveages-sim/robot_usds.git
cd robot_usds
git submodule update --init
:::

- To initialize one public gitlink (for example, Gen2), run: `git submodule update --init humanoid/FiveAges/Gen2`.
- For standalone `robot_usds` setups, put `environment/fiveages_env` next to this tree so scene USDs can reference it ([environment README note](https://github.com/fiveages-sim/robot_usds/blob/main/README.md)).
:::

(robot-usds-submodules)=

## 3. Git submodules

`robot_usds/.gitmodules` on `main` defines the following USD remotes:

- Each gitlink has `branch = main`.
- The superproject pins a specific commit; `git submodule update` checks out that revision.

| Path | Repository | What is in the public tree |
|------|------------|----------------------------|
| `humanoid/FiveAges/Gen1` | [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds) | W1 / Gen1 (public) |
| `humanoid/FiveAges/Gen2` | [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds) | Public Gen2 assets: W2 / S2 (`W2/`, `S2/`, `components/`), including the W2R and S2R payloads (`W2/payloads/Robot/fiveages_w2r.usda`, `S2/payloads/Robot/fiveages_s2r.usda`). |
| `humanoid/FiveAges/Gen3` | [fiveages-gen3-robot-usds](https://github.com/fiveages-sim/fiveages-gen3-robot-usds) | Gen3 (private remote; needs access) |
| `humanoid/Galbot` | [galbot-usds](https://github.com/fiveages-sim/galbot-usds) | Galbot mobile manipulator USD |
| `humanoid/Ubtech` | [ubtech-usds](https://github.com/fiveages-sim/ubtech-usds) | Ubtech humanoid USD (private remote; needs access) |

- URDF and deployment for FiveAges robots: [FiveAges robot descriptions](../descriptions/4-fiveages_umbrella.md).
- Gen1 and Gen2 under `humanoid/FiveAges/` are wheeled-arm USD models.

To view the pinned commit or update one submodule (example: Galbot):

:::{code-block} bash
cd robot_usds
git submodule status
git submodule update --remote humanoid/Galbot
# or pin: cd humanoid/Galbot && git checkout <commit> && cd ../.. && git add humanoid/Galbot
:::

Prefer FaSim `./init.sh --update` when you work inside the Isaac workspace.

## 4. In-tree categories

Remaining assets live directly in the superproject under these category roots on `main`:

| Directory | Content |
|-----------|---------|
| `humanoid/` | Humanoid and wheeled-arm USD, including the FiveAges, Galbot, and Ubtech gitlinks above, and in-tree brands such as Dyna Taku (`humanoid/Dyna/Taku`) |
| `manipulators/` | Arm models |
| `mobile_base/` | Chassis models, including Linkhou S2 (`mobile_base/Linkhou/S2_V1`) |
| `mobile_manipulator/` | Mobile + arm (singular directory name) |
| `grippers/` | Gripper USD |
| `dexhands/` | Dexterous-hand USD |
| `suction_cup/` | Suction-cup USD |
| `components/` | Shared wheels and fixtures |
| `sensors/` | Camera, lidar, and related models |

- Full product list: [robot_usds README §3](https://github.com/fiveages-sim/robot_usds/blob/main/README.md).
- Swerve graph examples used by the FaSim steering extension: [Swerve extension](2-fasim_isaac.md#4-swerve-extension).

## 5. Related

- [FaSim-Isaac](2-fasim_isaac.md)
- [Environment assets](5-env_assets.md)
- [Isaac Sim how-to](../../2-how_to/2-simulation/4-isaac_sim.md)
