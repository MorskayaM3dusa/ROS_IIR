# Практические работы ПР01–ПР05 по курсу «Робототехника»

## Окружение

- ОС: Ubuntu 24.04.5 LTS (WSL2)
- ROS 2: Jazzy
- RMW: rmw_fastrtps_cpp
- Gazebo: 8.15.0

---

## ПР01. Окружение и граф ROS 2

### Описание

Запуск готовой системы ROS 2 (`turtlesim`), исследование графа через терминал, разрыв и восстановление связи между нодами с разными `ROS_DOMAIN_ID`.

### Результаты ПР01

- Граф ROS 2 описан в `evidence/pr01/graph.md`
- Информация об окружении в `evidence/pr01/environment.json`
- Отчёт в `evidence/pr01/report.json`

---

## ПР02. Терминал, пакет и запуск turtlesim

### Описание

Создание ROS-пакета `turtle_bringup`, сборка через `colcon`, запуск `turtlesim` через launch-файл, проверка доставки команды движения в `/turtle1/cmd_vel`, разбор сбоя с неправильным именем топика.

### Результаты ПР02

- ROS-пакет `turtle_bringup` в `src/turtle_bringup/`
- Отчёт в `evidence/pr02/report.json`

---

## ПР03. Первая нода: поза и команда

### Описание

Создание первой ROS 2 ноды на Python (`rclpy`) в пакете `patrol`. Нода подписывается на `/turtle1/pose`, хранит последнюю позу и по таймеру 0.1 с публикует `geometry_msgs/msg/Twist` в относительный топик `cmd_vel`. Связь исправляется через remap `-r cmd_vel:=/turtle1/cmd_vel`.

### Результаты ПР03

- ROS-пакет `patrol` в `src/patrol/`
- Описание демонстрации: `evidence/pr03/demo.md`
- Результаты тестов: `evidence/pr03/tests.txt`
- Отчёт в `evidence/pr03/report.json`

---

## ПР04. Параметризуем движение

### Описание

Модификация пакета `patrol` из ПР03: добавление параметров `linear_speed`, `turn_rate`, `publish_hz` с валидацией входных значений, динамическим пересозданием таймера при изменении частоты, защитой от недопустимых значений (0, отрицательные, NaN, вне диапазона).

### Результаты ПР04

- Модифицирован `src/patrol/patrol/patrol.py` — параметры с валидацией и пересозданием таймера
- Добавлены тесты: `src/patrol/test/test_parameters.py`
- Описание параметров и команд: `evidence/pr04/parameters.md`
- Результаты тестов: `evidence/pr04/tests.txt`
- Отчёт в `evidence/pr04/report.json`

---

## ПР05. Launch, QoS и повтор записи

### Описание

Пакет `course_bringup` с launch-файлом, который одной командой поднимает turtlesim, patrol и pose_relay в пространстве имён `/robot_a`. Добавляется запись потока в MCAP, демонстрация несовместимости QoS (best_effort издатель vs reliable подписчик) и её исправление, воспроизведение записи с QoS-override.

### Запуск ПР05

```bash
source /opt/ros/jazzy/setup.bash
cd "$(git rev-parse --show-toplevel)"
source install/setup.bash
export ROS_DOMAIN_ID=45

# Сборка пакетов
colcon build --symlink-install --packages-select course_bringup patrol

# Запуск системы в /robot_a с QoS несовместимостью (регистрация выключена)
ros2 launch course_bringup patrol.launch.py \
  namespace:=robot_a subscriber_reliability:=reliable record:=false

# Проверка: топик виден, но сообщений нет (таймаут)
timeout 3s ros2 topic echo /robot_a/sensor_pose \
  --qos-reliability reliable --once

# Запуск с совместимым QoS
ros2 launch course_bringup patrol.launch.py \
  namespace:=robot_a subscriber_reliability:=best_effort record:=false

# Проверка: сообщения получены
timeout 3s ros2 topic echo /robot_a/sensor_pose \
  --qos-reliability best_effort --once

# Запись в MCAP
ros2 bag record -s mcap -o evidence/pr05/bag --topics /robot_a/sensor_pose

# Информация о записи
ros2 bag info evidence/pr05/bag

# Воспроизведение записи с QoS override
ros2 bag play evidence/pr05/bag \
  --qos-profile-overrides-path config/qos-overrides.yaml
```

### Результаты ПР05

