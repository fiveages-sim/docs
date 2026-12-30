# Simulation Reference

This section is the reference for the simulation backends and their USD assets. It documents each component, how the components fit together, and the parameters and layouts in the current trees. Step-by-step start, launch, and first checks live in the How-To pages.

- **FaSim** combines NVIDIA Isaac Sim with the same ROS 2 motion control stack used on the real robot, so motion matches hardware while the simulator supplies ground truth.
- **FaSim-Isaac** provides the USD workspace and installs the OmniGraph extensions that start motion control inside Sim and drive a swerve chassis.

## 1. Isaac Sim reading order

Use the pages in this order. Each page covers one layer and links to the detailed sections.

1. **Prepare the machine and start Sim** — [Isaac Sim](../../2-how_to/2-simulation/4-isaac_sim.md): `./init.sh`, `./run.sh`, and the first ROS 2 connection.
2. **Robot USD assets** — [robot_usds](3-robot_usds.md): the `robots/` tree, its git submodules, and public versus private checkout.
3. **FaSim extensions** — [FaSim-Isaac](2-fasim_isaac.md): how the `isaac` / `isaac_sim` hardware keys differ from the Kit extensions, then the [ROS 2 Control extension](2-fasim_isaac.md#3-ros-2-control-extension) and the [swerve extension](2-fasim_isaac.md#4-swerve-extension).
4. **Scenes and project layout** — [Environment assets](5-env_assets.md): public scenes, ArtVIP / LabUtopia components, and private project USD.
5. **Run, check, and debug** — [When it fails](../../2-how_to/2-simulation/4-isaac_sim.md#when-it-fails) on the How-To page. For Clock and TF, see {ref}`Clock <fasim-clock>` and {ref}`TF <fasim-tf>` in the FaSim-Isaac reference.

Isaac Sim is the recommended backend. Gazebo remains available as an alternative: [Gazebo](1-gazebo.md), with steps in [Gazebo Simulation](../../2-how_to/2-simulation/3-gazebo_sim.md).

Isaac Sim **datagen** (USD → orchestration → LeRobot export): [Synthetic Data](../../2-how_to/7-synthetic_data/0-index.md).

## 2. In This Section

```{toctree}
:maxdepth: 1

2-fasim_isaac
3-robot_usds
5-env_assets
1-gazebo
```

## 3. Quick Comparison

Isaac Sim is the recommended path. The table below compares Isaac Sim with the Mock and Gazebo backends.

| Aspect | Mock | Gazebo | Isaac |
|--------|------|--------|-------|
| Physics | No | Yes | Yes (PhysX or Newton, chosen in `./run.sh`) |
| Rendering | RViz only | Basic | Photorealistic |
| Setup | None | `apt install` | FaSim-Isaac `./init.sh` + `./run.sh` |
| Speed | Real-time | ~Real-time | Configurable |
| USD support | No | No | Native |

```{admonition} Isaac Sim Requirements
:class: warning

- Isaac Sim integration uses **FaSim-Isaac** (`./init.sh`, `./run.sh`).
- Default path is `ISAACSIM_DIR` (`~/isaacsim`).
- The optional ROS 2 overlay version comes from FaSim config / the init menu.
- See [FaSim-Isaac](2-fasim_isaac.md).
```
