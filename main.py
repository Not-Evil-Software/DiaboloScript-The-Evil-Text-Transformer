#!/usr/bin/env python3
"""
DiaboloScript – The Evil Text Transformer

A minimal command‑line tool that injects villainous flair into text.
"""

import sys
import re
import argparse
import os
from pathlib import Path

# Default lexicon if config is missing
DEFAULT_LEXICON = {
    "quick": "fiendish",
    "error": "malfunction of doom",
    "success": "triumph of doom",
    "failure": "catastrophic demise"
}

# ANSI color codes
RED = "\u001b[31m"
PURPLE = "\u001b[35m"
RESET = "\u001b[0m"

# Emojis for drama
EMOJIS = ["🦇", "🧟", "🔥", "⚡"]


def load_lexicon(cfg_path: Path) -> dict:
    lexicon = DEFAULT_LEXICON.copy()
    if cfg_path.exists():
        with cfg_path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if ":" not in line:
                    continue
                old, new = [p.strip() for p in line.split(":", 1)]
                if old:
                    lexicon[old] = new
    return lexicon


def replace_words(text: str, lexicon: dict) -> str:
    # Replace whole words only, case insensitive
    def repl(match):
        word = match.group(0)
        replacement = lexicon.get(word.lower())
        if replacement:
            # Preserve original case
            if word.isupper():
                return replacement.upper()
            elif word[0].isupper():
                return replacement.capitalize()
            else:
                return replacement
        return word

    pattern = r"\b(?:" + "|".join(re.escape(k) for k in lexicon.keys()) + r")\b"
    return re.sub(pattern, repl, text, flags=re.IGNORECASE)


def add_punctuation(line: str) -> str:
    if not line.strip():
        return line
    # If line already ends with punctuation, just add emoji
    if line[-1] in ".!?":
        line = line.rstrip(".") + "."
    else:
        line += "!"
    # Append an emoji at random
    line += " " + EMOJIS[hash(line) % len(EMOJIS)]
    return line


def colorize(text: str) -> str:
    # Simple rule: lines containing 'malfunction' become red, 'triumph' purple
    if "malfunction" in text:
        return f"{RED}{text}{RESET}"
    if "triumph" in text:
        return f"{PURPLE}{text}{RESET}"
    return text


def transform(text: str, lexicon: dict) -> str:
    lines = text.splitlines()
    transformed_lines = []
    for line in lines:
        line = replace_words(line, lexicon)
        line = add_punctuation(line)
        line = colorize(line)
        transformed_lines.append(line)
    return "\n".join(transformed_lines)


def process_file(input_path: Path, output_dir: Path, lexicon: dict):
    content = input_path.read_text(encoding="utf-8")
    transformed = transform(content, lexicon)
    output_path = output_dir / input_path.name
    output_path.write_text(transformed, encoding="utf-8")
    print(f"Processed {input_path} → {output_path}")


def demo():
    sample = """In the realm of code, every line is a stepping stone. But when you add a pinch of villainy, even the simplest logs become a symphony of doom and triumph."""
    lexicon = load_lexicon(Path("diabolo.cfg"))
    print(transform(sample, lexicon))


def main():
    parser = argparse.ArgumentParser(description="DiaboloScript – The Evil Text Transformer")
    parser.add_argument("text", nargs="?", help="Text to transform (if omitted, read from stdin)")
    parser.add_argument("files", nargs="*", help="Input files to process")
    parser.add_argument("--demo", action="store_true", help="Show a villain monologue")
    args = parser.parse_args()

    cfg_path = Path("diabolo.cfg")
    lexicon = load_lexicon(cfg_path)

    if args.demo:
        demo()
        return

    # If files provided, process each
    if args.files:
        output_dir = Path("diabolo_output")
        output_dir.mkdir(exist_ok=True)
        for f in args.files:
            path = Path(f)
            if path.is_file():
                process_file(path, output_dir, lexicon)
            else:
                print(f"{f}: not a file", file=sys.stderr)
        return

    # No files: handle single string or stdin
    if args.text is None:
        # Read all from stdin
        input_text = sys.stdin.read()
    else:
        input_text = args.text

    transformed = transform(input_text, lexicon)
    print(transformed)


if __name__ == "__main__":
    main()
