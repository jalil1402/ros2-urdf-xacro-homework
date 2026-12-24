"""Task 3: show the official Franka Emika Panda model in RViz.

The Panda is named "fer" (Franka Emika Robot) in franka_description 2.x.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('ros2_urdf_xacro_homework')
    model = PathJoinSubstitution([
        FindPackageShare('franka_description'), 'robots', 'fer', 'fer.urdf.xacro'])
    rviz_config = PathJoinSubstitution([share, 'rviz', 'panda.rviz'])

    # Without value_type=str, launch would try to parse the XML text as YAML.
    robot_description = ParameterValue(Command([
        FindExecutable(name='xacro'), ' ', model,
        ' hand:=', LaunchConfiguration('hand'),
    ]), value_type=str)

    return LaunchDescription([
        DeclareLaunchArgument('hand', default_value='true',
                              description='Mount the Franka Hand on the flange'),

        # Publishes /robot_description and computes TF from /joint_states.
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
        ),

        # Publishes /joint_states from the sliders.
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
        ),

        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_config],
        ),
    ])
