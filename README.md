# Local AI Assistant using Ollama

## 📌 Project Overview
This project is a Linux-based **Local AI Assistant** built using **Ollama** and **LLaMA-3** that analyzes system logs, detects critical issues, and provides AI-generated troubleshooting suggestions.  
The entire system runs **offline**, ensuring data privacy and security.

---

## 🛠️ Technologies Used
- Ubuntu Linux (WSL on Windows 11)
- Python 3
- Ollama
- LLaMA-3 (Local LLM)
- Git & GitHub

---

## 📂 Project Structure
local-ai-assistant/
├── assistant.py
├── logs/
│ └── system.log
├── scripts/
│ ├── log_analyzer.py
│ └── system_monitor.py
└── README.md
---

## ⚙️ Features
- Offline AI-powered log analysis
- Automatic detection of ERROR and CRITICAL logs
- AI-generated system troubleshooting suggestions
- System monitoring (CPU, Memory, Disk)
- Linux automation-ready (cron compatible)

---

## 🚀 How to Run the Project

### 1️⃣ Install Ollama
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama32️⃣ Download AI Model
ollama pull llama3

3️⃣ Run Log Analyzer
python3 scripts/log_analyzer.py

4️⃣ Run AI Assistant
python3 assistant.py
👤 Author

Srikanth
Aspiring DevOps / Cloud Engineer
