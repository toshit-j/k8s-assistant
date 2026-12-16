import json
import subprocess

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

with open("cases.json") as f:
    cases = json.load(f)
for case in cases:
    output = describe_pod(case["pod"])
    with open(f"fixtures/{case["pod"]}.txt", "w") as f:
        f.write(output)