import os
import subprocess
import unittest
import xml.etree.ElementTree as ET

from ament_index_python.packages import get_package_share_directory


def _expanded_urdf_root():
    xacro_path = os.path.join(
        get_package_share_directory('course_description'),
        'urdf', 'vehicle.urdf.xacro'
    )
    urdf_xml = subprocess.check_output(['xacro', xacro_path], text=True)
    return ET.fromstring(urdf_xml)


class TestUrdfStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = _expanded_urdf_root()

    def _joint(self, child_link):
        for joint in self.root.findall('joint'):
            child = joint.find('child')
            if child is not None and child.get('link') == child_link:
                parent = joint.find('parent')
                return joint, parent.get('link')
        self.fail(f'No joint with child {child_link!r} found')

    def test_base_link_is_root(self):
        """base_link — корень дерева (нет joint'а, где он child)."""
        children = {
            j.find('child').get('link')
            for j in self.root.findall('joint')
            if j.find('child') is not None
        }
        self.assertNotIn('base_link', children)

    def test_camera_parent(self):
        _, parent = self._joint('camera_link')
        self.assertEqual(parent, 'base_link')

    def test_lidar_parent(self):
        _, parent = self._joint('lidar_link')
        self.assertEqual(parent, 'base_link',
                         'lidar_link must be attached to base_link, not camera_link')

    def test_imu_parent(self):
        _, parent = self._joint('imu_link')
        self.assertEqual(parent, 'base_link')

    def test_lidar_offset(self):
        """lidar_link стоит в ожидаемой позе относительно base_link."""
        joint, _ = self._joint('lidar_link')
        origin = joint.find('origin')
        self.assertIsNotNone(origin)
        xyz = [float(v) for v in origin.get('xyz', '0 0 0').split()]
        for got, exp in zip(xyz, (0.28, 0.0, 0.38)):
            self.assertAlmostEqual(got, exp, places=6)


if __name__ == '__main__':
    unittest.main()