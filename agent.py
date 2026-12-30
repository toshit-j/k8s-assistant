from dotenv import load_dotenv
from google import genai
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

load_dotenv()
client = genai.Client()

pod = "noconfig"

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=f"""You are helping debug pod {pod}.
It is running on a kind cluster with single node and 2 cores cpu.
Fetch the details from the cluster using available tools for debugging
Return me below in json output only (no other code lines) based on your analysis:
pod: pod name
label: the most accurate current state of the pod/ container
root_cause: reason for current state
fix: how to fix current state if any error""",
    tools=[describe_pod_tool, get_pod_tool, get_logs_tool])

for i in range(0,5):
    print(interaction.steps)
    inputs = []
    for step in interaction.steps:
        if step.type == "function_call":
            print(step.name, step.arguments, step.id)
            output, failed = run_tool(pod, step.name, step.arguments)
            print(output)
            inputs.append(
                {"type": "function_result",
                "call_id": step.id,
                "name": step.name,
                "result": output,
                "is_error": failed}
            )
    
    if len(inputs) == 0:
        print("Final Output:", interaction.output_text)
        exit(0)

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        tools=[describe_pod_tool, get_pod_tool, get_logs_tool],
        previous_interaction_id=interaction.id,
        input=inputs,
        )

print("gave up after 5 calls")
    
    