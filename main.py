"""promptpulse CLI."""

import typer
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from typing import Optional

from promptpulse import analyze, improve, __version__

app = typer.Typer(
    name="promptpulse",
    help="⚡ Analyze, score and improve your prompts before sending them to any LLM.",
    add_completion=False,
)
console = Console()


def _grade_color(score: int) -> str:
    if score >= 80:
        return "bold green"
    elif score >= 60:
        return "bold yellow"
    return "bold red"


def _score_emoji(score: int) -> str:
    if score >= 80:
        return "✅"
    elif score >= 60:
        return "⚠️ "
    return "❌"


@app.command()
def version():
    """Show the current version."""
    console.print(f"⚡ promptpulse [bold]{__version__}[/bold]")


@app.command()
def analyze_cmd(
    prompt: Optional[str] = typer.Argument(None, help="Prompt text to analyze"),
    file: Optional[Path] = typer.Option(None, "--file", "-f", help="Read prompt from file"),
    json_output: bool = typer.Option(False, "--json", help="Output as JSON"),
    min_score: int = typer.Option(0, "--min-score", help="Exit with error if below this score"),
):
    """Analyze and score a prompt."""
    if file:
        prompt = file.read_text().strip()
    if not prompt:
        console.print("[red]Error:[/red] Provide a prompt or use --file")
        raise typer.Exit(1)

    result = analyze(prompt)

    if json_output:
        import json
        console.print(json.dumps({
            "score": result.score,
            "grade": result.grade,
            "issues": result.issues,
            "suggestions": result.suggestions,
            "breakdown": result.breakdown,
        }, indent=2))
        return

    color = _grade_color(result.score)
    emoji = _score_emoji(result.score)

    console.print()
    console.print(Panel.fit(
        f"[bold]Score: [{color}]{result.score}/100[/{color}] (Grade: [{color}]{result.grade}[/{color}]) {emoji}[/bold]",
        title="⚡ promptpulse",
        border_style="bright_black",
    ))

    if result.issues:
        console.print("\n[bold]Issues found:[/bold]")
        for issue in result.issues:
            console.print(f"  [red]✗[/red] {issue}")

    if result.suggestions:
        console.print("\n[bold]Suggestions:[/bold]")
        for s in result.suggestions:
            console.print(f"  [blue]→[/blue] {s}")

    # Breakdown table
    table = Table(box=box.SIMPLE, show_header=True, header_style="bold bright_black")
    table.add_column("Criterion", style="dim")
    table.add_column("Score", justify="right")
    for key, val in result.breakdown.items():
        c = _grade_color(val)
        table.add_row(key.replace("_", " ").title(), f"[{c}]{val}[/{c}]")

    console.print()
    console.print(table)

    if result.score < min_score:
        raise typer.Exit(1)


@app.command()
def improve_cmd(
    prompt: Optional[str] = typer.Argument(None, help="Prompt to improve"),
    file: Optional[Path] = typer.Option(None, "--file", "-f"),
):
    """Improve a prompt automatically."""
    if file:
        prompt = file.read_text().strip()
    if not prompt:
        console.print("[red]Error:[/red] Provide a prompt or use --file")
        raise typer.Exit(1)

    with console.status("Analyzing and improving prompt..."):
        result = improve(prompt)

    console.print()
    console.print(Panel(
        f"[dim]Original ({result.original_score}/100):[/dim]\n{result.original}\n\n"
        f"[bold green]Improved ({result.score}/100):[/bold green]\n[bold]{result.prompt}[/bold]",
        title=f"⚡ +{result.improvement} points",
        border_style="green",
    ))


# Aliases for discoverability
app.command(name="analyze")(analyze_cmd)
app.command(name="improve")(improve_cmd)


if __name__ == "__main__":
    app()
