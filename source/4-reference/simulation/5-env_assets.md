# Environment Assets

USD environment and project scenes used with Isaac Sim. These directories sit under `environment/`, alongside `robots/`.

Robot models: [robot_usds](3-robot_usds.md). Start Sim with `./run.sh`, then open the scene USD from `environment/`. Steps: [Isaac Sim](../../2-how_to/2-simulation/4-isaac_sim.md).

## Location in FaSim-Isaac

:::{code-block} none
FaSim-Isaac/
├── robots/                      # robot_usds
└── environment/
    ├── fiveages_env/            # → fiveages-env-usds
    ├── fa-project-usd/          # private project scenes
    ├── artvip-usd/              # ArtVIP components
    ├── labutopia-usd/           # LabUtopia components (private)
    └── ArtVIP/                  # official ArtVIP download (gitignore)
:::

Top-level URLs: [FaSim-Isaac `.gitmodules`](https://github.com/fiveages-sim/FaSim-Isaac/blob/main/.gitmodules). `./init.sh` operation 1 uses `submodules_visibility.conf`. `environment/fa-project-usd` and `environment/labutopia-usd` are marked private, so they stay unchecked until you have access. `environment/artvip-usd` is unlisted, so operation 1 checks it with the public items. The [artvip-usd](https://github.com/fiveages-sim/artvip-usd) GitHub repository is private, so cloning it needs access.

## fiveages_env

**Repository:** [fiveages-sim/fiveages-env-usds](https://github.com/fiveages-sim/fiveages-env-usds) (public)

Shared Isaac scenes and task composition, as described in that [README](https://github.com/fiveages-sim/fiveages-env-usds/blob/main/README.md):

| Directory | Content |
|-----------|---------|
| `static/` | Static parts: tables, boxes, shelves |
| `moveable/` | Small movable objects |
| `articulation/` | Articulated mechanisms such as drawers |
| `background/` | Room and background geometry |
| `tasks/` | Composed task scenes that reference the directories above |

Browse the repository for the current USD files. Open a scene under `environment/fiveages_env/` in Isaac after `./run.sh`.

(fa-project-usd)=

## fa-project-usd

**Repository:** [fa-project-usd](https://github.com/fiveages-sim/fa-project-usd) (private; the link needs access)

Internal project scenes. On `main`, a project is `scene.usd(a)`, `objects/`, and a runnable `env/` ([README](https://github.com/fiveages-sim/fa-project-usd/blob/main/README.md)). Projects may sit at the repository root or under a series directory.

`NavigationLaunch` can point `map` at a `map.yaml` stored in that project, as a path relative to the opened `env/` layer. The node itself is documented under [FaSim-Isaac Navigation](2-fasim_isaac.md#navigation). The public way to run a project directory is [lerobot_ros2 `examples/IsaacSim/README.md`](https://github.com/fiveages-sim/lerobot_ros2/blob/main/examples/IsaacSim/README.md): `motion-generation` with `LEROBOT_ROOT` set. Keep camera rigs in the scene USD.

## ArtVIP and LabUtopia

`environment/artvip-usd` ([artvip-usd](https://github.com/fiveages-sim/artvip-usd)) holds ArtVIP scene components that payload the official dataset. `./init.sh` operation 3 downloads the official data into `environment/ArtVIP/` with `tools/artvip_kitchen.py`. `artvip-usd` stores the USD scene components, and `environment/ArtVIP/` holds the downloaded official dataset locally (git-ignored).

`environment/labutopia-usd` ([labutopia-usd](https://github.com/fiveages-sim/labutopia-usd)) holds LabUtopia components. The repository is private, and FaSim marks the submodule private.

## Creating a custom scene

1. Create the USD scene in Isaac Sim.
2. Put it under `environment/fiveages_env/` or, with access, under [fa-project-usd](https://github.com/fiveages-sim/fa-project-usd) using the `scene` / `objects` / `env` layout on `main`.
3. Start Sim with `./run.sh` and open that file.

## Related

- [robot_usds](3-robot_usds.md)
- [FaSim-Isaac](2-fasim_isaac.md)
- [Isaac Sim how-to](../../2-how_to/2-simulation/4-isaac_sim.md)
- [Isaac Scenes and USD](../../2-how_to/7-synthetic_data/1-isaac_scenes.md) (datagen pipeline)
