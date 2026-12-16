import json

with open("cases.json") as f:
    cases = json.load(f)
with open("results.json") as f:
    results = json.load(f)

score = 0
for case, result in zip(cases, results):
    if result["label"] == case["label"]:
        score += 1
        print("✅")
    else:
        print("❌")
    print("expected label:", case["label"], "model's label:", result["label"])
print("Score:", f"{score}/{len(results)}")