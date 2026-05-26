# 🤖 MiMo AI Agent

> A multi-step AI agent built on **Xiaomi MiMo API** — demonstrating tool-use, chain-of-thought reasoning, and autonomous task execution.

![Python](https://img.shields.io/badge/Python-3.10+-orange?style=flat-square&logo=python)
![MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-ff6b2b?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## ✨ What It Does

**MiMo AI Agent** is a ReAct-style (Reason + Act) agent that:

- 🧠 **Thinks step-by-step** before acting
- 🔧 **Uses tools** (web search, calculator, summarizer) autonomously
- 🔁 **Loops and adapts** based on tool results
- ✅ **Synthesizes** a final answer from all gathered context

The agent uses Xiaomi MiMo's OpenAI-compatible API, meaning it can plug into Claude Code, Cursor, or any OpenAI-compatible workflow.

---

## 🗂 Project Structure

```
mimo-ai-agent/
├── src/
│   └── agent.py          # Core agent loop (ReAct pattern)
├── demo/
│   └── index.html        # Interactive browser demo (no backend needed)
├── .env.example          # Environment variable template
├── requirements.txt      # Python dependencies
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/mimo-ai-agent.git
cd mimo-ai-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment

```bash
cp .env.example .env
# Edit .env and add your Xiaomi MiMo API key
```

### 4. Run the agent

```bash
python src/agent.py
```

### 5. Or open the browser demo

Just open `demo/index.html` in any browser — no backend required!

---

## 🔧 How the Agent Works

```
User Task
   │
   ▼
┌─────────────────────────────┐
│   MiMo LLM (reasoning)      │
│   "I need to search first"  │
└────────────┬────────────────┘
             │  tool_call: search_web(query)
             ▼
┌─────────────────────────────┐
│   Tool Executor             │
│   → returns result          │
└────────────┬────────────────┘
             │  result fed back to LLM
             ▼
┌─────────────────────────────┐
│   MiMo LLM (next step)      │
│   "Now I'll calculate..."   │
└────────────┬────────────────┘
             │  (repeats until done)
             ▼
       Final Answer ✅
```

---

## 🛠 Available Tools

| Tool | Description |
|------|-------------|
| `search_web` | Search for current information |
| `calculate` | Evaluate math expressions |
| `summarize_text` | Compress text into bullet points |

---

## 🌐 Live Demo

Open `demo/index.html` in your browser to see the agent trace in action — no API key needed for the visual demo.

---

## 💡 Why MiMo?

I've been building AI agents for a while, but **API resource limits** have always been the biggest bottleneck — limiting experimentation, scaling, and pushing agents to their full potential.

Xiaomi MiMo's 100T Token program is exactly the opportunity I've been waiting for. With proper API access, this agent can be extended to handle:
- Real-time web data pipelines
- Multi-agent coordination
- IoT + Xiaomi device automation
- Complex reasoning chains with 10+ steps

---

## 📄 License

MIT — feel free to fork, extend, and build on this.

---

<p align="center">Built with ❤️ for the <a href="https://100t.xiaomimimo.com/">Xiaomi MiMo 100T Creator Program</a></p>
