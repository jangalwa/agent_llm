# Simple LLM Agent (MLX)

A minimal **LLM-powered agent** that runs locally on macOS using **MLX**.
The agent can answer questions and use a **calculator tool** for math expressions.

---

## Features

* Local LLM inference (no API)
* Calculator tool (`TOOL:calculator(expression)`)
* Conversation history
* Commands: `exit`, `clear`

---

## Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install mlx mlx-lm
```

---

## Run

```bash
python src/simple_agent_w_tool.py
```

The model (`mlx-community/Qwen2.5-1.5B-Instruct-4bit`) will download automatically on first run.

---

## Example

```
You: what is the capital of India?
Agent: The capital of India is New Delhi.

You: what is 12*7
Agent: The answer is 84

You: clear
Context cleared

You: exit
Agent exiting.
```

---

## How it Works

```
User input
   ↓
LLM reasoning
   ↓
Detect TOOL:calculator(...)
   ↓
Run calculator
   ↓
Return result
```

This demonstrates the **basic LLM agent loop** with tool usage and memory.
