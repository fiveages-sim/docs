# FiveAges robot descriptions

URDF packages and USD mapping for FiveAges (第五纪) wheeled-arm robots.

```{admonition} Public now (Gen1 W1 + Gen2 W2 / S2 + components + USD)
:class: tip

These remotes are public (HTTPS):

- URDF: [fa-w1-description](https://github.com/fiveages-sim/fa-w1-description) (W1 / Gen1), [fa-w2-description](https://github.com/fiveages-sim/fa-w2-description) (W2), [fa-s2-description](https://github.com/fiveages-sim/fa-s2-description) (S2), [fa-w2-components](https://github.com/fiveages-sim/fa-w2-components) (shared Gen2 components)
- USD: [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds) (W1; `robot_usds` path `humanoid/FiveAges/Gen1`) and [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds) (`W2/`, `S2/`, `components/`; path `humanoid/FiveAges/Gen2`)

Launch names and xacro details are in those **public package READMEs**.
```

```{admonition} Private repositories: W2R and S2R
:class: warning

These remotes require repository access: **W2R** ([fa-w2r-description](https://github.com/fiveages-sim/fa-w2r-description)), **S2R** ([fa-s2r-description](https://github.com/fiveages-sim/fa-s2r-description)), and [fa-deploy-ws](https://github.com/fiveages-sim/fa-deploy-ws). After access, follow that package README.
```

```{admonition} Source of truth
:class: important

- URDF gitlinks: [robot_descriptions `.gitmodules` on `main`](https://github.com/fiveages-sim/robot_descriptions/blob/main/.gitmodules) and the [same file on `feature/agilex`](https://github.com/fiveages-sim/robot_descriptions/blob/feature/agilex/.gitmodules)
- On-disk path: `humanoid/FiveAges/` inside the public [robot_descriptions](https://github.com/fiveages-sim/robot_descriptions) umbrella
- Public USD: [robot_usds README](https://github.com/fiveages-sim/robot_usds/blob/main/README.md) §3.1 Humanoid → FiveAges, [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds), [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds)
- Workspace setup script: [fa-deploy-ws Setup](../../1-getting_started/4-fa_deploy_ws.md) — `./init_repo.sh`. Extra flags and robot IDs are in that private README after access.
- Public launch / `hardware:=`: [robot_common_launch](2-common.md) (`mock_components` / `gz` / `isaac` / `isaac_sim` / `motrix_sim` / `real`)
```

FiveAges platforms in this docs set (W1, W2, W2R, S2, S2R) are wheeled-arm robots: a mobile base plus arms.

## URDF packages (`robot_descriptions`)

FiveAges descriptions live as **git submodules** of the public umbrella. Checkout names and remotes below are from `.gitmodules`.

