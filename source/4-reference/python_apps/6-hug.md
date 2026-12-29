# HUG

Human grasp inference for manipulation.

```{admonition} Access Required
:class: warning

This package requires private repository access.
```

**Repository:** [fiveages-sim/HUG](https://github.com/fiveages-sim/HUG) (private)

## Purpose

HUG predicts human hand grasps in MANO form for a selected object in a single RGB-D image. In the [lerobot_ros2](4-lerobot_ros2.md) grasp pipeline, HUG outputs the MANO wrist pose and 21 hand landmarks, and retargeting turns those landmarks into robot hand joint angles.

## Installation

HUG is an optional submodule of lerobot_ros2 at `submodules/hug`. It runs in its own Python 3.10 environment (`submodules/hug/.venv`), separate from the parent `.venv`.

From the lerobot_ros2 root:

```bash
cd lerobot_ros2
./init.sh all-grasp
```

`./init.sh all-grasp` initializes `submodules/hug` and runs `./init.sh hug-env`, which creates the Python 3.10 environment with `submodules/hug/scripts/setup_uv.sh`.

The HUG weights and the MANO model are stored outside git:

- Weights: `source submodules/hug/.venv/bin/activate && bash submodules/hug/scripts/download_assets.sh` writes `submodules/hug/checkpoints/hug_full.safetensors`.
- MANO: register at [MANO](https://mano.is.tue.mpg.de/), download the models, and place them so that `submodules/hug/assets/mano_models/models/MANO_RIGHT.pkl` exists.

Setup details: [docs/HUG_SUBMODULE.md](https://github.com/fiveages-sim/lerobot_ros2/blob/main/docs/HUG_SUBMODULE.md) in lerobot_ros2.

## Usage

Run inference from the HUG environment. The interactive app lets you click an object to predict a grasp:

```bash
cd submodules/hug
source .venv/bin/activate
bash scripts/run_app.sh
```

For your own captures, put `rgb.png`, a 16-bit `depth.png` in millimeters, and `intrinsics.txt` in one folder, then run:

```bash
python -m hug.prepare_inputs --dataset-path data/custom
python -m hug.app --checkpoint-path checkpoints/hug_full.safetensors --dataset-path data/custom --save-pred
```

## Integration

Used with [lerobot_ros2](4-lerobot_ros2.md) and [robot_action_composer](5-robot_action_composer.md) for grasp inference in `grasp-generation` and the `dex_hand.auto_grasp` skill.

## Related

- [lerobot_ros2](4-lerobot_ros2.md)
- [wuji-retargeting](7-wuji_retargeting.md)
