import subprocess
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "logs", "system.log")

def get_critical_logs():
    issues = []
    with open(LOG_FILE, "r") as file:
        for line in file:
            if "ERROR" in line or "CRITICAL" in line:
                issues.append(line.strip())
    return "\n".join(issues)

def ask_ai(logs):
    prompt = f"""
You are a Linux system assistant.
Analyze the following system log errors and suggest solutions:

{logs}
"""

    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt,
        text=True,
        capture_output=True
    )
    return result.stdout

if __name__ == "__main__":
    logs = get_critical_logs()

    if logs:
        print("🤖 AI ANALYSIS:\n")
        response = ask_ai(logs)
        print(response)
    else:
        print("✅ No critical issues found.")
