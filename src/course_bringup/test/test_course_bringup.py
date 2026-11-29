import os
import unittest

from ament_index_python.packages import get_package_share_directory


class TestCourseBringup(unittest.TestCase):
    def test_package_share_directory_exists(self):
        """Пакет course_bringup должен иметь share-директорию после установки."""
        path = get_package_share_directory('course_bringup')
        self.assertTrue(os.path.isdir(path), f'Share directory not found: {path}')

    def test_launch_file_exists(self):
        """Файл запуска patrol.launch.py должен существовать."""
        launch_path = os.path.join(
            get_package_share_directory('course_bringup'),
            'launch', 'patrol.launch.py'
        )
        self.assertTrue(os.path.isfile(launch_path), f'Launch file not found: {launch_path}')

    def test_qos_config_exists(self):
        """Файл конфигурации QoS должен существовать."""
        config_path = os.path.join(
            get_package_share_directory('course_bringup'),
            'config', 'qos-overrides.yaml'
        )
        self.assertTrue(os.path.isfile(config_path), f'QoS config not found: {config_path}')

    def test_pose_relay_module_exists(self):
        """Модуль pose_relay должен быть импортируемым."""
        from course_bringup import pose_relay  # noqa: F401
        self.assertTrue(hasattr(pose_relay, 'main'))

    def test_qos_subscriber_module_exists(self):
        """Модуль qos_subscriber должен быть импортируемым."""
        from course_bringup import qos_subscriber  # noqa: F401
        self.assertTrue(hasattr(qos_subscriber, 'main'))


if __name__ == '__main__':
    unittest.main()