- Пакет `course_bringup` в `src/course_bringup/`
- Launch-файл: `src/course_bringup/launch/patrol.launch.py`
- Нода pose_relay: `src/course_bringup/course_bringup/pose_relay.py`
- Нода qos_subscriber: `src/course_bringup/course_bringup/qos_subscriber.py`
- Конфиг QoS: `src/course_bringup/config/qos-overrides.yaml`
- QoS до исправления: `evidence/pr05/qos-before.txt`
- QoS после исправления: `evidence/pr05/qos-after.txt`
- Метаданные записи: `evidence/pr05/bag-metadata.yaml`
- Отчёт в `evidence/pr05/report.json`

---

## Структура репозитория

```
.
├── .course-kit/          # Комплект входных материалов (не в git)
├── .github/
│   └── workflows/
│       └── ci.yml        # CI workflow
├── src/
│   ├── turtle_bringup/   # ROS-пакет для ПР02
│   ├── patrol/           # ROS-пакет для ПР03, ПР04
│   │   ├── package.xml
│   │   ├── setup.py
│   │   ├── setup.cfg
│   │   ├── resource/
│   │   │   └── patrol
│   │   ├── patrol/
│   │   │   ├── __init__.py
│   │   │   └── patrol.py
│   │   └── test/
│   │       ├── __init__.py
│   │       ├── test_patrol.py
│   │       └── test_parameters.py
│   └── course_bringup/   # ROS-пакет для ПР05
│       ├── package.xml
│       ├── setup.py
│       ├── setup.cfg
│       ├── resource/
│       │   └── course_bringup
│       ├── course_bringup/
│       │   ├── __init__.py
│       │   ├── pose_relay.py
│       │   └── qos_subscriber.py
│       ├── launch/
│       │   └── patrol.launch.py
│       └── config/
│           └── qos-overrides.yaml
├── evidence/
│   ├── pr01/             # Результаты ПР01
│   ├── pr02/             # Результаты ПР02
│   ├── pr03/             # Результаты ПР03
│   │   ├── demo.md
│   │   ├── tests.txt
│   │   └── report.json
│   ├── pr04/             # Результаты ПР04
│   │   ├── parameters.md
│   │   ├── tests.txt
│   │   └── report.json
│   └── pr05/             # Результаты ПР05
│       ├── qos-before.txt
│       ├── qos-after.txt
│       ├── bag-metadata.yaml
│       └── report.json
├── AI_USAGE.md           # Декларация использования ИИ
└── README.md
```

### ПР06. Модель робота, tf2 и QoS преобразований

### Описание

Создание параметризованной модели Ackermann-робота в формате URDF/Xacro (пакет course_description) на основе габаритов из SDF-модели. Корпус, камера, лидар и IMU связываются в единое дерево tf2 через фиксированные сочленения (robot_state_publisher, топик /tf_static). Проводится эксперимент с QoS-профилями: демонстрируется, что transient_local позволяет позднему подписчику получить статические преобразования, а volatile — нет. Также воспроизводится и исправляется дефект структуры дерева (неверный parent у лидара).

### Запуск ПР06

```bash

source /opt/ros/jazzy/setup.bash
cd "$(git rev-parse --show-toplevel)"
source install/setup.bash

# Сборка пакета описания
colcon build --symlink-install --packages-select course_description

# Развертывание Xacro и проверка структуры URDF
xacro src/course_description/urdf/vehicle.urdf.xacro > /tmp/vehicle.urdf
check_urdf /tmp/vehicle.urdf

# Запуск robot_state_publisher (и RViz, если настроено)
ros2 launch course_description display.launch.py

# Проверка дерева tf2 и QoS в отдельном терминале
ros2 run tf2_ros tf2_echo base_link lidar_link
ros2 topic info /tf_static --verbose
timeout 4 ros2 topic echo /tf_static --once \
  --qos-durability transient_local --qos-reliability reliable
timeout 4 ros2 topic echo /tf_static --once \
  --qos-durability volatile --qos-reliability reliable

# Запуск тестов
colcon test --packages-select course_description
```
### Результаты ПР06

- Пакет course_description в src/course_description/

- URDF/Xacro модель: src/course_description/urdf/vehicle.urdf.xacro

- Launch-файл: src/course_description/launch/display.launch.py

- Тесты структуры URDF: src/course_description/test/test_vehicle.py

- QoS-профиль /tf_static: evidence/pr06/tf-qos.txt

- Проверка структуры и tf2: evidence/pr06/model-check.txt

- Дерево связей: evidence/pr06/frames.md

- Доказательства дефекта: evidence/pr06/tf-lidar-broken.txt, evidence/pr06/test-broken.txt, evidence/pr06/check-urdf-broken.txt

- Доказательства исправления: evidence/pr06/tf-lidar-after.txt, evidence/pr06/test-after.txt

- Отчёт в evidence/pr06/report.json