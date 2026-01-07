# main.py
import json
from agent import agent_run
from evaluator import evaluate

with open("memory.json", "r") as f:
    memory = json.load(f)

task = "Math: 234 * 87"

response = agent_run(task, memory)
success, message = evaluate(task, response)

print("Task:", task)
print("Agent Response:", response)
print("Evaluation:", message)

memory["total_runs"] += 1

if not success:
    memory["math_without_calculator"] += 1

with open("memory.json", "w") as f:
    json.dump(memory, f, indent=2)
