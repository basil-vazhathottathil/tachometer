# 🚗 Revmeter — Realtime OBD-II RPM & Speed Dashboard (FastAPI + WebSockets)

My car doesn’t have a tachometer, so I built my own digital **revmeter** that reads engine data from an OBD-II sensor and displays it on my phone or on a small LED/OLED screen.  
This project uses **FastAPI**, **WebSockets**, and **uv** for lightweight, fast development.

---

## ⭐ Features
- 🔌 Reads engine data from any ELM327 OBD-II device  
- ⚡ Streams **RPM** and **Speed** in realtime using WebSockets  
- 🧪 Includes **obd_sim.py**, a simulation file for generating fake OBD values when no OBD device is connected  
- 📱 Can be consumed by a mobile app, web dashboard, or microcontroller  
- 🔄 Simple FastAPI backend with continuous background updates  
- 🖥️ Works on Windows, Linux, macOS, or Raspberry Pi  

---

### **About obd_sim.py**
`obd_sim.py` is a standalone simulation module that generates RPM and speed values using random data.  
It allows you to fully develop and test the backend—**even without the OBD device**.  
When the real OBD reader is available, this file can be replaced or extended with actual OBD-II commands.

---

## 🚀 How It Works
1. A background thread continuously updates RPM & speed (from the simulator or real OBD).  
2. FastAPI exposes:  
   - `/rpm` → latest RPM  
   - `/speed` → latest speed  
   - `/ws/live` → realtime WebSocket stream  
3. Any client (mobile app, web UI, ESP32) connects and receives the live data.

---

## 🔧 Running the Server (using uv)

### Install dependencies:
```sh
uv pip install fastapi "uvicorn[standard]" websockets python-obd

## 🛠 Switching From Simulator to Real OBD-II Reader

To start using actual OBD-II data, replace the simulated random values inside `obd_sim.py` with real OBD queries:

```python
import obd

# Connect to your OBD-II device
self.connection = obd.OBD("COM3", baudrate=9600, fast=False)

# Read RPM
self.rpm = self.connection.query(obd.commands.RPM).value

# Read vehicle speed
self.speed = self.connection.query(obd.commands.SPEED).value
