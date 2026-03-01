from fastapi import FastAPI, HTTPException
from storage import load_tasks, save_tasks, load_devices, save_devices
from fastapi.staticfiles import StaticFiles
import ai_logic
import network_logic as net_logic
import task_logic as t_logic
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

app = FastAPI(title="Sentinel Mega API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the frontend files automatically
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return {"message": "Sentinel Mega API is running. Visit /docs for the UI or /static/index.html for the Dashboard."}

# --- DEVICE ENDPOINTS ---

@app.get("/devices")
def get_devices():
    return load_devices()

@app.post("/scan")
def run_scan():
    devices = load_devices()
    if not devices:
        raise HTTPException(status_code=404, detail="No devices to scan.")
    net_logic.scan_all_devices(devices)
    save_devices(devices)
    return {"message": "Scan complete", "data": devices}

@app.post("/add-device")
def add_device_api(label: str, ip: str):
    devices = load_devices()
    message = net_logic.add_device(devices, label, ip)
    save_devices(devices)
    return {"message": message}

@app.get("/analyze")
def get_analysis():
    devices = load_devices()
    analyzed_data = ai_logic.analyze_devices(devices)
    save_devices(analyzed_data)
    return {"status": "Analysis Complete", "results": analyzed_data}

@app.delete("/delete-device/{device_id}")
def delete_device_api(device_id: int):
    devices = load_devices()
    message = net_logic.delete_device(devices, device_id)
    save_devices(devices)
    if "not found" in message.lower():
        raise HTTPException(status_code=404, detail=message)
    return {"message": message}

@app.patch("/edit-device/{device_id}")
def edit_device_api(device_id: int, label: Optional[str] = None, ip: Optional[str] = None):
    devices = load_devices()
    message = net_logic.edit_device(devices, device_id, label, ip)
    save_devices(devices)
    if "not found" in message.lower():
        raise HTTPException(status_code=404, detail=message)
    return {"message": message}

# --- TASK ENDPOINTS ---

@app.get("/tasks")
def get_tasks():
    return load_tasks()

@app.post("/add-task")
def add_task_api(title: str, priority: str = "MEDIUM"):
    tasks = load_tasks()
    message = t_logic.add_task(tasks, title, priority)
    save_tasks(tasks)
    return {"message": message}

@app.post("/complete-task/{task_id}")
def complete_task_api(task_id: int):
    tasks = load_tasks()
    message = t_logic.update_status(tasks, task_id)
    save_tasks(tasks)
    if "not found" in message.lower():
        raise HTTPException(status_code=404, detail=message)
    return {"message": message}

@app.delete("/delete-task/{task_id}")
def delete_task_api(task_id: int):
    tasks = load_tasks()
    message = t_logic.delete_task(tasks, task_id)
    save_tasks(tasks)
    if "not found" in message.lower():
        raise HTTPException(status_code=404, detail=message)
    return {"message": message}

@app.patch("/edit-task/{task_id}")
def edit_task_api(task_id: int, title: Optional[str] = None, priority: Optional[str] = None):
    tasks = load_tasks()
    message = t_logic.edit_task(tasks, task_id, title, priority)
    save_tasks(tasks)
    if "not found" in message.lower():
        raise HTTPException(status_code=404, detail=message)
    return {"message": message}
