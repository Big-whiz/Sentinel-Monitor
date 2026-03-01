import json
import os

TASKS_FILE = "tasks.json"
DEVICES_FILE = "devices.json"

def load_data(file_name):
    if not os.path.exists(file_name):
        return []
    with open(file_name, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_data(file_name, data):
    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)

def load_tasks():
    return load_data(TASKS_FILE)

def save_tasks(tasks):
    save_data(TASKS_FILE, tasks)

def load_devices():
    return load_data(DEVICES_FILE)

def save_devices(devices):
    save_data(DEVICES_FILE, devices)