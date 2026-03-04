# pacer-automation
Программа для генерации и автоматизации пробежек в Pacer

# Установка
1. Клонируйте репозиторий
```shell
git clone https://github.com/EldarSalmanow/pacer-automation
```
2. Создайте и активируйте виртуальную оболочку Python
```shell
python -m venv .venv
source .venv/bin/activate
```
3. Скачайте библиотеки Python
```shell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
4. Загрузите эмулятор Android
```shell
bash scripts/setup-emulator.sh
```
5. Заполните конфиг (_config.yaml_)

# Запуск
1. Запустите эмулятор
```shell
bash scripts/start-emulator.sh
```
2. Запустите основной скрипт
```shell
python src/app.py
```
