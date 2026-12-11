import subprocess
import sys

monitor = subprocess.Popen([sys.executable, "monitor.py"])
dashboard = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "dashboard.py"])

try:
    dashboard.wait()
except KeyboardInterrupt:
    pass
finally:
    monitor.terminate()
    dashboard.terminate()