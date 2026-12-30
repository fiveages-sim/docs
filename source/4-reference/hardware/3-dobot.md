# Dobot CR

TCP hardware interface plugin for Dobot CR. It communicates over fixed TCP ports: `29999` for dashboard commands and `30004` for real-time feedback.

**Repository:** [fiveages-sim/dobot-cr-ros2-control](https://github.com/fiveages-sim/dobot-cr-ros2-control) · [README configuration parameters](https://github.com/fiveages-sim/dobot-cr-ros2-control/blob/main/README.md)

**Plugin:** `dobot_ros2_control/DobotHardware`. All parameters apply at startup only.

See [Hardware Interfaces](0-index.md) for definitions of **Startup only** and **Runtime**.

## 1. Parameters

All rows in this table are **Startup only**.

| Parameter | Type / default | Meaning |
|---|---|---|
| `robot_ip` | string / `"192.168.5.38"` | Robot IP |
| `servo_time` | double / `0.03` | ServoJ duration (s); README: match `1 / controller_manager.update_rate` |
| `aheadtime` | double / `20.0` | Trajectory look-ahead (README range 20–100) |
| `gain` | double / `500.0` | Tracking gain (README range 200–1000) |
| `speed_factor` | int / `5` | Global speed percent (README range 1–100) |
| `verbose` | bool / `false` | TCP / command logs |
| `gripper_type` | string / `"changingtek"` | Used when a gripper joint is present |
| `gripper_read_frequency_divider` | int / `4` | Gripper read divider |
