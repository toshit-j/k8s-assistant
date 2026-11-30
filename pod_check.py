status = "Pending"
restarts = 0
memory_mb = 1024
limit_mb = 2048
if status == "OOMKilled" or memory_mb >= limit_mb:
    print("out of memory")
elif restarts > 3:
    print("crash looping")
elif status == "Pending":
    print("waiting for a node")
else:
    print("healthy")