**Public remotes** (W1, W2, S2, `fa-w2-components`): browse the HTTPS repos, or `git submodule update --init` the matching path on [robot_descriptions](https://github.com/fiveages-sim/robot_descriptions). Launch / xacro: each package README ([W1](https://github.com/fiveages-sim/fa-w1-description), [W2](https://github.com/fiveages-sim/fa-w2-description), [S2](https://github.com/fiveages-sim/fa-s2-description), [components](https://github.com/fiveages-sim/fa-w2-components)). W1 reuses Rokae `ar5_*` descriptions ([robot-descriptions-rokae](https://github.com/fiveages-sim/robot-descriptions-rokae)); W2 and S2 reuse Tianji `m6_ccs_description` ([robot-descriptions-tianji](https://github.com/fiveages-sim/robot-descriptions-tianji)). Those vendor remotes are **public**.

**W2R** and **S2R** are private and require repository access.

In [`open-deploy-ws` `submodules_visibility.conf`](https://github.com/fiveages-sim/open-deploy-ws/blob/main/submodules_visibility.conf), the FiveAges description paths are in the `private` init tier, so `./init_repo.sh` skips them by default. To check one out, run `git submodule update --init <path>` inside `src/robot-descriptions/`.

### `main` (flat under `humanoid/FiveAges/`)

| Path | Package dir | Remote | Visibility |
|------|-------------|--------|------------|
| `humanoid/FiveAges/fiveages_w1_description` | `fiveages_w1_description` | [fa-w1-description](https://github.com/fiveages-sim/fa-w1-description) | Public |
| `humanoid/FiveAges/fiveages_w2_description` | `fiveages_w2_description` | [fa-w2-description](https://github.com/fiveages-sim/fa-w2-description) | Public |
| `humanoid/FiveAges/fiveages_w2r_description` | `fiveages_w2r_description` | [fa-w2r-description](https://github.com/fiveages-sim/fa-w2r-description) | Private |
| `humanoid/FiveAges/fiveages_s2_description` | `fiveages_s2_description` | [fa-s2-description](https://github.com/fiveages-sim/fa-s2-description) | Public |
| `humanoid/FiveAges/fiveages_w2_common_description` | `fiveages_w2_common_description` | [fa-w2-components](https://github.com/fiveages-sim/fa-w2-components) | Public |

The `fiveages_s2r_description` gitlink is on `feature/agilex` only.

### `feature/agilex` (grouped like the USD tree: Gen1 / Gen2)

| Gen | Path | Package dir | Remote | Visibility |
|-----|------|-------------|--------|------------|
| Gen1 | `humanoid/FiveAges/Gen1/fiveages_w1_description` | `fiveages_w1_description` | [fa-w1-description](https://github.com/fiveages-sim/fa-w1-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_w2_description` | `fiveages_w2_description` | [fa-w2-description](https://github.com/fiveages-sim/fa-w2-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_w2r_description` | `fiveages_w2r_description` | [fa-w2r-description](https://github.com/fiveages-sim/fa-w2r-description) | Private |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_s2_description` | `fiveages_s2_description` | [fa-s2-description](https://github.com/fiveages-sim/fa-s2-description) | Public |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_s2r_description` | `fiveages_s2r_description` | [fa-s2r-description](https://github.com/fiveages-sim/fa-s2r-description) | Private |
| Gen2 | `humanoid/FiveAges/Gen2/fiveages_w2_common_description` | `fiveages_w2_common_description` | [fa-w2-components](https://github.com/fiveages-sim/fa-w2-components) | Public |

`feature/agilex` groups the gitlinks by generation and adds the Gen2 **S2R** gitlink.

After access to a private remote, init the path named in `.gitmodules` (or let `fa-deploy-ws` `./init_repo.sh` do it).

## Isaac USD (`robot_usds`)

[robot_usds](https://github.com/fiveages-sim/robot_usds) maps FiveAges assets under `humanoid/FiveAges/` as **Git submodules**. From that README and the Gen1 / Gen2 USD READMEs:

| Path (under `robot_usds` root) | Upstream | README names | Visibility |
|--------------------------------|----------|--------------|------------|
| `humanoid/FiveAges/Gen1` | [fiveages-gen1-robot-usds](https://github.com/fiveages-sim/fiveages-gen1-robot-usds) | W1 / Gen1 | Public |
| `humanoid/FiveAges/Gen2` | [fiveages-gen2-robot-usds](https://github.com/fiveages-sim/fiveages-gen2-robot-usds) | W2 / S2 / Gen2 (`W2/`, `S2/`, `components/`) | Public |

Gen2 USD covers **W2 and S2**.

Checkout: standalone `git submodule update --init humanoid/FiveAges/Gen2` (and `…/Gen1`) as in the [robot_usds README](https://github.com/fiveages-sim/robot_usds/blob/main/README.md) §2.1, or FaSim-Isaac **`./init.sh`** (operation 1 inits `robots/` via `submodules_visibility.conf`), then **`./run.sh`**. On FaSim-Isaac `main`, Gen1 and Gen2 are marked `public` in `submodules_visibility.conf`, so operation 1 selects them by default. Gen3 is private and requires access. See [robot_usds](../simulation/3-robot_usds.md).

## Private: deploy

`fa-deploy-ws` is private. Extra flags and robot IDs are in its README.

After access:

1. Follow the setup instructions in the private package README.
2. In `fa-deploy-ws`, run **`./init_repo.sh`**. Extra flags are in that README.
3. `colcon build`, then `source install/setup.bash` in the launch terminal (or that repo’s official quick-start script if it has one).
4. Set end-effectors with `type` / `left_type` / `right_type` and choose `hardware:=` as described in [robot_common_launch](2-common.md).

`--robot fiveages_w2` is a robot key of the action composer ([robot_action_composer ROS2_STACK.md](https://github.com/fiveages-sim/robot_action_composer/blob/main/docs/ROS2_STACK.md)). For `./init_repo.sh` flags, see the `fa-deploy-ws` README.

An existing public `{robot}_description` shows the package layout. To create a package, see [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md).

## Related

- [fa-deploy-ws Setup](../../1-getting_started/4-fa_deploy_ws.md)
- [robot_usds](../simulation/3-robot_usds.md)
- [robot_common_launch](2-common.md)
- [Vendor arms](6-vendor_arms.md)
- [Add a Robot](../../2-how_to/6-deployment/10-add_a_robot.md)
- [WBC controller](../controllers/3-ocs2_wbc.md)
