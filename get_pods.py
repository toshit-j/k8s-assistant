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

def pod_reason(pod: dict) -> str:
    for condition in pod["status"].get("conditions", []):
        if condition.get("type", "") == "Ready":
            if condition.get("status", "") == "True":
                return "OK"
            else:
                continue
        if condition.get("type", "") == "ContainersReady" and condition.get("status", "") == "False":
            return pod["status"]["containerStatuses"][0]["state"].get("waiting", {}).get("reason", "")
        if condition.get("reason", "") != "":
            return condition["reason"]

pods = json.loads(result.stdout)
#print(pods)
for pod in pods["items"]:
    print(pod["metadata"]["name"])
    print(pod["status"]["phase"])
    print(pod_reason(pod))
    print("--------------------------------")