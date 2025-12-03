# System Health Monitor

A simple Python tool that checks basic system health and logs the results.  
Useful for Technical Support / Application Support style roles.

## 🔧 What it does

- Reads **CPU usage** (%)
- Reads **RAM (memory) usage** (%)
- Checks **disk usage** (% used)
- Logs a line to `health_log.txt` with:
  - timestamp
  - CPU %
  - RAM %
  - disk %
- Prints warnings if:
  - CPU > 80%
  - RAM > 80%
  - Disk > 90%

## 🐍 How to run

```bash
pip install psutil
python health_monitor.py
```
