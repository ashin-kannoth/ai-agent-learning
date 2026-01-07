# Self-Improving AI Agent

## 🧠 Overview
This project implements an AI agent that improves its behavior over time by learning from its own mistakes. The agent performs a simple task (math problem solving) and decides whether to use a required tool.

## 🔧 Tools
- **Calculator** — used when a task requires arithmetic operations.

## 🧪 Task
Solve:
Math: 234 * 87

markdown
Copy code

## 🧾 Evaluation
Each run is evaluated for:
- Tool usage correctness
- Mistake types (e.g., missing a tool)

## 📈 Learning
The system stores past mistakes in a file (`memory.json`) and reduces the chance of repeating the same mistake.

## 🧩 Example Runs

Task: Math: 234 * 87
Agent Response: {'tool_used': 'calculator', ...}
Evaluation: Success

Task: Math: 234 * 87
Agent Response: {'tool_used': None, ...}
Evaluation: Did not use calculator

markdown
Copy code

Runs show improvement over time.

## ⚙ How to Use

1. Clone repo
2. Create a venv
3. Install Python
4. Run: python main.py

markdown
Copy code

## 🧠 Limitations
- Rule-based learning (not full RL)
⭐ 2. Add Example Logs File (Optional)
You can include a plain text file like example_runs.txt containing your console output to show learning clearly:

makefile
Copy code
Task: Math: 234 * 87
Evaluation: Did not use calculator

Task: Math: 234 * 87
Evaluation: Success
This makes your improvement easy to read
