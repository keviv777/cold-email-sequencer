#!/usr/bin/env python3
"""
Cold Email Sequencer
====================
Generates a 5-stage personalized cold email sequence using Claude AI.

Usage:
    python cold_email_sequencer.py

Or import and call generate_sequence() directly.
"""

import anthropic
import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path


# ── Email stage definitions ────────────────────────────────────────────────
STAGES = [
    {
        "id": 1,
        "name": "Introduction",
        "description": "First touch — establish credibility, show you did your homework, soft CTA.",
        "tone": "confident and curious",
        "length": "short (4–6 sentences)",
    },
    {
        "id": 2,
        "name": "Follow-up 1",
        "description": "Gentle bump on the intro email, add one new insight or angle.",
        "tone": "friendly and persistent",
        "length": "very short (3–4 sentences)",
    },
    {
        "id": 3,
        "name": "Value Add",
        "description": "Lead with a resource, insight, or quick tip relevant to their business — no hard sell.",
        "tone": "helpful and expert",
        "length": "medium (5–7 sentences)",
    },
    {
        "id": 4,
        "name": "Case Study",
        "description": "Share a relevant success story with concrete results. Make it easy to see themselves in it.",
        "tone": "proof-driven and specific",
        "length": "medium (6–8 sentences)",
    },
    {
        "id": 5,
        "name": "Breakup",
        "description": "Final email — politely close the loop, leave the door open, no hard feelings.",
        "tone": "warm, gracious, and human",
        "length": "short (3–5 sentences)",
    },
]


# ── Core generation logic ──────────────────────────────────────────────────
def build_prompt(prospect: dict, stage: dict) -> str:
    return f"""You are an expert B2B cold email copywriter. Your emails are known for being:
- Highly personalized (you clearly researched the prospect)
- Concise and scannable — no fluff
- Conversation-starting, not pitch-y
- Ending with a single, low-friction call-to-action

Write a cold email for the following context:

PROSPECT DETAILS
----------------
Name:        {prospect['name']}
Company:     {prospect['company']}
Website:     {prospect['website']}

SENDER'S OFFERING
-----------------
{prospect['product']}

EMAIL STAGE
-----------
Stage {stage['id']} of 5 — {stage['name']}
Goal:   {stage['description']}
Tone:   {stage['tone']}
Length: {stage['length']}

INSTRUCTIONS
------------
1. Write a compelling subject line first, on its own line, prefixed with "Subject: "
2. Leave a blank line, then write the email body.
3. Address the prospect by first name only.
4. Reference something specific and real-looking about {prospect['company']} or their industry.
5. Keep the CTA to ONE clear ask — never more.
6. Do NOT use clichés like "I hope this email finds you well", "touching base", or "circle back".
7. Sign off naturally as: [Your Name] | [Your Title]

Output ONLY the subject line and email body. No commentary."""


def generate_email(client: anthropic.Anthropic, prospect: dict, stage: dict) -> dict:
    """Call Claude and return a dict with subject + body."""
    prompt = build_prompt(prospect, stage)

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=600,
        messages=[{"role": "user", "content": prompt}],
    )

    raw = message.content[0].text.strip()

    # Parse subject line
    subject_match = re.search(r"^Subject:\s*(.+)$", raw, re.MULTILINE | re.IGNORECASE)
    if subject_match:
        subject = subject_match.group(1).strip()
        # Body is everything after the subject line (skip blank lines)
        body_start = subject_match.end()
        body = raw[body_start:].lstrip("\n").strip()
    else:
        subject = f"[Stage {stage['id']}] {stage['name']}"
        body = raw

    return {
        "stage_id": stage["id"],
        "stage_name": stage["name"],
        "subject": subject,
        "body": body,
    }


