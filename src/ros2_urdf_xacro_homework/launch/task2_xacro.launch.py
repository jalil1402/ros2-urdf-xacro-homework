"""Task 2: expand the Xacro model of the Canopy Scout at launch and show it in RViz."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('ros2_urdf_xacro_homework')
    model = PathJoinSubstitution([share, 'urdf', 'canopy_scout.urdf.xacro'])
    rviz_config = PathJoinSubstitution([share, 'rviz', 'canopy_scout.rviz'])

    # Without value_type=str, launch would try to parse the XML text as YAML.
    robot_description = ParameterValue(Command([
        FindExecutable(name='xacro'), ' ', model,
        ' wheel_radius:=', LaunchConfiguration('wheel_radius'),
        ' mast_height:=', LaunchConfiguration('mast_height'),
        ' upper_arm_length:=', LaunchConfiguration('upper_arm_length'),
        ' forearm_length:=', LaunchConfiguration('forearm_length'),
    ]), value_type=str)

    return LaunchDescription([
        DeclareLaunchArgument('wheel_radius', default_value='0.09',
                              description='Drive wheel radius [m]'),
        DeclareLaunchArgument('mast_height', default_value='0.60',
                              description='Mast height [m], also sets the lift travel'),
        DeclareLaunchArgument('upper_arm_length', default_value='0.28',
                              description='Upper arm length [m]'),
        DeclareLaunchArgument('forearm_length', default_value='0.24',
                              description='Forearm length [m]'),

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
