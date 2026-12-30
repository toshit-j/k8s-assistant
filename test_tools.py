import subprocess

def describe_pod(name: str) -> tuple[str, bool]:
    result = subprocess.run(
        ["kubectl", "describe", "pod", name],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return result.stderr, True

    return result.stdout, False

def get_pod(name: str) -> tuple[str, bool]:
    result = subprocess.run(
        ["kubectl", "get", "pod", name, "-o", "json"],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return result.stderr, True

    return result.stdout, False

def get_logs(name: str, previous: bool) -> tuple[str, bool]:
    args = ["kubectl", "logs", name, "--all-containers=true"]
    if previous:
        args.append("--previous=true")
    result = subprocess.run(
        args,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return result.stderr, True

    return result.stdout, False

describe_pod_tool = {
    "type": "function",
    "name": "describe_pod",
    "description": "Fetches the kubectl describe output of given pod from live cluster",
    "parameters": {
        "type": "object",
        "properties": {"pod_name": {"type": "string"}},
        "required": ["pod_name"],
    },
}

get_pod_tool = {
    "type": "function",
    "name": "get_pod",
    "description": "Fetches the kubectl get output of given pod from live cluster",
    "parameters": {
        "type": "object",
        "properties": {"pod_name": {"type": "string"}},
        "required": ["pod_name"],
    },
}

get_logs_tool = {
    "type": "function",
    "name": "get_logs",
    "description": "Fetches the logs of all containers of given pod from live cluster. If previous is set, it returns logs of previous container.",
    "parameters": {
        "type": "object",
        "properties": {
            "pod_name": {"type": "string"},
            "previous": {"type": "boolean"},
        },
        "required": ["pod_name"],
    },
}

function_allowlist = ["describe_pod", "get_pod", "get_logs"]
function_map = {
    "describe_pod": describe_pod,
    "get_pod": get_pod,
    "get_logs": get_logs,
}

def run_tool(pod, function: str, args: dict) -> tuple[str, bool]:
    if function not in function_allowlist:
        return "blocking: function not in allowlist", True

    if pod != args["pod_name"]:
        return "blocking: requested pod name is different from input", True
    
    if function == "get_logs":
        return function_map[function](args["pod_name"], args.get("previous", False))
    return function_map[function](args["pod_name"])

print(run_tool("noconfig", "get_logs", {"pod_name": "noconfig", "previous": True}))