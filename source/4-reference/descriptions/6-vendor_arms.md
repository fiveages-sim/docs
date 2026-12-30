# Vendor Arms

This page lists vendor description packages registered in [robot_descriptions](https://github.com/fiveages-sim/robot_descriptions/blob/main/README.md), covering standalone manipulators and vendor wheeled humanoids.

- **Public remotes:** [robot-descriptions-tianji](https://github.com/fiveages-sim/robot-descriptions-tianji), [robot-descriptions-rokae](https://github.com/fiveages-sim/robot-descriptions-rokae), [robot-descriptions-gento](https://github.com/fiveages-sim/robot-descriptions-gento), and [agibot-g2-description](https://github.com/fiveages-sim/agibot-g2-description).
- **Private remotes:** Fairino (`robot-descriptions-fairino`). After gaining access, follow that package's README.
- **`hardware:=`:** `mock_components`, `gz`, `isaac`, `isaac_sim`, `motrix_sim`, or `real`. See [robot_common_launch](2-common.md).

```{admonition} Source of truth
:class: important

- Paths: [robot_descriptions README](https://github.com/fiveages-sim/robot_descriptions/blob/main/README.md) and [`.gitmodules`](https://github.com/fiveages-sim/robot_descriptions/blob/main/.gitmodules) (Tianji / Rokae under `manipulator/`, Gento at `humanoid/Gento`, Rokae INEX at `humanoid/Rokae`)
- Public package lists: [robot-descriptions-tianji](https://github.com/fiveages-sim/robot-descriptions-tianji), [robot-descriptions-rokae](https://github.com/fiveages-sim/robot-descriptions-rokae), [robot-descriptions-gento](https://github.com/fiveages-sim/robot-descriptions-gento)
- Launch / EEF: [robot_common_launch](2-common.md)
- How to add a package: [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md)
```

| README name | Path | Repository | Visibility |
|-------------|------|------------|------------|
| Tianji | `manipulator/Tianji` | [robot-descriptions-tianji](https://github.com/fiveages-sim/robot-descriptions-tianji) | Public (`main` `.gitmodules`) |
| Rokae | `manipulator/Rokae` | [robot-descriptions-rokae](https://github.com/fiveages-sim/robot-descriptions-rokae) | Public (`main` `.gitmodules`) |
| Gento | `humanoid/Gento` | [robot-descriptions-gento](https://github.com/fiveages-sim/robot-descriptions-gento) | Public |
| Fairino ART7 | `manipulator/Fairino` | `robot-descriptions-fairino` | Private |
| Agibot G2 | `humanoid/Agibot/agibot_g2_description` | [agibot-g2-description](https://github.com/fiveages-sim/agibot-g2-description) | Public |
| Rokae INEX | `humanoid/Rokae/rokae_inex_description` | [robot_descriptions](https://github.com/fiveages-sim/robot_descriptions) | In-tree |

Packages listed in those public READMEs and umbrella tables:

- Tianji: `m6_ccs_description`, `m6_srs_description`, `m20s_ccs_description`, `m6s_lite_ccs_description`, `marvin_pro_description`
- Rokae arms: `ar5_srs_description`, `ar5_ccs_description`; INEX is the wheeled humanoid at `humanoid/Rokae`
- Gento: `gento_skye_description`, `gento_luna_description` (Linkhou S2 v2 + Tianji M6-CCS / M6S Lite)
- Fairino: ART7 dual-arm (private remote)
- Agibot G2: humanoid description

Launch and xacro details are in the public package READMEs above. For a private remote, follow that package's README after gaining access.

## 1. Related

- [robot_descriptions](1-robot_descriptions.md)
- [robot_common_launch](2-common.md)
- [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md)
- [Hardware Interfaces](../hardware/0-index.md)
