# evaluator.py

def evaluate(task, agent_response):
    # Check if math task was answered without calculator
    if "math" in task.lower():
        if agent_response.get("tool_used") != "calculator":
            return False, "Did not use calculator for math task"

    # Check if tool was used but output ignored
    if agent_response.get("tool_used") and agent_response.get("tool_output") is None:
        return False, "Tool output was ignored"

    return True, "Success"
