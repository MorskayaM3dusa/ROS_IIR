# Дерево tf2 — ПР06

## Структура дерева преобразований

| Связь (joint) | Родитель (parent) | Ребёнок (child) | Преобразование (xyz, rpy) | Владелец публикации |
|---------------|-------------------|-----------------|---------------------------|---------------------|
| base_to_camera | base_link | camera_link | xyz="0.28 0.0 0.38", rpy="0 0 0" | robot_state_publisher |
| base_to_lidar | base_link | lidar_link | xyz="0.28 0.0 0.38", rpy="0 0 0" | robot_state_publisher |
| base_to_imu | base_link | imu_link | xyz="0.28 0.0 0.38", rpy="0 0 0" | robot_state_publisher |

## Проверка связей

```
ros2 run tf2_ros tf2_echo base_link camera_link
ros2 run tf2_ros tf2_echo base_link lidar_link
ros2 run tf2_ros tf2_echo base_link imu_link
```

Все три преобразования публикуются `robot_state_publisher` на топик `/tf_static` с профилем
`Reliability: RELIABLE, Durability: TRANSIENT_LOCAL`.

## Воспроизведение дефекта

Временно parent у `lidar_link` был изменён с `base_link` на `camera_link`
(offset `0.28 0.0 0.38` сохранён). Доказательства дефекта:

- `evidence/pr06/check-urdf-broken.txt` — `check_urdf` проходит: дерево структурно
  валидно, но геометрически неверно (структурная корректность не доказывает геометрию).
- `evidence/pr06/tf-lidar-broken.txt` — `tf2_echo base_link lidar_link` даёт
  `Translation: [0.560, 0.000, 0.760]` (сумма offset'ов `base_link → camera_link → lidar_link`).
- `evidence/pr06/test-broken.txt` — `test_lidar_parent` падает:
  `'camera_link' != 'base_link'`.

После возврата parent к `base_link`:

- `evidence/pr06/tf-lidar-after.txt` — `Translation: [0.280, 0.000, 0.380]`;
- `evidence/pr06/test-after.txt` — `5 passed`.
