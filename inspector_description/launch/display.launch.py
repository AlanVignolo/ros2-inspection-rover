"""Show the inspector model in RViz, with sliders to move the wheel joints."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_share = get_package_share_directory('inspector_description')
    xacro_file = os.path.join(pkg_share, 'urdf', 'inspector.urdf.xacro')
    rviz_config = os.path.join(pkg_share, 'rviz', 'display.rviz')

    # Run xacro when the launch starts and pass the resulting URDF as a
    # string parameter. Without value_type=str, launch would try to parse
    # the XML as YAML and fail.
    robot_description = ParameterValue(Command(['xacro ', xacro_file]), value_type=str)

    # Publishes the TF of every link, from the URDF and the joint states.
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}],
    )

    # Window with one slider per movable joint. Stands in for the real
    # wheel encoders until the simulation publishes /joint_states.
    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
    )

    # Use the saved RViz layout if there is one, otherwise the default.
    rviz_args = ['-d', rviz_config] if os.path.exists(rviz_config) else []
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=rviz_args,
    )

    return LaunchDescription([
        robot_state_publisher,
        joint_state_publisher_gui,
        rviz,
    ])
