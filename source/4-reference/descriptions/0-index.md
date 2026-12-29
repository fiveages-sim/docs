# Robot Descriptions Reference

This section documents the robot description packages — URDF/xacro models, meshes, and ros2_control configurations.

```{admonition} Terminology
:class: note

FiveAges humanoid descriptions in this set (W1, W2, W2R, S2, S2R) are wheeled-arm robots: a mobile base plus arms.
```

## Overview

Robot descriptions are organized in a hierarchy:

:::{code-block} none
robot_descriptions/                 # umbrella repository
├── common/                         # robot-descriptions-common
├── quadruped/
├── humanoid/                       # in-tree packages + Galbot, FiveAges gitlinks
└── manipulator/                    # Dobot, ARX, Tianji, Rokae, HighTorque, …
:::

## In This Section

```{toctree}
:maxdepth: 1

1-robot_descriptions
2-common
3-brand_public
4-fiveages_umbrella
6-vendor_arms
```

## Quick Reference

| Package | Robots | Visibility |
|---------|--------|------------|
| [robot_descriptions](1-robot_descriptions.md) | Umbrella | Public |
| [robot-descriptions-common](2-common.md) | Grippers, hands, sensors, `robot_common_launch` (path `common`) | Public |
| [Brand packages](3-brand_public.md) | Dobot, ARX, Galbot, HighTorque, Quadruped | Public |
| [FiveAges descriptions](4-fiveages_umbrella.md) | `humanoid/FiveAges/*` URDF gitlinks + Gen1/Gen2 USD | Public: W1, W2, S2, components, Gen1/Gen2 USD. Private: W2R, S2R |
| [Vendor arms](6-vendor_arms.md) | Tianji, Rokae, Gento, Rokae INEX; Fairino, Agibot G2 | Public: Tianji, Rokae, Gento, Rokae INEX. Private: Fairino, Agibot G2 |
