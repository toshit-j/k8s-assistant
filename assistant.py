import subprocess
from dotenv import load_dotenv
from google import genai
import json

def describe_pod(name: str) -> str:
    result = subprocess.run(
        ["kubectl", "describe", "pod", name],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        exit(1)

    return result.stdout

def build_prompt(pod: str) -> str:
    details = describe_pod(pod)
    prompt = f"""You are helping debug pod {pod}.
It is running on a kind cluster with single node and 2 cores cpu.
Here is what Kubernetes says:
{details}
Return me below in json output only (no other code lines) based on your analysis:
pod: pod name
label: pod current state
root_cause: reason for current state
fix: how to fix current state if any error"""
    return prompt

load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=build_prompt("notready"),
    generation_config={"temperature": 0},
)

print(interaction.output_text)
print("tokens in:", interaction.usage.total_input_tokens,
      "tokens out:", interaction.usage.total_output_tokens)
output = json.loads(interaction.output_text)
print(output["label"])