"""Task 1: show the hand-written URDF of the Canopy Scout in RViz."""

from launch import LaunchDescription
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('ros2_urdf_xacro_homework')
    model = PathJoinSubstitution([share, 'urdf', 'canopy_scout.urdf'])
    rviz_config = PathJoinSubstitution([share, 'rviz', 'canopy_scout.rviz'])

    # Without value_type=str, launch would try to parse the XML text as YAML.
    robot_description = ParameterValue(Command(['cat ', model]), value_type=str)

    return LaunchDescription([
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
