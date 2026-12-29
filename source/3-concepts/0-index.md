# Introduction

Stack-specific notes. Concrete names come from repository READMEs / launch / xacro — not a generic ROS 2 textbook.

## Topics Covered

- [Terminology](8-terminology.md) — Chinese ↔ English terms; split body / full body; gripper / dexterous hand; `mock_components` / `isaac` / `gz`
- [ros2_control Here](1-ros2_control_here.md) — `hardware:=` → `ros2_control_hardware_type`; Acone plugin table (motion control: controller vs hardware interface)
- [Workspace Layout](2-workspace_layout.md) — `open-deploy-ws` tree and `./init_repo.sh`
- [Naming Conventions](3-naming_conventions.md) — Launch `robot:=` selects the description (not `type`); platform `chassis` / `arms` / `variant`; EEF `type` / `left_type` / `right_type` (not `gripper:=`); `hardware` values
- [FSM and Topics](4-fsm_and_topics.md) — `std_msgs/Int32` `/fsm_command` (`3` = OCS2 on mixed stacks; MOVEJ = `4`); Topic vs Action vs Service; WBC body/head + `/mode_command`
- [Teleop topics and data](../4-reference/teleop/8-topics_and_data.md) — shared `/teleop` end-effector poses; joystick / keyboard and the event bus: command topic, status topic, QoS, and fields
- [Split body vs full body](7-split_vs_wbc.md) — `split_body` (OCS2 Arm + Basic Joint) vs `full_body` (OCS2 WBC)
- [Source vs Deb](5-source_vs_deb.md) — GitHub Release `.deb` vs source via `./init_repo.sh`
- [Submodules Visibility](6-submodules_visibility.md) — `parent|path|public|private` and init

## Related Sections

- [Reference](../4-reference/descriptions/0-index.md) — Package pages
- [How-To Guides](../2-how_to/0-index.md)
