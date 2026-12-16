from dotenv import load_dotenv
from google import genai
import json
import time

def build_prompt(pod, details: str) -> str:
    prompt = f"""You are helping debug pod {pod}.
It is running on a kind cluster with single node and 2 cores cpu.
Here is what Kubernetes says:
{details}
Return me below in json output only (no other code lines) based on your analysis:
pod: pod name
label: the most accurate current state of the pod/ container
root_cause: reason for current state
fix: how to fix current state if any error"""
    return prompt

load_dotenv()
client = genai.Client()

with open("cases.json") as f:
    cases = json.load(f)

results = []
schema = {
    "type": "object",
    "properties": {
        "pod":        {"type": "string"},
        "label":      {"type": "string", "enum": ["Running", "Pending", "RunContainerError", "CreateContainerConfigError", "ImagePullBackOff", "OOMKilled", "NotReady", "CrashLoopBackOff"]},
        "root_cause": {"type": "string"},
        "fix":        {"type": "string"},
    },
    "required": ["pod", "label", "root_cause", "fix"],
}

for case in cases:
    pod = case["pod"]
    with open(f"fixtures/{pod}.txt") as f:
        details = f.read()
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=build_prompt(pod, details),
        generation_config={"temperature": 0},
        response_format=schema, 
    )
    print(interaction.output_text)
    results.append(json.loads(interaction.output_text))
    time.sleep(4)

with open("results.json", "w") as f:
    json.dump(results, f, indent=2)
