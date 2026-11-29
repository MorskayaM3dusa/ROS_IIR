# Декларация использования ИИ

Файл обязателен для каждой ПР. Замените PRNN номером текущей работы и выберите
один вариант ниже. Для следующих ПР добавляйте разделы, сохраняя предыдущие.

## PR01

### Если ИИ использовался

- Использован ИИ: да (`ai_used: true` в отчёте этой ПР).
- Модель и версия: LongCat 2.5 Preview Free
- Среда или интерфейс агента: OpenCode (CLI)
- Затронутые компоненты: скрипты запуска turtlesim и teleop, команды наблюдения ROS 2, создание evidence-файлов (graph.md, environment.json, report.json)
- Характер помощи: выполнение команд в WSL, создание файлов отчётности, интерпретация вывода ROS 2
- Как результат был проверен независимо: все команды выполнены в WSL с реальным ROS 2 Jazzy, вывод команд сохранён в evidence/pr01/

### Если ИИ не использовался

ИИ не использовался (`ai_used: false` в отчёте этой ПР).

Полные чаты и личные промпты не прикладываются. Не включайте ключи, секреты,
персональные данные и hidden tests.

## PR02

### Если ИИ использовался

- Использован ИИ: да (`ai_used: true` в отчёте этой ПР).
- Модель и версия: LongCat 2.5 Preview Free
- Среда или интерфейс агента: OpenCode (CLI)
- Затронутые компоненты: создание ROS-пакета turtle_bringup, launch-файл sim.launch.py, setup.py, package.xml, команды colcon build и ros2 launch, файлы evidence/pr02/ (commands.md, types.md, report.json, build-*.txt)
- Характер помощи: генерация исходников пакета, оформление отчёта, объяснение различия имён топиков
- Как результат был проверен независимо: все команды выполняются в WSL с реальным ROS 2 Jazzy, вывод команд сохранён в evidence/pr02/

### Если ИИ не использовался

ИИ не использовался (`ai_used: false` в отчёте этой ПР).

## PR03

### Если ИИ использовался

- Использован ИИ: да (`ai_used: true` в отчёте этой ПР).
- Модель и версия: LongCat 2.5 Preview Free
- Среда или интерфейс агента: OpenCode (CLI)
- Затронутые компоненты: создание ROS-пакета patrol, нода patrol.py с подпиской и таймером, setup.py, package.xml, тесты pytest, файлы evidence/pr03/ (demo.md, tests.txt, report.json)
- Характер помощи: генерация исходников ноды, pure-функции compute_command, оформление отчёта, объяснение ролей init/spin/callback и remap
- Как результат был проверен независимо: все команды выполняются в WSL с реальным ROS 2 Jazzy, вывод команд сохранён в evidence/pr03/

### Если ИИ не использовался

ИИ не использовался (`ai_used: false` в отчёте этой ПР).

## PR04

### Если ИИ использовался

- Использован ИИ: да (`ai_used: true` в отчёте этой ПР).
- Модель и версия: LongCat 2.5 Preview Free
- Среда или интерфейс агента: OpenCode (CLI)
- Затронутые компоненты: модификация src/patrol/patrol/patrol.py (параметры linear_speed, turn_rate, publish_hz с валидацией и пересозданием таймера), создание src/patrol/test/test_parameters.py, файлы evidence/pr04/ (parameters.md, tests.txt, report.json), обновление AI_USAGE.md
- Характер помощи: генерация исходников с параметризацией и валидацией, оформление отчёта, объяснение diferencia запроса и цели действия
- Как результат был проверен независимо: все команды выполняются в WSL с реальным ROS 2 Jazzy, вывод команд сохраняется в evidence/pr04/

### Если ИИ не использовался

ИИ не использовался (`ai_used: false` в отчёте этой ПР).

## PR05

### Если ИИ использовался

- Использован ИИ: да (`ai_used: true` в отчёте этой ПР).
- Модель и версия: LongCat 2.5 Preview Free
- Среда или интерфейс агента: OpenCode (CLI)
- Затронутые компоненты: создание src/course_bringup/ (package.xml, setup.py, setup.cfg, resource, launch/patrol.launch.py, course_bringup/pose_relay.py, course_bringup/qos_subscriber.py, config/qos-overrides.yaml), файлы evidence/pr05/ (qos-before.txt, qos-after.txt, bag-metadata.yaml, report.json), обновление AI_USAGE.md и README.md
- Характер помощи: генерация launch-файла с аргументами и namespace, нод pose_relay и qos_subscriber с QoS-профилями, оформление отчёта о несовместимости QoS и её исправлении
- Как результат был проверен независимо: все команды выполняются в WSL с реальным ROS 2 Jazzy, вывод команд сохраняется в evidence/pr05/

### Если ИИ не использовался

ИИ не использовался (`ai_used: false` в отчёте этой ПР).

## PR06

### Если ИИ использовался

- Использован ИИ: да (`ai_used: true` в отчёте этой ПР).
- Модель и версия: LongCat 2.5 Preview Free
- Среда или интерфейс агента: OpenCode (CLI)
- Затронутые компоненты: создание пакета src/course_description/ (package.xml, setup.py, setup.cfg, resource, launch/display.launch.py, urdf/vehicle.urdf.xacro, test/test_vehicle.py), файлы evidence/pr06/ (frames.md, model-check.txt, tf-qos.txt, tf-lidar-before/after/broken.txt, test-before/after/broken.txt, check-urdf-broken.txt, report.json), обновление .github/workflows/ci.yml и AI_USAGE.md
- Характер помощи: генерация Xacro-модели с параметрами из SDF (габариты, колея, радиус колеса, позиции сенсоров), launch-файла с OpaqueFunction для обхода пробелов в пути, тестов структуры URDF (проверка parent'ов и offset'а lidar_link), диагностика ошибок запуска, оформление evidence дефекта (parent lidar_link = camera_link) и его исправления
- Как результат был проверен независимо: все команды выполняются в WSL с реальным ROS 2 Jazzy, вывод xacro/check_urdf, tf2_echo, tf2_tools view_frames, ros2 topic info/echo с QoS-флагами и pytest сохранён в evidence/pr06/; дефект воспроизведён (tf2_echo: [0.560, 0.000, 0.760], test_lidar_parent FAILED) и исправлен (tf2_echo: [0.280, 0.000, 0.380], 5 passed)

### Если ИИ не использовался

ИИ не использовался (`ai_used: false` в отчёте этой ПР).