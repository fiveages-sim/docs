# ocs2_ros2

OCS2 (Optimal Control for Switched Systems) ROS 2 port.

**Repository:** [legubiao/ocs2_ros2](https://github.com/legubiao/ocs2_ros2) (branch: `ros2`)

## 1. Purpose

OCS2 is a Model Predictive Control (MPC) library providing:
- Real-time trajectory optimization
- Constraint handling
- Multiple robot support (arms, mobile bases, quadrupeds)

## 2. Installation

Install OCS2 (or switch between source and deb) through the deploy workspace. OCS2 is distributed exclusively through GitHub Releases.

:::{code-block} bash
cd ~/open-deploy-ws   # or fa-deploy-ws
./init_repo.sh
# 1) init: choose d (deb) or s (source) for OCS2
# 2) 切换模块安装方式 — change an existing OCS2 path
# 3) ./scripts/install_core_debs.sh --only ocs2
# 4) ./scripts/uninstall_core_debs.sh --only ocs2
:::

In `open-deploy-ws`, OCS2 defaults to `d` (GitHub Release `.deb` via `scripts/install_core_debs.sh`). Then run `colcon build`.

:::{admonition} Manual fallback
:class: note

Without a deploy workspace:
- **Deb**: Download `ros-jazzy-ocs2_*_<arch>.deb` from [ocs2_ros2 Releases](https://github.com/legubiao/ocs2_ros2/releases) and run `sudo dpkg -i`.
- **Source**: Clone branch `ros2` into `src/` and run `colcon build --packages-up-to ocs2`.
:::

## 3. Usage

OCS2 is typically used through higher-level controllers like `ocs2_arm_controller`. Direct usage:

### 3.1 Include in Package

```text
find_package(ocs2_core REQUIRED)
find_package(ocs2_mpc REQUIRED)
find_package(ocs2_robotic_tools REQUIRED)

target_link_libraries(my_controller
  ocs2_core::ocs2_core
  ocs2_mpc::ocs2_mpc
)
```

## 4. Examples

The repository includes example packages:

| Example | Description |
|---------|-------------|
| `ocs2_double_integrator` | Simple 1D system |
| `ocs2_cartpole` | Classic control example |
| `ocs2_ballbot` | Mobile robot example |
| `ocs2_mobile_manipulator` | Arm + base |
| `ocs2_legged_robot` | Quadruped |

### 4.1 Run Double Integrator Example

```bash
ros2 launch ocs2_double_integrator double_integrator.launch.py
```

## 5. Key Concepts

### 5.1 MPC Problem

OCS2 solves optimal control problems:

- **State**: Robot configuration (positions, velocities)
- **Input**: Control commands
- **Cost**: Tracking error + control effort
- **Constraints**: Joint limits, collision avoidance

### 5.2 DDP Solver

Uses Differential Dynamic Programming:
- Forward pass: Simulate trajectory
- Backward pass: Compute optimal gains
- Iterate until convergence

### 5.3 Real-time Operation

The MPC runs in a separate thread:
- Configurable update rate
- Latest solution always available
- Handles timing variations

## 6. Configuration

In `arms_ros2_control`, robots configure OCS2 through Boost INFO files such as `{robot_name}_description/config/ocs2/task.info` (see [OCS2 Arm Controller](2-ocs2_arm_controller.md)). The excerpt below is from the `ocs2_wheel_humanoid` `config/task.info`:

```text
mpc
{
    timeHorizon                     1.0
    solutionTimeWindow              -1
    coldStart                       false

    debugPrint                      false

    mpcDesiredFrequency             100
    mrtDesiredFrequency             400
}

rollout
{
    AbsTolODE                       1e-5
    RelTolODE                       1e-3
    timeStep                        0.01
    integratorType                  ODE45
    maxNumStepsPerSecond            10000
    checkNumericalStability         false
}
```

## 7. Related Packages

| Package | Purpose |
|---------|---------|
| `ocs2_core` | Core algorithms |
| `ocs2_mpc` | MPC implementation |
| `ocs2_robotic_tools` | Robot utilities |
| `ocs2_pinocchio_interface` | Pinocchio integration |

## 8. References

- [OCS2 Documentation](https://leggedrobotics.github.io/ocs2/)
- [Original OCS2 Repository](https://github.com/leggedrobotics/ocs2)
