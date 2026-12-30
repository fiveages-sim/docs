# robot_action_composer

Motion generation and **task_queue** YAML orchestration: a skill registry turns YAML blocks into **`StageTarget`** sequences and runs them through **`ROS2RobotInterface`**. LeRobot dataset recording is available as an optional `[recording]` extra.

**Repository:** [fiveages-sim/robot_action_composer](https://github.com/fiveages-sim/robot_action_composer) `main` branch.

**README:** [README.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/README.md)

Tasks are defined in YAML by referencing **registered skill names** (`task_queue` → `skill`). Full parameter docs: [docs/SKILLS_REFERENCE.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/SKILLS_REFERENCE.md).

## 1. Purpose

In the [lerobot_ros2](4-lerobot_ros2.md) monorepo this package:

- **Motion layer (`motion_generation`)** — turns task geometry and robot constraints into `StageTarget` sequences and executes them via `ROS2RobotInterface` (Cartesian, dual-arm sync, MoveJ, and so on).
- **Orchestration layer (`task_runtime`)** — runs a `task_queue` (YAML block list) through the skill registry and runtime context; merges `skill_defaults` / `skill_params`.
- **Around the edges** — Isaac Sim entity poses, sim reset, optional LeRobot recording.

Low-level control and navigation run in the OCS2 / MPC controllers and Nav2 servers, which the package reaches over ROS 2 through `ROS2RobotInterface` (`ctx.interface`).

## 2. Requirements

Same baseline as the lerobot_ros2 monorepo README:

- **Python 3.12**
- **ROS 2 Jazzy**, with the matching `install/setup.bash` (or overlay) sourced so `rclpy` comes from that distro

## 3. Installation

Typical path is from a **lerobot_ros2** checkout (composer is `submodules/robot_action_composer`):

:::{code-block} bash
./init.sh all-motion          # interface + robot_action_composer (NumPy 1.x)
./init.sh all-grasp           # optional dexterous hand (still NumPy 1.x)
# recording / inference, separate env:  ./init.sh install-lerobot
:::

`./init.sh all-motion` creates the env and installs the two local packages. Optional extras named in composer `pyproject.toml`:

- `[recording]` — LeRobot / `lerobot_robot_ros2`
- `[grasp]` — upstream PyPI `viser>=0.2` for the `grasp-generation` UI

Console scripts after install: `motion-generation`, `ros2-stack`, `grasp-generation`, `check-isaac-pose`, `check-robot-status`.

:::{admonition} Manual fallback
:class: note

Run from the monorepo root after activating the env:

- Prefer **uv** and **`--no-deps`** to keep the ROS 2 `rclpy` installation untouched by PyPI.
- Inside the project venv only (system `pip` hits PEP 668), the composer README also shows `pip install -e submodules/ros2_robot_interface` followed by `pip install -e submodules/robot_action_composer`.

:::{code-block} bash
uv pip install -e submodules/ros2_robot_interface --no-deps
uv pip install -e submodules/robot_action_composer --no-deps
uv pip install "viser>=0.2"   # optional; grasp-generation UI
:::
:::

## 4. Layers

**`motion_generation`** — what each motion segment looks like and how it is sent.

- `sequence/` — `StageTarget` / `ArmTarget` / `ArmStage`, builders such as `build_single_arm_pick_sequence`, and `execute_stage_sequence` (calls `ROS2RobotInterface`, wait-for-arrival, gripper timing).
- `tasks/` — geometry wrappers on top of that (handover, bimanual carry, parallel pick, drawer, pick/place, MoveJ return used by dataset recording).

**`task_runtime`** — which skills run, in what order, with which merged params.

- `runner.run_task_queue` — connect → FSM → optional env reset → `QueueRuntimeContext` → each `task_queue` block (`ParallelSpec` allowed) → `get_skill` → `execute_stage_sequence`.
- `registry.py` — `register_skill(name, fn)` / `get_skill(name)`; unknown names raise `KeyError` listing registered skills.
- Each skill: `(ctx, params) -> (list[StageTarget], ExecutionMeta)`. Blocks with no Cartesian stages return an empty list (pure nav, pure MoveJ, side-effect-only).

YAML discovery scans `task_configs/**/*.yaml` and `robots/*/` (optional vendor grouping `robots/<Vendor>/<Robot>/`). See [docs/TASK_CONFIG_YAML.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/TASK_CONFIG_YAML.md) and [docs/ROBOT_CONFIG.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/ROBOT_CONFIG.md).

## 5. Skills (registered names)

YAML blocks set `skill:` to a **registered name**. Categories (examples from the README index; parameters live in SKILLS_REFERENCE):

| Category | Example skills |
|----------|----------------|
| Single arm | `single_arm.pick`, `single_arm.place`, `single_arm.move_to_pose`, `single_arm.move_relative`, `single_arm.move_to_object`, `single_arm.goto_cache_pose`, `single_arm.drawer.pull_open`, `single_arm.drawer.close_push` |
| Dual arm | `dual_arm.carry`, `dual_arm.parallel_pick`, `dual_arm.handover`, `dual_arm.place`, `dual_arm.bimanual_align`, `dual_arm.goto_cache_pose` |
| Dexterous hand | `dex_hand.auto_grasp` (optional; needs the grasp extra) |
| Navigation | `nav.navigate_to_pose`, `nav.navigate_to_object`, `nav.navigate_relative`, `nav.send_nav_goal`, `nav.wait_nav_arrived` |
| Joint | `joint.movej_to_config`, `joint.goto_cached_joints` |
| Session / robot / env | `session.scratch_put`, `robot.cache_ee_pose`, `robot.cache_joint_state`, `robot.send_mode_command`, `env.randomize_object_local_xyz` |

Full list, defaults, and YAML examples: [docs/SKILLS_REFERENCE.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/SKILLS_REFERENCE.md).

## 6. CLI pointers

Run from a workspace that contains `robots/` (the README uses `examples/IsaacSim` in the lerobot_ros2 tree). Flags below are from the composer README; see that file for the full set.

:::{code-block} bash
# Task queue
motion-generation
motion-generation --robot fiveages_w2 --task-key navigate_and_dex_grasp --scene apple
motion-generation --lang zh

# ROS 2 stack (see docs/ROS2_STACK.md)
ros2-stack launch --robot fiveages_w2 --group dex_hand
ros2-stack status --robot fiveages_w2
ros2-stack logs --robot fiveages_w2 -f
ros2-stack stop --robot fiveages_w2

# Interactive grasp-generation UI
grasp-generation serve --robot fiveages_w2 --workspace .

# Isaac Sim entity pose (needs /get_entity_state)
check-isaac-pose /World/FiveAges_W2/base_link

# Current joints / EE pose (pasteable into YAML)
check-robot-status --robot fiveages_w2 --workspace .
:::

`motion-generation` defaults and state:

- Default `workspace_dir`: current working directory.
- Language precedence: `--lang` > `MOTION_GENERATION_LANG` > `.motion_last.json` > system `LANG`.
- Saved preferences (such as `ensure_ros2_stack`): workspace-root `.motion_last.json` (gitignored).

## 7. End-effector frames

[`stages_in_command_ee_frame`](https://github.com/fiveages-sim/robot_action_composer/blob/main/robot_action_composer/task_runtime/placement/frames.py) rewrites a stage pose into the link OCS2 is tracking. Frame selection depends on `robot.yaml`:

- **Without `ee_tip`** — reads live TF from `ee_target_frame` to `ee_command_frame`. Public G1D ([`robot.yaml`](https://github.com/fiveages-sim/lerobot_ros2/blob/main/examples/IsaacSim/robots/Unitree/G1D/robot.yaml)) goes from `{arm}_eef` to `{arm}_tcp`.
- **With `ee_tip`** — walks the USD chain from the tip prim to its parent (`tip_prim` to `parent_prim`), then can apply a live TF from that parent frame to `ee_command_frame`. On W2, OCS2 usually tracks `{arm}_eef` (distinct from `{arm}_tcp`).
- **Empty frame names** — leave the pose unchanged.

## 8. In-repo docs (`main`)

Package docs for parameters and CLI (follow these for the full list):

| Doc | Content |
|-----|---------|
| [docs/SKILLS_REFERENCE.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/SKILLS_REFERENCE.md) | Per-skill parameters, defaults, YAML examples |
| [docs/TASK_CONFIG_YAML.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/TASK_CONFIG_YAML.md) | Task YAML shape, `skill_defaults` / `skill_params`, load/merge |
| [docs/ROBOT_CONFIG.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/ROBOT_CONFIG.md) | `robot.yaml` / `lerobot_config.py` and `robots/` layout |
| [docs/ROS2_STACK.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/ROS2_STACK.md) | Scene-level control/nav launch (`.meta/ros2_stack.yaml`, `ros2-stack`) |
| [docs/GRASP_GENERATION.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/GRASP_GENERATION.md) | Grasp-generation UI and smoke |

Isaac Sim env / USD / workspace steps, when present, are in the monorepo `examples/IsaacSim/README.md`.

## 9. Related

- [lerobot_ros2](4-lerobot_ros2.md)
- [ros2_robot_interface](1-ros2_robot_interface.md)
- [Python Interface How-To](../../2-how_to/3-programming/5-python_interface.md)
- [Synthetic Data](../../2-how_to/7-synthetic_data/0-index.md) — pipeline story for Isaac datagen
