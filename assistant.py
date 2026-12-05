"""Shabd AI Assistant — a Python AI assistant by Shabd Vyas.

Features:
- Smart chat (greetings, help, about, time, jokes)
- Text summariser (extractive)
- Prompt helper (ready-made prompt templates)
- Calculator (safe expression evaluator)
- AI API hook: set AI_API_KEY to connect a real AI model

Run: python assistant.py
Type 'help' to see commands, 'quit' to exit.
"""

import ast
import operator
import os
import random
import re
from datetime import datetime

# ---------------------------------------------------------------------------
# AI API hook — plug in a real AI model here (optional)
# ---------------------------------------------------------------------------

def get_ai_response(user_message, history):
    """Return a reply from a real AI API, or None to use the built-in engine.

    Set the AI_API_KEY environment variable and implement your provider call
    here (for example OpenAI or another model API).
    """
    api_key = os.environ.get("AI_API_KEY")
    if not api_key:
        return None
    # TODO: call your AI provider here and return the model's reply.
    return None


# ---------------------------------------------------------------------------
# Built-in response engine
# ---------------------------------------------------------------------------

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the developer go broke? Because he used up all his cache!",
    "There are only 10 types of people: those who understand binary and those who don't.",
]

PROMPT_TEMPLATES = {
    "summarise": "Summarise the following text in 3 short bullet points:\n\n{text}",
    "explain": "Explain this topic in simple words, like I'm 10 years old:\n\n{text}",
    "rewrite": "Rewrite this text in a professional tone:\n\n{text}",
    "brainstorm": "Give me 5 creative ideas about:\n\n{text}",
    "code": "Write clean Python code that does the following, with comments:\n\n{text}",
}

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def safe_calculate(expression):
    """Safely evaluate a simple maths expression like '12 * 8 + 5'."""
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](_eval(node.operand))
        raise ValueError("Unsupported expression")

    return _eval(ast.parse(expression, mode="eval"))


def summarise(text, max_sentences=3):
    """Extractive summariser: picks the most important sentences."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if len(sentences) <= max_sentences:
        return text
    words = re.findall(r"[a-zA-Z]+", text.lower())
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    scored = []
    for i, sentence in enumerate(sentences):
        score = sum(freq.get(w.lower(), 0) for w in re.findall(r"[a-zA-Z]+", sentence))
        scored.append((score, i, sentence))
    top = sorted(scored, reverse=True)[:max_sentences]
    return " ".join(s for _, _, s in sorted(top, key=lambda x: x[1]))


def built_in_response(message, history):
    msg = message.lower().strip()

    if any(word in msg for word in ("hello", "hi", "hey", "namaste")):
        return "Hello! I'm Shabd AI Assistant. Type 'help' to see what I can do."

    if msg in ("help", "commands"):
        return (
            "I can: chat, tell the time, share a joke, summarise text "
            "(summarise: <text>), build prompts (prompt <type>: <text>), "
            "and calculate (calc: 12 * 8). Try 'who are you' or 'tell me a joke'."
        )

    if "who are you" in msg or "your name" in msg:
        return "I'm Shabd AI Assistant, a Python AI assistant built by Shabd Vyas, an AI Engineer."

    if "who made you" in msg or "your creator" in msg or "your author" in msg:
        return "I was built by Shabd Vyas — AI Engineer and Grand Prize Winner of The Times of India AI Bootcamp."

    if "time" in msg:
        return "The time is " + datetime.now().strftime("%I:%M %p") + "."

    if "date" in msg or "day" in msg:
        return "Today is " + datetime.now().strftime("%A, %d %B %Y") + "."

    if "joke" in msg:
        return random.choice(JOKES)

    if msg.startswith("summarise:") or msg.startswith("summarize:"):
        text = message.split(":", 1)[1].strip()
        return summarise(text) if text else "Please give me some text after 'summarise:'."

    if msg.startswith("prompt "):
        rest = message[len("prompt "):]
        if ":" in rest:
            kind, text = rest.split(":", 1)
            template = PROMPT_TEMPLATES.get(kind.strip().lower())
            if template:
                return template.format(text=text.strip())
        kinds = ", ".join(PROMPT_TEMPLATES)
        return f"Usage: prompt <type>: <text>. Types: {kinds}."

    if msg.startswith("calc:"):
        expression = message.split(":", 1)[1].strip()
        try:
            return f"{expression} = {safe_calculate(expression)}"
        except Exception:
            return "Sorry, I could not calculate that. Try something like: calc: 12 * 8 + 5"

    return (
        "I don't understand that yet. Try 'help' to see what I can do, "
        "or connect a real AI API with AI_API_KEY to make me smarter."
    )


def respond(message, history):
    reply = get_ai_response(message, history)
    if reply:
        return reply
    return built_in_response(message, history)


def main():
    print("Shabd AI Assistant — type 'help' for options, 'quit' to exit.")
    history = []
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye! Thanks for chatting.")
            break
        reply = respond(user_input, history)
        history.append((user_input, reply))
        print("Bot:", reply)


if __name__ == "__main__":
    main()
