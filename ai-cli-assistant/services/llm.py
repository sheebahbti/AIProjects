"""LLM Service using Groq (free tier)."""

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class LLMService:
    """Service for interacting with Groq's free LLM API."""

    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

    def generate(self, prompt: str, system_prompt: str = None, max_tokens: int = 1024) -> str:
        """Generate a response from the LLM.
        
        Args:
            prompt: The user prompt
            system_prompt: Optional system prompt for context
            max_tokens: Maximum tokens in response
            
        Returns:
            The generated text response
        """
        messages = []
        
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        
        messages.append({"role": "user", "content": prompt})

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=0.7,
        )

        return response.choices[0].message.content

    def generate_commit_message(self, diff: str) -> str:
        """Generate a git commit message from a diff."""
        system_prompt = """You are a helpful assistant that generates clear, concise git commit messages.
Follow conventional commit format: type(scope): description
Types: feat, fix, docs, style, refactor, test, chore
Keep the first line under 72 characters.
Add a blank line and bullet points for details if the change is complex."""

        prompt = f"""Generate a git commit message for the following diff:

```diff
{diff}
```

Respond with only the commit message, no explanations."""

        return self.generate(prompt, system_prompt, max_tokens=256)

    def explain_error(self, error: str) -> str:
        """Explain an error message in plain English."""
        system_prompt = """You are a helpful programming assistant that explains errors clearly.
Provide:
1. What the error means in plain English
2. Common causes
3. How to fix it
Be concise but thorough."""

        prompt = f"""Explain this error message:

{error}"""

        return self.generate(prompt, system_prompt, max_tokens=512)

    def generate_code(self, description: str, language: str = None) -> str:
        """Generate code from a description."""
        system_prompt = """You are an expert programmer. Generate clean, well-commented code.
Include brief usage examples when helpful.
Only output the code, no explanations before or after."""

        lang_hint = f" in {language}" if language else ""
        prompt = f"""Generate code{lang_hint} for: {description}"""

        return self.generate(prompt, system_prompt, max_tokens=1024)

    def summarize_log(self, log_content: str) -> str:
        """Summarize a log file to identify issues."""
        system_prompt = """You are a log analysis expert. Analyze logs and provide:
1. A brief summary of what happened
2. Any errors or warnings found
3. Potential issues or concerns
4. Recommended actions
Be concise and focus on actionable insights."""

        # Truncate very long logs
        max_log_length = 8000
        if len(log_content) > max_log_length:
            log_content = log_content[:max_log_length] + "\n... [truncated]"

        prompt = f"""Analyze and summarize this log file:

```
{log_content}
```"""

        return self.generate(prompt, system_prompt, max_tokens=768)
