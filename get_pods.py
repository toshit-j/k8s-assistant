import json
import subprocess

result = subprocess.run(
    ["kubectl", "get", "pods", "-o", "json"],
    capture_output=True,
    text=True,
)

if result.returncode != 0:
    print(f"Error: {result.stderr}")
    exit(1)

pods = json.loads(result.stdout)
#print(pods)
for pod in pods["items"]:
    print(pod["metadata"]["name"])
    print(pod["status"]["phase"])
    print(pod["status"]["containerStatuses"][0]["restartCount"])
    print(pod["status"]["containerStatuses"][0]["state"].get("waiting", {}).get("message", ""))
    print("--------------------------------")