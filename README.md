# Clipboard Sync Python

A cross-platform local network clipboard synchronization tool written in Python.  
It allows multiple devices in the same network to share clipboard text in real-time.

**Disclaimer:** This tool is for research and educational purposes only.

---

## Features
- Real-time clipboard text sync over local network
- Multi-client support
- Terminal-based CLI tool

---

## Installation
```bash
git clone https://github.com/<your-username>/clipboard-sync-python.git
cd clipboard-sync-python
pip install -r requirements.txt

## Run the server
```bash
python sync.py

## Connect from another client (on same network)
```bash
telnet <server-ip> 5000

## Type messages and they will be broadcast to all connected clients
