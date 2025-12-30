# Local AI Assistant using Ollama

## 📌 Project Overview
This project is a **Linux-based Local AI Assistant** that monitors system health, analyzes system logs, and provides **AI-generated troubleshooting and health summaries** using a local Large Language Model (LLM).

The system runs **completely offline** using **Ollama (LLaMA-3)**, ensuring data privacy and security.

---

## 🚀 Key Features
- 🔍 System log analysis with error and critical issue detection
- 🧠 AI-powered troubleshooting using a local LLM
- 📊 System monitoring (CPU, Memory, Disk usage)
- 🚨 Threshold-based alerts for system health
- 📝 AI-generated system health summaries
- 💾 Persistent logging of monitoring and AI reports
- ⏰ Automated execution using Linux cron jobs
- 🔐 Offline processing for enhanced security

---

## 🛠️ Technologies Used
- Ubuntu Linux (WSL on Windows 11)
- Python 3
- Ollama
- LLaMA-3 (Local LLM)
- psutil (System monitoring)
- Git & GitHub
- Linux cron jobs

---

## 📂 Project Structure
**three blockticks again**
---

## How the Project Works
1. Python collects system metrics (CPU, Memory, Disk).
2. Thresholds detect abnormal system behavior.
3. System data is sent to a **local AI model (LLaMA-3)** using Ollama.
4. AI generates a **human-readable system health summary**.
5. Reports are saved to log files.
6. Cron automates the monitoring process.

---

## How to Run

### Activate Virtual Environment
```bash
cd ~/local-ai-assistant
source venv/bin/activate
Run System Monitoring with AI Summary
python scripts/system_monitor.py

Run Log Analysis
python scripts/log_analyzer.py

Automation

The system monitoring script is scheduled using cron to run automatically at regular intervals and store reports without manual intervention.
