# shabd-ai-assistant

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Assistant-blueviolet?style=for-the-badge)

A Python AI assistant with a smart built-in engine and a ready hook for a real AI API.

## Features

- **Smart chat** — greetings, help, about the author, time, date, jokes
- **Text summariser** — `summarise: <text>` returns the key sentences
- **Prompt helper** — `prompt summarise: <text>` builds ready-made AI prompts (summarise, explain, rewrite, brainstorm, code)
- **Calculator** — `calc: 12 * 8 + 5` safely evaluates maths
- **AI API hook** — set `AI_API_KEY` and implement `get_ai_response()` to connect a real AI model

## How to run

Requires Python 3.10 or newer. No extra packages needed.

```
git clone https://github.com/shabdvyas/shabd-ai-assistant.git
cd shabd-ai-assistant
python assistant.py
```

Then type a message and press Enter. Type `help` to see commands, `quit` to exit.

## Example

```
You: hello
Bot: Hello! I'm Shabd AI Assistant. Type 'help' to see what I can do.

You: calc: 25 * 4 + 10
Bot: 25 * 4 + 10 = 110

You: who made you
Bot: I was built by Shabd Vyas — AI Engineer and Grand Prize Winner of The Times of India AI Bootcamp.
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
- Instagram: https://www.instagram.com/shabdvyas.in


## Usage examples

Try these commands after starting the assistant:

```
You: help
You: summarise: Artificial intelligence is transforming how people work, learn and create. It helps automate tasks, analyse data and build smarter tools.
You: prompt explain: What is machine learning?
You: calc: 120 / 4 + 15
You: quit
```
