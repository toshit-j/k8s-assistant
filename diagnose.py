def diagnose(status: str, restarts: int, memory_mb: int, limit_mb: int) -> str:
    if status == "OOMKilled" or memory_mb >= limit_mb:
        return "out of memory"
    elif restarts > 3:
        return "crash looping"
    elif status == "Pending":
        return "waiting for a node"
    else:
        return "healthy"

print("api:", diagnose("Running", 0, 1024, 2048))
print("worker1:", diagnose("Pending", 0, 1024, 2048))
print("worker2:", diagnose("Pending", 4, 1024, 2048))
print("worker3:", diagnose("OOMKilled", 0, 2048, 2048))
