#!/usr/bin/env python3
"""
LinkedIn Content Scorer — command-line version.

Scores a draft LinkedIn post on six dimensions (60 points total) using the
Claude API and the shared prompt in ../prompts/linkedin_content_scorer.md.

Usage:
    python score.py "Excited to announce our Q3 results..."
    python score.py --file draft.txt
    python score.py --file draft.txt --audience "CFOs at mid-sized SaaS companies"
    python score.py --file draft.txt --positioning positioning.txt
    cat draft.txt | python score.py

Requires:
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY="your-key-here"

Author: Zsofia Raffa — https://zsofisticated.com  (MIT License)
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

DEFAULT_MODEL = os.environ.get("LINKEDIN_SCORER_MODEL", "claude-sonnet-5-5")
PROMPT_FILE = Path(__file__).resolve().parent.parent / "prompts" / "linkedin_content_scorer.md"


def load_system_prompt(path: Path = PROMPT_FILE) -> str:
    """Return the text inside the first ``` code block after the '## Prompt' heading."""
    text = path.read_text(encoding="utf-8")
    section = text.split("## Prompt", 1)[-1]
    match = re.search(r"```[^\n]*\n(.*?)\n```", section, re.DOTALL)
    if not match:
        raise ValueError(f"No prompt code block found in {path}")
    return match.group(1).strip()


def build_user_message(draft: str, audience: str | None, positioning: str | None) -> str:
    parts = [f"DRAFT POST:\n\"\"\"\n{draft.strip()}\n\"\"\""]
    if audience:
        parts.append(f"TARGET AUDIENCE: {audience.strip()}")
    if positioning:
        parts.append(f"POSITIONING STATEMENT:\n\"\"\"\n{positioning.strip()}\n\"\"\"")
    return "\n\n".join(parts)


def read_text_arg(value: str | None) -> str | None:
    """Accept either literal text or a path to a text file."""
    if not value:
        return None
    p = Path(value)
    if p.is_file():
        return p.read_text(encoding="utf-8")
    return value


def score(draft: str, audience: str | None = None, positioning: str | None = None,
          model: str = DEFAULT_MODEL, max_tokens: int = 3000) -> str:
    try:
        import anthropic
    except ImportError:
        sys.exit("Missing dependency. Run: pip install -r requirements.txt")

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Set your API key first: export ANTHROPIC_API_KEY=\"your-key-here\"")

    client = anthropic.Anthropic()
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=load_system_prompt(),
        messages=[{"role": "user", "content": build_user_message(draft, audience, positioning)}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


def main() -> None:
    parser = argparse.ArgumentParser(description="Score a LinkedIn post draft before you publish.")
    parser.add_argument("text", nargs="?", help="The draft post text (or use --file / stdin)")
    parser.add_argument("--file", "-f", help="Path to a text file containing the draft")
    parser.add_argument("--audience", "-a", help="Who the post is for (optional)")
    parser.add_argument("--positioning", "-p",
                        help="Positioning statement, as text or a path to a file (optional)")
    parser.add_argument("--model", "-m", default=DEFAULT_MODEL,
                        help=f"Claude model to use (default: {DEFAULT_MODEL})")
    parser.add_argument("--output", "-o", help="Also save the result to this file")
    args = parser.parse_args()

    if args.file:
        draft = Path(args.file).read_text(encoding="utf-8")
    elif args.text:
        draft = args.text
    elif not sys.stdin.isatty():
        draft = sys.stdin.read()
    else:
        parser.error("Give the draft as an argument, with --file, or via stdin.")

    if not draft.strip():
        parser.error("The draft is empty.")

    result = score(draft, args.audience, read_text_arg(args.positioning), args.model)
    print(result)

    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
        print(f"\nSaved to {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
