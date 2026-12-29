# wuji-ros2-control

Hardware interface plugin for Wuji Hand2.

```{admonition} Access Required
:class: warning

This package requires private repository access.
```

**Repository:** wuji-ros2-control (private)

## Purpose

Ethernet hardware interface plugin for Wuji Hand2 dexterous hands.

## Features

- Network device discovery
- Multi-finger control
- Force feedback

## Configuration

```xml
<ros2_control name="WujiHand" type="system">
  <hardware>
    <plugin>wuji_ros2_control/WujiHand2Hardware</plugin>
    <param name="hand_side">left</param>
  </hardware>
</ros2_control>
```

## Parameters

| Parameter | Description |
|-----------|-------------|
| `hand_side` | `left` or `right` |

## Network

Hands are discovered via network scan. Configuration involves:
1. Network interface selection
2. Hand discovery
3. Side assignment

## Interfaces

The plugin is a `ros2_control` system interface. It has no command or state topics of its own.

- 20 joints, ordered from thumb to little finger.
- Command interface: `position` (rad).
- State interfaces: `position` (rad), `velocity` (rad/s), and `effort`.

Finger commands reach the hand through a joint controller. [wuji_glove_teleop](5-wuji_glove.md) publishes them on `/{side}_hand_controller/target_joint_position`.

## Related

- [wuji_glove_teleop](5-wuji_glove.md)
- [Hardware Interfaces](../hardware/0-index.md)
