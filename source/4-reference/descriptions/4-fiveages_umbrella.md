# FiveAges robot descriptions

URDF packages and USD mapping for FiveAges (第五纪) wheeled-arm robots.

```{admonition} Public now (Gen1 W1 + Gen2 W2 / S2 + components + USD)
:class: tip

These remotes are public (HTTPS):

- URDF: [fa-w1-description](https://github.com/fiveages-sim/fa-w1-description) (W1 / Gen1), [fa-w2-description](https://github.com/fiveages-sim/fa-w2-description) (W2), [fa-s2-description](https://github.com/fiveages-sim/fa-s2-description) (S2), [fa-w2-components](https://github.com/fiveages-sim/fa-w2-components) (shared Gen2 components)
- USD: [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds) (W1; `robot_usds` path `humanoid/FiveAges/Gen1`) and [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds) (`W2/`, `S2/`, `components/`; path `humanoid/FiveAges/Gen2`)

Launch names and xacro details are in those **public package READMEs**.
```

```{admonition} Private repository: fa-deploy-ws
:class: warning

[fa-deploy-ws](https://github.com/fiveages-sim/fa-deploy-ws) requires repository access. After access, follow its README.
```

```{admonition} Source of truth
:class: important

- URDF gitlinks: [robot_descriptions `.gitmodules`](https://github.com/fiveages-sim/robot_descriptions/blob/main/.gitmodules)
- On-disk path: `humanoid/FiveAges/` inside the public [robot_descriptions](https://github.com/fiveages-sim/robot_descriptions) umbrella
- Public USD: [robot_usds README](https://github.com/fiveages-sim/robot_usds/blob/main/README.md) §3.1 Humanoid → FiveAges, [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds), [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds)
- Workspace setup script: [fa-deploy-ws Setup](../../1-getting_started/4-fa_deploy_ws.md) — `./init_repo.sh`. Extra flags and robot IDs are in that private README after access.
- Public launch / `hardware:=`: [robot_common_launch](2-common.md) (`mock_components` / `gz` / `isaac` / `isaac_sim` / `motrix_sim` / `real`)
```

FiveAges platforms in this docs set (W1, W2, W2R, S2, S2R) are wheeled-arm robots: a mobile base plus arms.

## 1. URDF packages (`robot_descriptions`)

FiveAges descriptions live as **git submodules** of the public umbrella. Checkout names and remotes below are from `.gitmodules`.

Arm vendor descriptions come from two public repositories:

- W1 reuses Rokae `ar5_*` descriptions ([robot-descriptions-rokae](https://github.com/fiveages-sim/robot-descriptions-rokae)).
- W2 and S2 reuse Tianji `m6_ccs_description` ([robot-descriptions-tianji](https://github.com/fiveages-sim/robot-descriptions-tianji)).

The gitlinks are grouped by generation:

| Gen | Path | Package dir | Remote | Visibility |
|-----|------|-------------|--------|------------|
| Gen1 | `humanoid/FiveAges/Gen1/fiveages_w1_description` | `fiveages_w1_description` | [fa-w1-description](https://github.com/fiveages-sim/fa-w1-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_w2_description` | `fiveages_w2_description` | [fa-w2-description](https://github.com/fiveages-sim/fa-w2-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_w2r_description` | `fiveages_w2r_description` | [fa-w2r-description](https://github.com/fiveages-sim/fa-w2r-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_s2_description` | `fiveages_s2_description` | [fa-s2-description](https://github.com/fiveages-sim/fa-s2-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_s2r_description` | `fiveages_s2r_description` | [fa-s2r-description](https://github.com/fiveages-sim/fa-s2r-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_w2_common_description` | `fiveages_w2_common_description` | [fa-w2-components](https://github.com/fiveages-sim/fa-w2-components) | Public |

## 2. Isaac USD (`robot_usds`)

[robot_usds](https://github.com/fiveages-sim/robot_usds) maps FiveAges assets under `humanoid/FiveAges/` as **Git submodules**. From that README and the Gen1 / Gen2 USD READMEs:

| Path (under `robot_usds` root) | Upstream | README names | Visibility |
|--------------------------------|----------|--------------|------------|
| `humanoid/FiveAges/Gen1` | [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds) | W1 / Gen1 | Public |
| `humanoid/FiveAges/Gen2` | [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds) | W2 / S2 / Gen2 (`W2/`, `S2/`, `components/`) | Public |

Gen2 USD covers **W2 and S2**.

Checkout options and visibility details (see [robot_usds](../simulation/3-robot_usds.md)):

- **Standalone**: run `git submodule update --init humanoid/FiveAges/Gen2` (and `…/Gen1`) as in the [robot_usds README](https://github.com/fiveages-sim/robot_usds/blob/main/README.md) §2.1.
- **FaSim-Isaac**: run **`./init.sh`** (operation 1 initializes `robots/` via `submodules_visibility.conf`), then **`./run.sh`**.
- **Visibility**: on FaSim-Isaac `main`, Gen1 and Gen2 are marked `public` in `submodules_visibility.conf`, so operation 1 selects them by default. Gen3 is private and requires access.

## 3. Private: deploy

`fa-deploy-ws` is private. Its README lists the `./init_repo.sh` flags and robot IDs.

After access:

1. Follow the setup instructions in the private package README.
2. In `fa-deploy-ws`, run **`./init_repo.sh`**.
3. Run `colcon build`, then `source install/setup.bash` in the launch terminal (or run that repo’s official quick-start script if it has one).
4. Set end-effectors with `type` / `left_type` / `right_type` and choose `hardware:=` as described in [robot_common_launch](2-common.md). For task orchestration with the action composer, `--robot fiveages_w2` is a robot key ([robot_action_composer ROS2_STACK.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/ROS2_STACK.md)).

An existing public `{robot}_description` shows the package layout. To create a package, see [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md).

## 4. Related

- [fa-deploy-ws Setup](../../1-getting_started/4-fa_deploy_ws.md)
- [robot_usds](../simulation/3-robot_usds.md)
- [robot_common_launch](2-common.md)
- [Vendor arms](6-vendor_arms.md)
- [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md)
- [WBC controller](../controllers/3-ocs2_wbc.md)
