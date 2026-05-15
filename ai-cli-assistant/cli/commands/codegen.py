"""Code generation command."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax

from services.llm import LLMService

console = Console()


def codegen(
    description: str = typer.Argument(..., help="Description of what code to generate"),
    language: str = typer.Option(None, "--lang", "-l", help="Target programming language"),
    output: str = typer.Option(None, "--output", "-o", help="Output file path"),
):
    """Generate code from a natural language description.
    
    Examples:
        ai codegen "function to validate email addresses"
        ai codegen "REST API endpoint for user login" --lang python
        ai codegen "React component for a toggle switch" -o Toggle.tsx
    """
    console.print(f"[dim]Generating code for: {description}[/dim]")
    
    try:
        llm = LLMService()
        code = llm.generate_code(description, language)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)

    # Clean up code (remove markdown code blocks if present)
    code = code.strip()
    if code.startswith("```"):
        lines = code.split("\n")
        # Remove first line (```language) and last line (```)
        if lines[-1].strip() == "```":
            lines = lines[1:-1]
        else:
            lines = lines[1:]
        code = "\n".join(lines)

    # Detect language for syntax highlighting
    detected_lang = language or detect_language(code, description)
    
    # Display result
    console.print()
    console.print(Panel(
        Syntax(code, detected_lang or "text", theme="monokai", line_numbers=True),
        title=f"💻 Generated Code ({detected_lang or 'text'})",
        border_style="blue"
    ))

    # Save to file if specified
    if output:
        try:
            with open(output, "w") as f:
                f.write(code)
            console.print(f"\n[green]✓ Code saved to {output}[/green]")
        except Exception as e:
            console.print(f"\n[red]Error saving file: {e}[/red]")
            raise typer.Exit(1)


def detect_language(code: str, description: str) -> str:
    """Detect the programming language from code or description."""
    description_lower = description.lower()
    
    # Check description for language hints
    lang_hints = {
        "python": "python",
        "javascript": "javascript",
        "typescript": "typescript",
        "react": "tsx",
        "java": "java",
        "rust": "rust",
        "go": "go",
        "golang": "go",
        "ruby": "ruby",
        "php": "php",
        "c++": "cpp",
        "cpp": "cpp",
        "c#": "csharp",
        "csharp": "csharp",
        "sql": "sql",
        "bash": "bash",
        "shell": "bash",
        "html": "html",
        "css": "css",
    }
    
    for hint, lang in lang_hints.items():
        if hint in description_lower:
            return lang
    
    # Check code patterns
    if "def " in code or "import " in code and "from " in code:
        return "python"
    if "function " in code or "const " in code or "=>" in code:
        return "javascript"
    if "func " in code and "package " in code:
        return "go"
    if "fn " in code and "let " in code:
        return "rust"
    
    return "text"
