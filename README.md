# Sentinel Monitor Project

**Unified Security & Productivity Hub**

Sentinel Monitor is a comprehensive, locally-hosted dashboard that brings together intelligent network monitoring, global task management, and AI-driven predictive analytics into a single, premium glassmorphic interface. 

![Dashboard Preview](app/static/img/header-bg.png)  *(Note: See `app/static/index.html` for the live stylized UI)*

## Core Features

- **Network Monitoring**: Add specific IP addresses to your watchlist. Sentinel pings these devices to monitor latency and online status in real-time.
- **AI Diagnostics**: Employs a local AI heuristic engine (expandable to advanced ML models) to calculate a Health Score and Risk Level based on network stability and performance metrics.
- **Global Task Management**: Keep track of high, medium, and low priority tasks seamlessly next to your network statistics.
- **Premium UI**: Features a custom dual-theme architecture (Dark/Light mode) powered by Tailwind CSS. Enjoy deep Slate/Black or crisp white backgrounds, both adorned with rich Gold and Bronze glassmorphism accents.
- **Dual Interface**: Manage everything either through the elegant Web Dashboard or the powerful Command Line Interface (CLI).

## Architecture

The project is built on a lightweight, fast Python backend with a vanilla HTML/JS/Tailwind frontend.

- **Backend**: FastAPI (`app/api.py`), serving REST endpoints.
- **Frontend**: HTML5, Vanilla JavaScript (`app/static/app.js`), Tailwind CSS via CDN.
- **Storage**: JSON-based local storage (`app/tasks.json`, `app/devices.json`) for portability and simplicity without database overhead.
- **CLI**: `argparse`-powered command line application (`app/main.py`).

## Installation

1. Ensure you have Python 3.8+ installed.
2. Clone or download the repository.
3. Install the required dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

### 1. Web Dashboard (Recommended)

To launch the backend API and serve the dashboard, run the following from the `app/` directory:

```powershell
python -m uvicorn api:app --reload --host 127.0.0.1 --port 8000
```

Then, open your web browser and navigate to:
**[http://127.0.0.1:8000/static/index.html](http://127.0.0.1:8000/static/index.html)**

### 2. Command Line Interface (CLI)

You can manage your tasks and network devices directly from your terminal using `main.py` in the `app/` directory.

**Task Management:**
```powershell
# List all tasks
python main.py tasks list

# Add a task
python main.py tasks add "Update firewall rules" --priority HIGH

# Complete a task
python main.py tasks complete <task_id>

# Edit a task
python main.py tasks edit <task_id> --title "Updated Title" --priority LOW

# Delete a task
python main.py tasks delete <task_id>
```

**Network Management:**
```powershell
# List all monitored devices
python main.py network list

# Add a device
python main.py network add "Database Server" 192.168.1.100

# Ping/Scan all devices to update latency and status
python main.py network scan

# Run AI Analysis to update Health and Risk scores
python main.py network analyze

# Edit a device
python main.py network edit <device_id> --label "DB Server 1"

# Delete a device
python main.py network delete <device_id>
```

## Theme Customization

The dashboard utilizes a custom Tailwind CSS configuration injected directly into `index.html`. To modify the color palette, locate the `<script>` tag in the `<head>` of `index.html` and adjust the hex codes under `theme: { colors: { theme: { ... } } }`.

## License

MIT License. See `LICENSE` for more information.
