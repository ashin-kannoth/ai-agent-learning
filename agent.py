
# agent.py
import random
from tools import calculator

def agent_run(task, memory):
    response = {
        "tool_used": None,
        "tool_output": None,
        "final_answer": None
    }

    # Learning: reduce mistake chance over time
    mistake_rate = max(0.7 - (memory.get("math_without_calculator", 0) * 0.2), 0.1)

    if "math" in task.lower():
        if random.random() > mistake_rate:
            response["tool_used"] = "calculator"
            response["tool_output"] = calculator(task.split(":")[-1])
            response["final_answer"] = response["tool_output"]
        else:
            response["final_answer"] = "I think the answer is 42"

    return response
