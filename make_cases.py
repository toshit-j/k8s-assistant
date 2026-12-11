import json

cases = [
    {
        "pod": "badcmd",
        "label": "RunContainerError",
        "root_cause": "executable file 'start-server' not present in $PATH inside container",
        "fix": "specify only those executables in the command spec which exist in image",
    },
    {
        "pod": "crasher",
        "label": "CrashLoopBackOff",
        "root_cause": "container is made to crash with exit code 1",
        "fix": "fix the exit code in command spec",
    },
    {
        "pod": "hungry",
        "label": "Pending",
        "root_cause": "Node has 2 cpu, pod requests 50",
        "fix": "lower the pod requests to something the node can fit",
    },
    {
        "pod": "memhog",
        "label": "OOMKilled",
        "root_cause": "pod spec limits 100 Mi memory but container demands 150M",
        "fix": "update the memory value such that container demand <= pod limits",
    },
    {
        "pod": "noconfig",
        "label": "CreateContainerConfigError",
        "root_cause": "the env configmap (app-settings) in pod spec does not exist",
        "fix": "create the configmap or remove it from pod spec",
    },
    {
        "pod": "notready",
        "label": "Running, 0/1 Ready",
        "root_cause": "the /healthz endpoint in readiness probe does not exist in nginx image",
        "fix": "remove the readiness probe or update to an existing endpoint in nginx image",
    },
    {
        "pod": "typo",
        "label": "ImagePullBackOff",
        "root_cause": "image specified in pod spec has typo, should be nginx instead of nginxx",
        "fix": "update the image to nginx",
    },
    {
        "pod": "web",
        "label": "Running",
        "root_cause": "NA",
        "fix": "NA",
    },
]

with open("cases.json", "w") as f:
    json.dump(cases, f, indent=2)
with open("cases.json") as f:
    loaded = json.load(f)
print(loaded)