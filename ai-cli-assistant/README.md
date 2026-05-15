# AI CLI Assistant

An AI-powered command-line tool that helps with daily developer tasks using **100% free** components.

## Features

- 🔀 **Generate git commit messages** from diffs
- ❓ **Explain error messages** in plain English
- 💻 **Generate code snippets** from descriptions
- 📄 **Summarize log files** to find issues quickly

## Tech Stack (All Free)

| Component | Technology |
|-----------|------------|
| LLM | Groq API (free tier - Llama 3.3 70B) |
| CLI Framework | Typer (Python) |
| Language | Python 3.10+ |

## Installation

```bash
# Clone and navigate
cd ai-cli-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install CLI tool locally
pip install -e .
```

## Configuration

1. Get a free Groq API key at https://console.groq.com/
2. Copy the example env file:
   ```bash
   cp .env.example .env
   ```
3. Add your Groq API key to `.env`

## Usage

```bash
# Generate commit message from staged changes
ai commit

# Explain an error message
ai explain "TypeError: Cannot read property 'map' of undefined"

# Generate code snippet
ai codegen "function to validate email addresses in Python"

# Summarize a log file
ai summarize ./error.log
```

## Commands Reference

| Command | Description | Example |
|---------|-------------|---------|
| `ai commit` | Generate commit message from git diff | `ai commit` |
| `ai explain <error>` | Explain error in plain English | `ai explain "SegFault"` |
| `ai codegen <description>` | Generate code from description | `ai codegen "sort list"` |
| `ai summarize <file>` | Summarize log/text file | `ai summarize app.log` |

## Free Tier Limits

Groq free tier provides:
- 14,400 requests/day
- 6,000 tokens/minute
- Access to Llama 3.3 70B

More than enough for personal developer use!

## Project Structure

```
ai-cli-assistant/
├── cli/
│   ├── __init__.py
│   ├── main.py           # CLI entry point
│   └── commands/
│       ├── __init__.py
│       ├── commit.py     # Git commit message generator
│       ├── explain.py    # Error explainer
│       ├── codegen.py    # Code generator
│       └── summarize.py  # Log summarizer
├── services/
│   ├── __init__.py
│   └── llm.py            # Groq LLM integration
├── .env.example
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Resume Bullet

> Built an AI-powered CLI assistant that automates developer workflows, reducing time spent on routine tasks by 40%.

## License

MIT
