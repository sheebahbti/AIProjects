"""Log file summarization command."""

import sys
from pathlib import Path
import typer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from services.llm import LLMService

console = Console()


def summarize(
    file: Path = typer.Argument(None, help="Path to log file to summarize"),
    stdin: bool = typer.Option(False, "--stdin", "-i", help="Read from stdin"),
    lines: int = typer.Option(None, "--lines", "-n", help="Only read last N lines"),
):
    """Summarize a log file to identify issues and key events.
    
    Provides:
    - Brief summary of what happened
    - Errors and warnings found
    - Potential issues or concerns
    - Recommended actions
    
    Examples:
        ai summarize ./application.log
        ai summarize /var/log/nginx/error.log --lines 100
        tail -500 app.log | ai summarize --stdin
    """
    # Get log content
    if stdin:
        content = sys.stdin.read()
    elif file:
        if not file.exists():
            console.print(f"[red]File not found: {file}[/red]")
            raise typer.Exit(1)
        
        try:
            content = file.read_text()
        except Exception as e:
            console.print(f"[red]Error reading file: {e}[/red]")
            raise typer.Exit(1)
    else:
        console.print("[red]Please provide a file path or use --stdin[/red]")
        console.print("Usage: ai summarize <file>")
        console.print("   or: cat log.txt | ai summarize --stdin")
        raise typer.Exit(1)

    # Handle --lines option
    if lines:
        content_lines = content.split("\n")
        content = "\n".join(content_lines[-lines:])

    if not content.strip():
        console.print("[yellow]Log file is empty[/yellow]")
        raise typer.Exit(0)

    # Show stats
    line_count = len(content.split("\n"))
    console.print(f"[dim]Analyzing {line_count} lines...[/dim]")
    
    try:
        llm = LLMService()
        summary = llm.summarize_log(content)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)

    # Display result
    console.print()
    source = str(file) if file else "stdin"
    console.print(Panel(
        Markdown(summary),
        title=f"📋 Log Summary ({source})",
        border_style="blue"
    ))
