import os

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_FILE = os.path.join(BASE_DIR, "logs", "system.log")

def analyze_logs(log_file):
    print("🔍 Analyzing logs...\n")

    with open(log_file, "r") as file:
        for line in file:
            if "CRITICAL" in line or "ERROR" in line:
                print("❌", line.strip())
            elif "WARNING" in line:
                print("⚠", line.strip())

if __name__ == "__main__":
    analyze_logs(LOG_FILE)
