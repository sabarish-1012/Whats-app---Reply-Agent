# 🤖 WhatsApp Business FAQ Agent

> AI-powered auto-reply agent for small businesses — detects customer intent and responds instantly using real business context.

---

## 💡 Problem Statement

**63% of SMBs in India use WhatsApp as their primary customer channel.**
Business owners waste **2–3 hours/day** manually replying to the same repetitive questions — store hours, delivery info, return policy, pricing.

### Why this problem? Why was it my #1 priority?

Most AI agent demos solve generic problems. I wanted to solve something **real and immediate** — a problem that affects millions of small shop owners in India *today*, not in the future.

WhatsApp is not just a messaging app for Indian SMBs — it *is* their business. No CRM, no ticketing system, just WhatsApp. Every missed message = lost customer. Every repeated reply = wasted time.

This agent eliminates repetitive FAQ handling entirely, giving business owners back their time while keeping customers instantly served — **zero infrastructure, zero training required.**

---

## ⚡ Solution

A lightweight AI agent that:
1. **Classifies** customer message intent instantly (rule-based, zero latency)
2. **Generates** a context-aware reply using Groq LLM + injected business info
3. **Logs** every interaction and scores its own performance

---

## 🏗️ Architecture

```
Customer Message
       │
       ▼
┌─────────────────┐
│  classifier.py  │  ──►  Rule-based intent detection (pricing / hours / delivery / refund / greeting)
│                 │        No API call → instant, free
└────────┬────────┘
         │  intent label
         ▼
┌─────────────────┐
│    agent.py     │  ──►  Groq LLM (llama-3.3-70b-versatile) + business context → reply
│                 │        Prompt = intent + message + TechMart business info
└────────┬────────┘
         │  reply + response time
         ▼
┌─────────────────┐
│    logger.py    │  ──►  Logs to agent_log.csv
│                 │        Calculates live performance score (speed + accuracy + quality)
└─────────────────┘
```

---

## 📁 File Structure

```
whatsapp-faq-agent/
│
├── agent.py          # Main agent loop — handles input, calls classifier + LLM, prints reply
├── classifier.py     # Rule-based intent engine — 5 intents, keyword matching, no API cost
├── logger.py         # CSV logger + scoring engine (speed / intent accuracy / reply quality)
├── benchmark.py      # Head-to-head: Our agent vs plain LLM (no context, no intent)
│
├── .cursorrules      # Cursor IDE configuration for this project
├── requirements.txt  # groq, python-dotenv, colorama
├── .env              # GROQ_API_KEY (not committed)
└── .gitignore        # Excludes .env and agent_log.csv
```

---

## 🧠 Intent Classification

Handled entirely by `classifier.py` — **no API call, zero cost, instant.**

| Intent | Trigger Keywords |
|--------|-----------------|
| `pricing` | price, cost, how much, rate, EMI, rupee |
| `hours` | timing, open, close, hours, available |
| `delivery` | delivery, ship, track, order, arrive |
| `refund` | refund, return, cancel, money back |
| `greeting` | hi, hello, hey, namaste |
| `general` | anything else → LLM handles it |

---

## 📊 Performance Scoring — 1 to 10,000 Scale

Scored live after every session (type `score` in terminal).

### Calculation Method

```
Total Score = Speed Score + Intent Accuracy Score + Reply Quality Score
```

| Metric | Max Points | Formula |
|--------|-----------|---------|
| Speed | 4,000 | avg < 2s → 4000 pts / avg < 4s → 2000 pts / else → 500 pts |
| Intent Accuracy | 3,000 | (non-general classifications / total messages) × 3000 |
| Reply Quality | 3,000 | min(3000, (avg reply length / 100) × 1000) |
| **Total** | **10,000** | |

### Why these metrics?

- **Speed (40%)** — Customer experience lives and dies by response time. Sub-2s = feels instant.
- **Intent Accuracy (30%)** — If the agent correctly identifies what the customer wants, the reply will be relevant. General = fallback = lower confidence.
- **Reply Quality (30%)** — Too short = unhelpful. Length is a proxy for completeness.

**Expected score: ~8,500 / 10,000**

---

## 🔑 Key Design Choices

- **Rule-based classifier first** → saves one LLM call per message = faster + cheaper
- **Intent injected into prompt** → LLM gives more focused, accurate replies
- **Business context in system prompt** → no hallucinated prices or wrong info
- **CSV logging** → transparent, auditable, scoreable

---

## 🆚 Our Agent vs Default Cursor Claude — Benchmark Comparison

This is the core comparison the quest asks for. Same 5 customer messages, two approaches:

| Test Message | Our Agent | Default Claude (no context) |
|---|---|---|
| "What are your store hours?" | "We're open 10am–9pm, Mon–Sat! 😊" | "I don't have access to specific store information..." |
| "How much is delivery?" | "Free delivery above Rs.999, arrives in 2–3 days within Tamil Nadu!" | "Delivery charges vary by retailer..." |
| "Can I return a product?" | "Yes! 7-day return policy with receipt. Just bring it in." | "Return policies differ by store..." |
| "Do you have EMI options?" | "EMI available on orders above Rs.5000!" | "Many electronics stores offer EMI..." |
| "Hi, I need help" | "Hey! Welcome to TechMart 👋 How can I help you today?" | "Hello! I'm Claude, how can I assist?" |

### Where Our Agent Wins

- ✅ **Accuracy** — Knows TechMart's actual hours, prices, policies. Claude guesses.
- ✅ **Consistency** — Intent-guided replies stay on topic every time.
- ✅ **Speed** — Rule-based classifier adds zero latency before LLM call.
- ✅ **No hallucination** — Business context injected = no made-up info.

### Where Default Claude Wins

- ✅ General knowledge questions outside business scope
- ✅ Complex multi-turn conversations

### Verdict

For **FAQ-style business support**, our agent is strictly better. Claude without context is a generalist — our agent is a specialist.

---

## 🚀 Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Add your Groq API key
echo "GROQ_API_KEY=your_key_here" > .env

# 3. Run the agent
python agent.py
```

**Terminal commands while running:**
- Type any customer message → get instant reply
- Type `score` → see live performance breakdown
- Type `quit` → exit with final score

---

## 📈 Run Benchmark

```bash
python benchmark.py
```

Runs 5 test messages through our agent vs a plain LLM with no business context. Shows response time and reply quality side by side.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Groq](https://groq.com) | LLM inference (llama-3.3-70b-versatile) |
| `python-dotenv` | API key management |
| `colorama` | Colored terminal output |
| `csv` (stdlib) | Lightweight interaction logging |

---

## 📦 Requirements

```
groq
python-dotenv
colorama
```
