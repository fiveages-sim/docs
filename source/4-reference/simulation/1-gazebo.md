# Gazebo Harmonic

Physics simulation with Gazebo.

## 1. Installation

```bash
sudo apt install ros-jazzy-gz-*
```

## 2. Usage

### 2.1 Launch

```bash
ros2 launch ocs2_arm_controller demo.launch.py hardware:=gz
```

### 2.2 Parameters

| Parameter | Values | Description |
|-----------|--------|-------------|
| `hardware` | `gz` | Use Gazebo backend |
| `world` | World key | Gazebo world (default `dart`) |

## 3. Features

### 3.1 Physics

- Rigid body dynamics
- Contact simulation
- Joint dynamics

### 3.2 Sensors

- Camera simulation
- Depth sensors
- Force-torque sensors

## 4. Worlds

The default world includes a ground plane. To launch a custom world:

```bash
ros2 launch ocs2_arm_controller demo.launch.py hardware:=gz world:=<world>
```

## 5. Integration

### 5.1 ros2_control Bridge

`gz_ros2_control` bridges Gazebo physics to ROS 2:

```xml
<ros2_control name="GazeboSystem" type="system">
  <hardware>
    <plugin>gz_ros2_control/GazeboSimSystem</plugin>
  </hardware>
</ros2_control>
```

### 5.2 Topics

Gazebo publishes the following ROS 2 topics:

- `/joint_states` — Joint feedback
- `/clock` — Simulation time
- Sensor topics as configured

## 6. Debugging

### 6.1 Check Gazebo Status

```bash
gz topic -l
```

### 6.2 View Simulation

```bash
gz gui
```

### 6.3 Slow Simulation

If simulation runs slowly:

- Reduce world complexity
- Use headless mode
- Check GPU acceleration

## 7. Related

- [Isaac Sim](2-fasim_isaac.md)
- [ros2_control here](../../3-concepts/1-ros2_control_here.md)
