import re

from mlx_lm import generate, load
from mlx_lm.sample_utils import make_sampler


# -----------------------------
# LLM
# -----------------------------

class LLM:

    def __init__(self):
        self.model, self.tokenizer = load("mlx-community/Qwen2.5-1.5B-Instruct-4bit")

        # Greedy sampler → deterministic output
        self.sampler = make_sampler(temp=0)

    def generate_response(self, messages):
        prompt = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )

        response = generate(
            self.model,
            self.tokenizer,
            prompt=prompt,
            max_tokens=80,
            sampler=self.sampler
        )

        return response.strip()



# -----------------------------
# Calculator Tool
# -----------------------------

class Calculator:
    def run(self, expression):
        try:
            return str(eval(expression))
        except Exception:
            return "Calculation error"


# -----------------------------
# Agent
# -----------------------------

class Agent:
    system_prompt = (
        "You are a helpful assistant.\n\n"
        "Rules:\n"
        "1. If the latest user message asks for arithmetic or contains a basic math "
        "expression like 12*4 or 7+3, respond with exactly "
        "TOOL:calculator(expression).\n"
        "2. For all other messages, answer the user's question directly in plain English.\n"
        "3. Never say 'normal response'. Never describe what kind of response you are giving.\n"
        "4. If you are not using the calculator tool, give the final answer itself."
    )

    def __init__(self):
        self.llm = LLM()
        self.calculator = Calculator()
        self.history = []

    def build_messages(self, user_input):
        return [
            {"role": "system", "content": self.system_prompt},
            *self.history,
            {"role": "user", "content": user_input},
        ]

    def generate(self, user_input):

        messages = self.build_messages(user_input)
        response = self.llm.generate_response(messages)

        # detect tool call
        match = re.fullmatch(r"\s*TOOL:calculator\(([^()]*)\)\s*", response)

        if match:
            expression = match.group(1).strip()  # calculator(4*6) => 4*6
            result = self.calculator.run(expression)
            return f"The answer is {result}"

        return response

    def run(self):

        print("Agent started")
        print("Commands: exit | clear\n")

        while True:

            user_input = input("You: ")

            if user_input.lower() == "exit":
                print("Agent exiting.")
                break

            if user_input.lower() == "clear":
                self.history = []
                print("Context cleared\n")
                continue

            answer = self.generate(user_input)

            print("Agent:", answer, "\n")

            self.history.append({"role": "user", "content": user_input})
            self.history.append({"role": "assistant", "content": answer})


# -----------------------------
# Run
# -----------------------------

agent = Agent()
agent.run()
