"""
MiMo AI Agent - Intelligent Multi-Step Task Automation
Built for Xiaomi MiMo API (OpenAI-compatible endpoint)
Author: github.com/[your-username]
"""

import os
import json
import time
from openai import OpenAI

# ──────────────────────────────────────────────
#  CONFIG — swap base_url to MiMo when live
# ──────────────────────────────────────────────
BASE_URL  = os.getenv("MIMO_BASE_URL",  "https://api.xiaomimimo.com/v1")
API_KEY   = os.getenv("MIMO_API_KEY",   "your-api-key-here")
MODEL     = os.getenv("MIMO_MODEL",     "mimo-v2.5")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# ──────────────────────────────────────────────
#  TOOLS  (function calling)
# ──────────────────────────────────────────────
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search for information on the internet.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Perform mathematical calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "Math expression to evaluate"}
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "summarize_text",
            "description": "Summarize a block of text into key points.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text":        {"type": "string",  "description": "Text to summarize"},
                    "bullet_points": {"type": "integer", "description": "Number of bullet points"}
                },
                "required": ["text"]
            }
        }
    }
]

# ──────────────────────────────────────────────
#  MOCK TOOL EXECUTOR
# ──────────────────────────────────────────────
def execute_tool(name: str, args: dict) -> str:
    """Execute a tool call and return string result."""
    if name == "search_web":
        return f"[Mock Search] Top result for '{args['query']}': Found relevant information about this topic."
    
    elif name == "calculate":
        try:
            # safe eval for math only
            allowed = set("0123456789+-*/().,% ")
            expr = args["expression"]
            if all(c in allowed for c in expr):
                result = eval(expr)          # noqa: S307 — safe, allow-listed chars only
                return f"Result: {result}"
            return "Error: unsafe expression"
        except Exception as e:
            return f"Calculation error: {e}"
    
    elif name == "summarize_text":
        n = args.get("bullet_points", 3)
        text = args["text"]
        words = text.split()
        chunk = max(1, len(words) // n)
        bullets = [" ".join(words[i*chunk:(i+1)*chunk]) for i in range(n)]
        return "\n".join(f"• {b}" for b in bullets)
    
    return "Tool not found."

# ──────────────────────────────────────────────
#  AGENT LOOP
# ──────────────────────────────────────────────
class MiMoAgent:
    """
    A simple ReAct-style agent that:
      1. Receives a user task
      2. Decides which tools to call (multi-step)
      3. Executes tools and feeds results back
      4. Returns a final answer
    """

    SYSTEM_PROMPT = (
        "You are MiMo Agent, an intelligent AI assistant powered by Xiaomi MiMo. "
        "You can use tools to search the web, perform calculations, and summarize text. "
        "Think step-by-step, use tools when needed, and always provide a clear final answer."
    )

    def __init__(self, max_steps: int = 6):
        self.max_steps = max_steps

    def run(self, task: str, verbose: bool = True) -> str:
        messages = [
            {"role": "system",  "content": self.SYSTEM_PROMPT},
            {"role": "user",    "content": task}
        ]

        if verbose:
            print(f"\n{'='*60}")
            print(f"  TASK: {task}")
            print(f"{'='*60}")

        for step in range(self.max_steps):
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto"
            )

            msg = response.choices[0].message

            # ── Final answer (no tool call)
            if not msg.tool_calls:
                if verbose:
                    print(f"\n✅ FINAL ANSWER:\n{msg.content}")
                return msg.content

            # ── Process tool calls
            messages.append(msg)
            for tc in msg.tool_calls:
                fn_name = tc.function.name
                fn_args = json.loads(tc.function.arguments)

                if verbose:
                    print(f"\n🔧 Step {step+1} — calling tool: {fn_name}")
                    print(f"   args: {fn_args}")

                result = execute_tool(fn_name, fn_args)

                if verbose:
                    print(f"   result: {result}")

                messages.append({
                    "role":         "tool",
                    "tool_call_id": tc.id,
                    "content":      result
                })

        return "Max steps reached. Task incomplete."


# ──────────────────────────────────────────────
#  DEMO
# ──────────────────────────────────────────────
if __name__ == "__main__":
    agent = MiMoAgent()

    demo_tasks = [
        "What is 1337 * 42, and can you briefly explain why multiplication matters?",
        "Search for the latest Xiaomi MiMo AI model and summarize what you find in 3 points.",
        "Calculate the area of a circle with radius 7, then explain the formula used."
    ]

    for task in demo_tasks:
        agent.run(task)
        time.sleep(1)
