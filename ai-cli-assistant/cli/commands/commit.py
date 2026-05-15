"""Git commit message generator command."""

import subprocess
import typer
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm

from services.llm import LLMService

console = Console()


def commit(
    staged: bool = typer.Option(True, "--staged/--all", "-s/-a", help="Use staged changes only or all changes"),
):
    """Generate a git commit message from current changes.
    
    Analyzes your git diff and generates a conventional commit message.
    """
    console.print("[dim]Analyzing git changes...[/dim]")
    
    # Get git diff
    try:
        if staged:
            diff = subprocess.check_output(
                ["git", "diff", "--cached"],
                stderr=subprocess.STDOUT,
                text=True
            )
        else:
            diff = subprocess.check_output(
                ["git", "diff"],
                stderr=subprocess.STDOUT,
                text=True
            )
    except subprocess.CalledProcessError as e:
        console.print(f"[red]Error running git diff: {e.output}[/red]")
        raise typer.Exit(1)
    except FileNotFoundError:
        console.print("[red]Git is not installed or not in PATH[/red]")
        raise typer.Exit(1)

    if not diff.strip():
        console.print("[yellow]No changes detected. Stage some changes first with 'git add'[/yellow]")
        raise typer.Exit(0)

    # Generate commit message
    console.print("[dim]Generating commit message...[/dim]")
    
    try:
        llm = LLMService()
        message = llm.generate_commit_message(diff)
    except Exception as e:
        console.print(f"[red]Error generating message: {e}[/red]")
        raise typer.Exit(1)

    # Display result
    console.print()
    console.print(Panel(
        message,
        title="📝 Generated Commit Message",
        border_style="green"
    ))
    console.print()

    # Ask to apply
    if Confirm.ask("Apply this commit message?"):
        try:
            subprocess.run(
                ["git", "commit", "-m", message],
                check=True
            )
            console.print("[green]✓ Commit created successfully![/green]")
        except subprocess.CalledProcessError as e:
            console.print(f"[red]Error creating commit: {e}[/red]")
            raise typer.Exit(1)
    else:
        console.print("[dim]Commit message copied to clipboard (if supported)[/dim]")
        # Optionally copy to clipboard
        try:
            subprocess.run(
                ["xclip", "-selection", "clipboard"],
                input=message.encode(),
                check=True
            )
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass  # Clipboard not available, that's okay
