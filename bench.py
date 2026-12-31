import requests

print("prompt   ", "prompt_tokens   ", "TTFT (s)    ", "decode tok/s    ")
prompts = {"short":"Say hi"}

with open("fixtures/hungry.txt") as f:
    prompts["medium"] = f.read()
with open("fixtures/memhog.txt") as f:
    prompts["large"] = f.read()


for size, prompt in prompts.items():
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.2:3b",
            "prompt": prompt,
            "stream": False},
        timeout=300,
    )
    data = r.json()
    prompt_token = data["prompt_eval_count"]
    ttft = (data["prompt_eval_duration"] + data["load_duration"])/1e9
    eval_duration_s = data["eval_duration"]/1e9
    decode = data["eval_count"] / eval_duration_s
    print(f"{size}      ", f"{prompt_token:<8}     ", f"{ttft:.2f}     ", f"{decode:.1f}       ")