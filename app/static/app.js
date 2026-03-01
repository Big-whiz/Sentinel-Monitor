const API_BASE = "http://127.0.0.1:8000";

let itemToDeleteId = null;
let itemToDeleteType = null;

// --- Initialization ---
document.addEventListener('DOMContentLoaded', () => {
    fetchTasks();
    fetchDevices();
});

// --- Task Logic ---
async function fetchTasks() {
    const res = await fetch(`${API_BASE}/tasks`);
    const tasks = await res.json();
    renderTasks(tasks);
}

function renderTasks(tasks) {
    const list = document.getElementById('task-list');
    list.innerHTML = "";

    tasks.sort((a, b) => {
        const pMap = { HIGH: 1, MEDIUM: 2, LOW: 3 };
        return pMap[a.priority] - pMap[b.priority];
    });

    tasks.forEach(t => {
        const div = document.createElement('div');
        div.className = `p-4 rounded-xl border border-theme-brown/30 card-hover flex justify-between items-center ${t.status === 'COMPLETED' ? 'opacity-50 grayscale' : 'bg-[#fffaf0]/80 dark:bg-theme-black/60 shadow-[0_4px_12px_rgba(115,95,50,0.05)] dark:shadow-[0_4px_12px_rgba(0,0,0,0.3)]'}`;

        const priorityColors = { HIGH: 'text-red-400', MEDIUM: 'text-yellow-400', LOW: 'text-green-400' };

        div.innerHTML = `
            <div class="flex-1">
                <div class="font-bold cursor-pointer text-slate-800 dark:text-slate-200 hover:text-theme-brown dark:hover:text-theme-gold transition" onclick="completeTask(${t.id})">
                    ${t.status === 'COMPLETED' ? '<strike>' + t.title + '</strike>' : t.title}
                </div>
                <div class="text-xs uppercase font-bold tracking-widest ${priorityColors[t.priority]} mt-1 drop-shadow-md">
                    ${t.priority}
                </div>
            </div>
            <div class="flex space-x-2">
                <button type="button" onclick="openEditTaskModal(${t.id}, '${t.title.replace(/'/g, "\\'")}', '${t.priority}')" class="text-slate-400 hover:text-theme-brown dark:hover:text-theme-gold transition" title="Edit">
                    <svg class="w-5 h-5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path></svg>
                </button>
                <button type="button" onclick="deleteTask(${t.id})" class="text-slate-400 hover:text-red-500 transition" title="Delete">
                    <svg class="w-5 h-5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                </button>
            </div>
        `;
        list.appendChild(div);
    });
}

async function addTask() {
    const title = document.getElementById('task-input').value;
    const priority = document.getElementById('priority-input').value;
    if (!title) return;

    await fetch(`${API_BASE}/add-task?title=${encodeURIComponent(title)}&priority=${priority}`, { method: 'POST' });
    document.getElementById('task-input').value = "";
    fetchTasks();
}

async function completeTask(id) {
    await fetch(`${API_BASE}/complete-task/${id}`, { method: 'POST' });
    fetchTasks();
}

function deleteTask(id) {
    itemToDeleteId = id;
    itemToDeleteType = 'task';
    document.getElementById('delete-confirm-modal').classList.add('active');
}

async function submitEditTask() {
    const id = document.getElementById('edit-task-id').value;
    const title = document.getElementById('edit-task-title').value;
    const priority = document.getElementById('edit-task-priority').value;

    await fetch(`${API_BASE}/edit-task/${id}?title=${encodeURIComponent(title)}&priority=${priority}`, { method: 'PATCH' });
    closeModal('edit-task-modal');
    fetchTasks();
}

function openEditTaskModal(id, title, priority) {
    document.getElementById('edit-task-id').value = id;
    document.getElementById('edit-task-title').value = title;
    document.getElementById('edit-task-priority').value = priority;
    document.getElementById('edit-task-modal').classList.add('active');
}

// --- Device Logic ---
async function fetchDevices() {
    const res = await fetch(`${API_BASE}/devices`);
    const devices = await res.json();
    renderDevices(devices);
}

