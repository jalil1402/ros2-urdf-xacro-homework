# ROS 2 homework: URDF and Xacro

Robot description in ROS 2 Humble:

1. **Canopy Scout in URDF**: a small greenhouse robot with a mobile base, a lift, an arm and a camera.
2. **Canopy Scout in Xacro**: the same robot with parameters and macros.
3. **Franka Emika Panda**: the official model displayed in RViz.

| Looking from above | Looking under the leaves |
|---|---|
| ![Canopy Scout, arm raised](src/ros2_urdf_xacro_homework/screenshots/task1_above_canopy.png) | ![Canopy Scout, arm lowered](src/ros2_urdf_xacro_homework/screenshots/task1_under_leaves.png) |

| Panda, ready pose | Panda, reaching out |
|---|---|
| ![Panda ready pose](src/ros2_urdf_xacro_homework/screenshots/task3_ready.png) | ![Panda reaching out](src/ros2_urdf_xacro_homework/screenshots/task3_reach_open_hand.png) |

```bash
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
ros2 launch ros2_urdf_xacro_homework task1_urdf.launch.py   # or task2_xacro.launch.py, task3_panda.launch.py
```

Convert the Xacro file into URDF:

```bash
cd src/ros2_urdf_xacro_homework/urdf
xacro canopy_scout.urdf.xacro > canopy_scout_generated.urdf
```

The Panda files come from [franka_description 2.9.0](https://github.com/frankaemika/franka_description/tree/2.9.0) (Franka Robotics GmbH, Apache 2.0).
