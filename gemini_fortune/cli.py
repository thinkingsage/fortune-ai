"""Command-line interface for Kismet Fortune."""
import json
import sys
from typing import Optional
import typer


app = typer.Typer(help="An evolutionary take on fortune-mod.")


def _handle_fortune_errors(func):
    """Handle common fortune generation errors."""
    try:
        return func()
    except ValueError as e:
        typer.echo(f"Configuration error: {e}", err=True)
        typer.echo("Set GEMINI_API_KEY environment variable", err=True)
        sys.exit(1)
    except RuntimeError as e:
        typer.echo(f"Error: {e}", err=True)
        sys.exit(1)


@app.command()
def fortune(
    prompt: str = typer.Argument("Tell me my fortune", help="Prompt for fortune generation"),
    format: str = typer.Option("text", "--format", "-f", help="Output format: text or json"),
    version: bool = typer.Option(False, "--version", help="Show version")
) -> None:
    """Generate a fortune using AI."""
    if version:
        typer.echo("kismet-fortune 0.2.1")
        return
    
    def _generate_fortune():
        from .fortune import FortuneGenerator
        generator = FortuneGenerator()
        fortune_text = generator.generate(prompt)
        
        if format == "json":
            output = {"fortune": fortune_text, "prompt": prompt}
            typer.echo(json.dumps(output, indent=2))
        else:
            typer.echo(fortune_text)
    
    _handle_fortune_errors(_generate_fortune)


@app.command()
def visualize(
    prompt: str = typer.Argument("Tell me my fortune", help="Prompt for visual fortune generation")
) -> None:
    """Generate a visual fortune using AI."""
    def _generate_visual_fortune():
        from .fortune import FortuneGenerator
        generator = FortuneGenerator()
        visual_fortune = generator.generate_visual(prompt)
        typer.echo(visual_fortune)
    
    _handle_fortune_errors(_generate_visual_fortune)


@app.command()
def tarot(
    prompt: str = typer.Argument("Tell me my fortune", help="Prompt for tarot reading")
) -> None:
    """Generate a 3-card tarot spread."""
    def _generate_tarot_reading():
        from .fortune import FortuneGenerator
        generator = FortuneGenerator()
        tarot_reading = generator.generate_tarot(prompt)
        typer.echo(tarot_reading)
    
    _handle_fortune_errors(_generate_tarot_reading)


def main() -> None:
    """Entry point for the CLI."""
    app()


if __name__ == "__main__":
    main()