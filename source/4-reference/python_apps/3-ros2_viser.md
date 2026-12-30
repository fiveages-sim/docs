# ros2-viser

ROS 2 3D visualization library built on Viser. Launch it from **fa-py-libraries** (`./run.sh viser`).

**Repository:** [fiveages-sim/ros2-viser](https://github.com/fiveages-sim/ros2-viser)

**README:** [README.md](https://github.com/fiveages-sim/ros2-viser/blob/main/README.md)

## 1. Purpose

- Subscribe to the robot URDF from `/robot_description`
- Show joint states in a Viser 3D view
- Display optional FSM and gripper panels
- Route all ROS 2 I/O through **`ros2_robot_interface`** (the visualizer creates an internal `ROS2RobotInterface`)

## 2. Primary launch (fa-py-libraries)

This is the supported operator path:

```bash
git clone https://github.com/fiveages-sim/fa-py-libraries.git
cd fa-py-libraries
./init.sh all          # Python 3.12 env; installs ros2-viser among other submodules
./run.sh viser
```

Running `./run.sh` with no arguments opens a menu where item 1 is `ros2-viser launch`. See [fa-py-libraries](2-fa_py_libraries.md).

- `lerobot_ros2` and `robot_action_composer` declare an optional PyPI dependency `viser>=0.2`, which installs the upstream `viser` library for the grasp-generation UI.
- Run `ros2-viser` itself with `./run.sh viser` from `fa-py-libraries`.

## 3. Library install (package development)

When working directly on the `ros2-viser` source tree (per the README):

```bash
cd ros2-viser
pip install -e .
```

- Requires `ros2-robot-interface` in the same environment.
- For normal use, run `ros2-viser` from the deploy workspace or `fa-py-libraries`.

## 4. Embedding (README API)

Embed the visualizer with `ROS2ViserVisualizer` and `ROS2ViserConfig`:

```python
from ros2_viser import ROS2ViserVisualizer, ROS2ViserConfig
import time

config = ROS2ViserConfig(
    robot_description_topic="/robot_description",
    joint_states_topic="/joint_states",
    root_node_name="/robot",
    update_rate=30.0,
)
visualizer = ROS2ViserVisualizer(config)
visualizer.start()
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    visualizer.stop()
```

Config fields documented in the README: `robot_description_topic`, `joint_states_topic`, `root_node_name`, `update_rate`, `auto_connect`, `enable_fsm_panel`, `enable_gripper_panel`.

Requirements:

- `/robot_description` and `/joint_states` must be actively published.
- Joint names must match the URDF.

## 5. Related

- [fa-py-libraries](2-fa_py_libraries.md) — primary `./run.sh viser` launcher
- [ros2_robot_interface](1-ros2_robot_interface.md)
