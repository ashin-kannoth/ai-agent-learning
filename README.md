# Self-Improving AI Agent

## Overview
This project implements an AI agent that improves its behavior over time by learning from its own mistakes.
The agent performs a task that requires tool usage and adapts based on past failures.

## Task
Solve a math problem by deciding whether to use a calculator tool.

## Tools
- Calculator: Used for arithmetic operations.

## Evaluation
After each run, the system evaluates whether:
- A required tool was used
- The tool output was correctly applied

## Learning Mechanism
Failures are recorded in a persistent memory file (`memory.json`).
Repeated mistakes reduce the probability of the agent skipping required tools in future runs.

## Demonstration
Early runs show incorrect behavior (tool not used).
Later runs show consistent success, proving improvement over time.

## Limitations
Learning is rule-based and probabilistic, not full reinforcement learning.
