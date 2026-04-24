# 📧 Cold Email Sequencer

A Python CLI tool that generates personalized **5-stage cold email sequences** using **Claude claude-opus-4-6 (Anthropic API)**. Enter a prospect's details and get a complete, ready-to-send outreach sequence that doesn't read like a template.

> Built by [keviv777](https://github.com/keviv777) using Claude Code + Python

---

## 🧠 How It Works

```
[User Input]
 ├── Prospect Name
 ├── Company Name
 ├── Website / Context
 └── Your Offering
      │
      ▼
[Claude claude-opus-4-6 — Anthropic API]
      │
      ▼
[5-Stage Email Sequence Output]
 ├── Email 1 — Cold Intro (personalized hook)
 ├── Email 2 — Value Add (insight or resource)
 ├── Email 3 — Social Proof (case study/result)
 ├── Email 4 — Soft Ask (low-friction CTA)
 └── Email 5 — Breakup Email (final follow-up)
```

---

## ✨ Features

- ✅ **AI-generated** — Claude claude-opus-4-6 writes each email uniquely
- ✅ **5-stage sequence** — full outreach funnel, not just one email
- ✅ **Personalized per prospect** — no generic templates
- ✅ **CLI + importable** — use from terminal or import into your own app
- ✅ **Formatted output** — clean, copy-paste ready emails
- ✅ **Built with Claude Code** — AI-assisted development

---

## 🔧 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| Anthropic SDK | Claude claude-opus-4-6 API calls |
| argparse | CLI argument handling |
| Claude Code | AI-assisted development tool |

---

## 🚀 Setup & Usage

### 1. Clone the repo

```bash
git clone https://github.com/keviv777/cold-email-sequencer.git
cd cold-email-sequencer
```

### 2. Install dependencies

```bash
pip install anthropic
```

### 3. Set your Anthropic API key

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

Get your API key at: [console.anthropic.com](https://console.anthropic.com)

### 4. Run the tool

```bash
python cold_email_sequencer.py
```

Or import and call directly:

```python
from cold_email_sequencer import generate_sequence

sequence = generate_sequence(
    prospect_name="John Smith",
    company="Acme Corp",
    website="acme.com",
    your_offering="AI automation workflows"
)
print(sequence)
```

---

## 📄 Example Output

```
EMAIL 1 — Cold Intro
Subject: Quick thought on Acme Corp's lead follow-up

Hi John,

Noticed Acme Corp recently expanded into...
[personalized based on company context]

EMAIL 2 — Value Add
Subject: How companies like yours cut follow-up time by 60%
...

EMAIL 3 — Social Proof
...

EMAIL 4 — Soft Ask
...

EMAIL 5 — Breakup
...
```

---

## 📁 Files

```
cold-email-sequencer/
├── cold_email_sequencer.py   # Main Python script
├── cold_email_demo.html      # Visual demo UI
└── README.md
```

---

## ⚠️ Important

- Never hardcode your API key — always use environment variables
- This tool uses `claude-opus-4-6` which consumes API credits per run
- Get free credits to start at [console.anthropic.com](https://console.anthropic.com)

---

## 📄 License

MIT — free to use, modify, and build upon.
