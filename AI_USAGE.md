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