def generate_sequence(
    name: str,
    company: str,
    website: str,
    product: str,
    output_dir: str = ".",
) -> str:
    """
    Generate the full 5-email sequence and save to a text file.

    Returns the path to the saved file.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "ANTHROPIC_API_KEY environment variable is not set.\n"
            "Export it with:  export ANTHROPIC_API_KEY='sk-ant-...'"
        )

    client = anthropic.Anthropic(api_key=api_key)

    prospect = {
        "name": name,
        "company": company,
        "website": website,
        "product": product,
    }

    print(f"\n{'='*60}")
    print(f"  Cold Email Sequencer  —  Target: {name} @ {company}")
    print(f"{'='*60}\n")

    emails = []
    for stage in STAGES:
        print(f"  Generating Stage {stage['id']}/5 — {stage['name']}...", end="", flush=True)
        email = generate_email(client, prospect, stage)
        emails.append(email)
        print(" done")

    # ── Build output text ──────────────────────────────────────────────────
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    separator = "─" * 60

    lines = [
        "╔══════════════════════════════════════════════════════════╗",
        "║           COLD EMAIL SEQUENCE — AI GENERATED            ║",
        "╚══════════════════════════════════════════════════════════╝",
        "",
        f"  Prospect  : {name}",
        f"  Company   : {company}",
        f"  Website   : {website}",
        f"  Generated : {timestamp}",
        "",
        separator,
        "",
    ]

    for email in emails:
        lines += [
            f"  EMAIL {email['stage_id']} OF 5  ·  {email['stage_name'].upper()}",
            separator,
            f"  Subject: {email['subject']}",
            "",
        ]
        # Indent each body line for clean readability
        for line in email["body"].splitlines():
            lines.append(f"  {line}")
        lines += ["", separator, ""]

    lines += [
        "  END OF SEQUENCE",
        separator,
        f"  Generated by Cold Email Sequencer using Claude claude-opus-4-6",
        f"  {timestamp}",
        "",
    ]

    output_text = "\n".join(lines)

    # ── Save file ──────────────────────────────────────────────────────────
    safe_company = re.sub(r"[^\w\-]", "_", company.lower())
    filename = f"email_sequence_{safe_company}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    output_path = Path(output_dir) / filename

    output_path.write_text(output_text, encoding="utf-8")

    print(f"\n  Saved → {output_path.resolve()}")
    print(f"{'='*60}\n")

    # Also print to console
    print(output_text)

    return str(output_path.resolve())


# ── CLI ────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="Generate a personalized 5-email cold outreach sequence using Claude AI.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cold_email_sequencer.py \\
      --name "Sarah Chen" \\
      --company "NovaTech Solutions" \\
      --website "https://novatech.io" \\
      --product "AI-powered sales analytics platform that helps B2B teams identify deal risks 3x faster"

  # Interactive mode (no flags needed):
  python cold_email_sequencer.py
        """,
    )
    parser.add_argument("--name",    help="Prospect full name")
    parser.add_argument("--company", help="Prospect's company name")
    parser.add_argument("--website", help="Prospect's company website URL")
    parser.add_argument("--product", help="Your product/service description (1–2 sentences)")
    parser.add_argument("--output",  help="Output directory (default: current dir)", default=".")

    args = parser.parse_args()

    # Interactive fallback if flags not provided
    def prompt(field: str, hint: str = "") -> str:
        suffix = f" ({hint})" if hint else ""
        value = input(f"  {field}{suffix}: ").strip()
        if not value:
            print(f"  Error: {field} cannot be empty.")
            sys.exit(1)
        return value

    if not all([args.name, args.company, args.website, args.product]):
        print("\n  Cold Email Sequencer — Interactive Mode")
        print("  Fill in the details below:\n")
        name    = args.name    or prompt("Prospect Name",    "e.g. Sarah Chen")
        company = args.company or prompt("Company Name",     "e.g. NovaTech Solutions")
        website = args.website or prompt("Company Website",  "e.g. https://novatech.io")
        product = args.product or prompt("Your Product/Service", "1–2 sentence description")
    else:
        name    = args.name
        company = args.company
        website = args.website
        product = args.product

    generate_sequence(
        name=name,
        company=company,
        website=website,
        product=product,
        output_dir=args.output,
    )


if __name__ == "__main__":
    main()
