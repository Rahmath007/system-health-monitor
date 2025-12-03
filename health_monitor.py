import psutil
import shutil
from datetime import datetime

def get_cpu_usage():
    cpu = psutil.cpu_percent(interval=1)
    return cpu




def get_memory_usage():
    memory = psutil.virtual_memory()
    return memory.percent



def get_disk_usage(path="/"):
    disk = shutil.disk_usage(path)
    used_percentage = (disk.used / disk.total) * 100
    return used_percentage


def log_health_status(cpu, memory, disk):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{timestamp} | CPU: {cpu:.1f}% | RAM: {memory:.1f}% | Disk: {disk:.1f}%\n"
    
    with open("health_log.txt", "a") as file:
        file.write(line)
    
    print(line.strip())
    
    
def check_thresholds(cpu, memory, disk):
    warnings = []    
    
    if cpu > 80:
        warnings.append("High CPU usage detected!")
    if memory > 80:
        warnings.append("High Memory usage detected!")
    if disk > 90:
        warnings.append("High Disk usage detected!")
        
    if warnings:
        print("Warnings:", ",".join(warnings))
    else:
        print("All systems normal.")

def main(): 
    cpu = get_cpu_usage()
    memory = get_memory_usage()
    disk = get_disk_usage()
    print("=== System Health Monitor ===")
    log_health_status(cpu, memory, disk)
    check_thresholds(cpu, memory, disk)


if __name__ == "__main__":
    main()