function renderDevices(devices) {
    const grid = document.getElementById('device-grid');
    grid.innerHTML = "";

    devices.forEach(d => {
        const div = document.createElement('div');
        div.className = "p-5 rounded-2xl border border-theme-brown/30 bg-[#fffaf0]/80 dark:bg-theme-black/60 shadow-[0_4px_12px_rgba(115,95,50,0.05)] dark:shadow-[0_4px_12px_rgba(0,0,0,0.3)] card-hover relative overflow-hidden";

        const statusColor = d.status === 'ONLINE' ? 'bg-green-500' : 'bg-red-500';
        const riskColor = d.risk_level === 'CRITICAL' ? 'text-red-500 drop-shadow-[0_0_5px_rgba(239,68,68,0.8)]' : (d.risk_level === 'WARNING' ? 'text-yellow-500 drop-shadow-[0_0_5px_rgba(234,179,8,0.8)]' : 'text-theme-gold drop-shadow-[0_0_5px_rgba(198,151,73,0.8)]');

        div.innerHTML = `
            <div class="flex justify-between items-start mb-4">
                <div>
                    <h3 class="font-bold text-lg text-slate-800 dark:text-white">${d.label}</h3>
                    <p class="text-xs text-theme-brown/80 dark:text-theme-gold/60 font-mono">${d.ip}</p>
                </div>
                <div class="flex items-center space-x-2">
                    <button type="button" onclick="openEditDeviceModal(${d.id}, '${d.label.replace(/'/g, "\\'")}', '${d.ip}')" class="text-slate-400 hover:text-theme-brown dark:hover:text-theme-gold transition" title="Edit">
                        <svg class="w-4 h-4 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z"></path></svg>
                    </button>
                    <button type="button" onclick="deleteDevice(${d.id})" class="text-slate-400 hover:text-red-500 transition" title="Delete">
                        <svg class="w-4 h-4 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                    </button>
                    <span class="flex h-3 w-3 rounded-full ${statusColor} shadow-[0_0_10px_currentColor] ml-2"></span>
                </div>
            </div>
            
            <div class="grid grid-cols-2 gap-4 mt-6">
                <div class="bg-white/60 dark:bg-theme-black/80 p-3 rounded-xl border border-theme-brown/20 shadow-inner">
                    <p class="text-[10px] uppercase text-theme-brown dark:text-theme-gold/70 font-bold mb-1">Latency</p>
                    <p class="font-mono text-sm text-slate-800 dark:text-white">${d.latency}</p>
                </div>
                <div class="bg-white/60 dark:bg-theme-black/80 p-3 rounded-xl border border-theme-brown/20 shadow-inner">
                    <p class="text-[10px] uppercase text-theme-brown dark:text-theme-gold/70 font-bold mb-1">Health</p>
                    <p class="font-bold text-sm ${riskColor}">${d.health_score}%</p>
                </div>
            </div>
            
            <div class="mt-4 flex justify-between items-center">
                <span class="text-[10px] font-bold uppercase ${riskColor} tracking-tighter">${d.risk_level}</span>
                <span class="text-[10px] text-theme-brown/60 dark:text-theme-gold/40">ID: ${d.id % 1000}</span>
            </div>
        `;
        grid.appendChild(div);
    });
}

async function addDevice() {
    const label = document.getElementById('dev-label').value;
    const ip = document.getElementById('dev-ip').value;
    if (!label || !ip) return;

    await fetch(`${API_BASE}/add-device?label=${encodeURIComponent(label)}&ip=${encodeURIComponent(ip)}`, { method: 'POST' });
    document.getElementById('dev-label').value = "";
    document.getElementById('dev-ip').value = "";
    fetchDevices();
}

async function submitEditDevice() {
    const id = document.getElementById('edit-device-id').value;
    const label = document.getElementById('edit-device-label').value;
    const ip = document.getElementById('edit-device-ip').value;

    await fetch(`${API_BASE}/edit-device/${id}?label=${encodeURIComponent(label)}&ip=${encodeURIComponent(ip)}`, { method: 'PATCH' });
    closeModal('edit-device-modal');
    fetchDevices();
}

function openEditDeviceModal(id, label, ip) {
    document.getElementById('edit-device-id').value = id;
    document.getElementById('edit-device-label').value = label;
    document.getElementById('edit-device-ip').value = ip;
    document.getElementById('edit-device-modal').classList.add('active');
}

function deleteDevice(id) {
    itemToDeleteId = id;
    itemToDeleteType = 'device';
    document.getElementById('delete-confirm-modal').classList.add('active');
}

async function executeDelete() {
    closeModal('delete-confirm-modal');
    if (!itemToDeleteId || !itemToDeleteType) return;

    try {
        if (itemToDeleteType === 'task') {
            const response = await fetch(`${API_BASE}/delete-task/${itemToDeleteId}`, { method: 'DELETE' });
            if (!response.ok) throw new Error("Delete failed");
            fetchTasks();
        } else if (itemToDeleteType === 'device') {
            const response = await fetch(`${API_BASE}/delete-device/${itemToDeleteId}`, { method: 'DELETE' });
            if (!response.ok) throw new Error("Delete failed");
            fetchDevices();
        }
    } catch (error) {
        console.error(`Error deleting ${itemToDeleteType}:`, error);
    } finally {
        itemToDeleteId = null;
        itemToDeleteType = null;
    }
}

async function runScan(btn) {
    btn.innerHTML = "Scanning...";
    btn.disabled = true;
    try {
        await fetch(`${API_BASE}/scan`, { method: 'POST' });
    } catch (e) {
        console.error("Scan failed", e);
    }
    btn.innerHTML = "Network Scan";
    btn.disabled = false;
    fetchDevices();
}

async function runAI(btn) {
    const originalText = btn.innerHTML;
    btn.innerHTML = "Analyzing...";
    btn.disabled = true;
    try {
        await fetch(`${API_BASE}/analyze`);
        btn.innerHTML = "Success!";
        btn.classList.replace('bg-theme-dark', 'bg-green-600');
        setTimeout(() => {
            btn.innerHTML = originalText;
            btn.classList.replace('bg-green-600', 'bg-theme-dark');
            btn.disabled = false;
        }, 2000);
    } catch (e) {
        console.error("Analysis failed", e);
        btn.innerHTML = "Error!";
        setTimeout(() => {
            btn.innerHTML = originalText;
            btn.disabled = false;
        }, 2000);
    }
    fetchDevices();
}

function closeModal(id) {
    document.getElementById(id).classList.remove('active');
}

function toggleTheme() {
    const html = document.documentElement;
    const moon = document.getElementById('theme-icon-moon');
    const sun = document.getElementById('theme-icon-sun');

    if (html.classList.contains('dark')) {
        html.classList.remove('dark');
        moon.classList.remove('hidden');
        sun.classList.add('hidden');
    } else {
        html.classList.add('dark');
        moon.classList.add('hidden');
        sun.classList.remove('hidden');
    }
}
