from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'course_bringup'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Student',
    maintainer_email='student@example.com',
    description='Launch-файлы для ПР05: patrol, pose_relay, запись MCAP и проверка QoS',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'pose_relay = course_bringup.pose_relay:main',
            'qos_subscriber = course_bringup.qos_subscriber:main',
        ],
    },
)
