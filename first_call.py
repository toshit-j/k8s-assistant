from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="I created a pod in Kubernetes but it's in Pending status with reason Unschedulable and message 0/1 nodes are available: 1 Insufficient cpu. preemption: 0/1 nodes are available: 1 Preemption is not helpful for scheduling. What is the problem and how can I fix it?",
    generation_config={"temperature": 0},
)

print(interaction.output_text)
print("tokens in:", interaction.usage.total_input_tokens,
      "tokens out:", interaction.usage.total_output_tokens)
