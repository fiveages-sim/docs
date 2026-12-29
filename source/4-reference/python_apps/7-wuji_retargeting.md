# wuji-retargeting

Hand pose retargeting for Wuji hands.

**Repository:** [fiveages-sim/wuji-retargeting](https://github.com/fiveages-sim/wuji-retargeting) (company mirror of [wuji-technology/wuji-retargeting](https://github.com/wuji-technology/wuji-retargeting))

## Purpose

wuji-retargeting maps human hand keypoints to Wuji Hand joint angles. It takes 21 MediaPipe-ordered keypoints `(21, 3)` and returns 20 joint angles `(20,)` through an optimization-based `Retargeter`.

In the [lerobot_ros2](4-lerobot_ros2.md) grasp pipeline, [HUG](6-hug.md) outputs MANO landmarks, and retargeting converts them to the joint angles sent to the hand controller. The reference hand is Wuji Hand2.

## Installation

The repository is registered as the optional submodule `submodules/wuji-retargeting` in lerobot_ros2. Runtime retargeting in the grasp pipeline uses the PyPI package `wuji-sdk`, which `./init.sh install-grasp` (or `./init.sh all-grasp`) installs into the lerobot_ros2 environment:

```bash
cd lerobot_ros2
./init.sh all-grasp
```

The submodule is initialized without its nested MuJoCo repositories (`mujoco-sim`, `wuji-description`). Those are only needed to tune the open-source algorithm.

To work on the wuji-retargeting package itself, install it inside a project virtual environment:

```bash
git clone https://github.com/fiveages-sim/wuji-retargeting.git
cd wuji-retargeting
pip install -e .
```

## Usage

Load a `Retargeter` from a YAML config and retarget keypoints:

```python
from wuji_retargeting import Retargeter

retargeter = Retargeter.from_yaml("example/config/adaptive_analytical_wuji_glove_right.yaml", "right")
qpos = retargeter.retarget(keypoints)  # keypoints: (21, 3) -> qpos: (20,)
```

Example configs are under `example/config/`.

## Runtime integration (`wuji-sdk`)

For runtime retargeting in lerobot_ros2, use `wuji-sdk`:

```python
from wuji_sdk import Handedness, HandModel, RetargetSession

session = RetargetSession.for_hand(HandModel.WujiHand2, side=Handedness.Right)
q = session.step(keypoints_21x3)  # -> (20,)
```

Details: [docs/WUJI_RETARGETING.md](https://github.com/fiveages-sim/lerobot_ros2/blob/main/docs/WUJI_RETARGETING.md) in lerobot_ros2.

## Related

- [lerobot_ros2](4-lerobot_ros2.md)
- [HUG](6-hug.md)
- [wuji_glove_teleop](../teleop/5-wuji_glove.md)
- [wuji-ros2-control](../teleop/7-wuji_hand_hi.md)
