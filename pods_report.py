pods = [
    {"name": "api", "status": "Running", "restarts": 0},
    {"name": "worker-1", "status": "CrashLoopBackOff", "restarts": 10},
    {"name": "worker-2", "status": "Pending", "restarts": 0},
    {"name": "worker-3", "status": "Pending", "restarts": 4},
    {"name": "worker-4", "status": "Running", "restarts": 3},
]

status_report = {}
for pod in pods:
    status_report[pod["status"]] = status_report.get(pod["status"], 0) + 1
    if pod["status"] != "Running":
        print(f"Pod {pod["name"]} is not Running")
    

print(status_report)