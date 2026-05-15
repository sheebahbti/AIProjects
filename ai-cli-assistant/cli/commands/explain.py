"""Error explanation command."""

import sys
import typer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from services.llm import LLMService

console = Console()


def explain(
    error: str = typer.Argument(None, help="The error message to explain"),
    stdin: bool = typer.Option(False, "--stdin", "-i", help="Read error from stdin"),
):
    """Explain an error message in plain English.
    
    Provides what the error means, common causes, and how to fix it.
    
    Examples:
        ai explain "TypeError: Cannot read property 'map' of undefined"
        ai explain "ECONNREFUSED 127.0.0.1:5432"
        cat error.log | ai explain --stdin
    """
    # Get error from stdin if specified
    if stdin:
        error = sys.stdin.read().strip()
    
    if not error:
        console.print("[red]Please provide an error message to explain[/red]")
        console.print("Usage: ai explain \"your error message\"")
        console.print("   or: cat error.log | ai explain --stdin")
        raise typer.Exit(1)

    console.print("[dim]Analyzing error...[/dim]")
    
    try:
        llm = LLMService()
        explanation = llm.explain_error(error)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)

    # Display the error being explained
    console.print()
    console.print(Panel(
        f"[red]{error}[/red]",
        title="❌ Error",
        border_style="red"
    ))
    
    # Display explanation
    console.print()
    console.print(Panel(
        Markdown(explanation),
        title="💡 Explanation",
        border_style="green"
    ))
