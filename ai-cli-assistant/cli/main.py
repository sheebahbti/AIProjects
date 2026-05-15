"""Main CLI entry point."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from cli.commands import commit, explain, codegen, summarize

app = typer.Typer(
    name="ai",
    help="🤖 AI-powered CLI assistant for developer tasks",
    add_completion=False,
)
console = Console()

# Register commands
app.command()(commit.commit)
app.command()(explain.explain)
app.command()(codegen.codegen)
app.command()(summarize.summarize)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """AI CLI Assistant - Your AI-powered developer companion."""
    if ctx.invoked_subcommand is None:
        console.print(Panel.fit(
            "[bold blue]AI CLI Assistant[/bold blue]\n\n"
            "Available commands:\n"
            "  [green]commit[/green]    - Generate git commit message from diff\n"
            "  [green]explain[/green]   - Explain error messages\n"
            "  [green]codegen[/green]   - Generate code from description\n"
            "  [green]summarize[/green] - Summarize log files\n\n"
            "Run [cyan]ai --help[/cyan] for more information.",
            title="🤖 AI Assistant",
            border_style="blue"
        ))


if __name__ == "__main__":
    app()
