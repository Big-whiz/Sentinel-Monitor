import os
import subprocess
import threading
import time

from models import Device

def add_device(devices, label, ip):
    device = Device(label, ip)
    devices.append(device.to_dict())
    return f"Device '{label}' [{ip}] added."

def ping_device(device):
    param = '-n' if os.name == 'nt' else '-c'
    command = ['ping', param, '1', '-w', '1000', device['ip']]
    
    start_time = time.time()
    response = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    end_time = time.time()

    if response.returncode == 0:
        device['status'] = "ONLINE"
        device['latency'] = f"{round((end_time - start_time) * 1000, 2)}ms"
    else:
        device['status'] = "OFFLINE"
        device['latency'] = "TIMEOUT"

def scan_all_devices(devices):
    threads = []
    for d in devices:
        t = threading.Thread(target=ping_device, args=(d,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return "Scan complete."

def list_devices(devices):
    output = "\n--- Network Status ---"
    for d in devices:
        status_label = "[ONLINE]" if d['status'] == "ONLINE" else "[OFFLINE]"
        output += f"\n{status_label} {d['label']} ({d['ip']}) - {d['status']} | Latency: {d['latency']}"
    return output

def delete_device(devices, device_id):
    for i, d in enumerate(devices):
        if d['id'] == device_id:
            devices.pop(i)
            return "Device removed."
    return "Device ID not found."

def edit_device(devices, device_id, label=None, ip=None):
    for d in devices:
        if d['id'] == device_id:
            if label: d['label'] = label
            if ip: d['ip'] = ip
            return f"Device {device_id} updated."
    return "Device ID not found."