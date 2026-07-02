import time
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

console = Console()

def print_header(title: str, style: str = "bold blue") -> None:
    """Print a styled header panel."""
    console.print(Panel(Text(title, justify="center", style=style), border_style=style, expand=False))

def print_success(message: str) -> None:
    """Print a success message in green."""
    console.print(f"[bold green]SUCCESS:[/bold green] {message}")

def print_error(message: str) -> None:
    """Print an error message in red."""
    console.print(f"[bold red]ERROR:[/bold red] {message}")

def print_info(message: str) -> None:
    """Print an info message in blue."""
    console.print(f"[bold blue]INFO:[/bold blue] {message}")

def print_order_summary(title: str, details: dict, style: str = "cyan") -> None:
    """
    Print a formatted summary box for order details exactly as requested.
    """
    console.print(f"\n[bold {style}]--------------------------[/bold {style}]")
    console.print(f"[bold {style}]{title}[/bold {style}]")
    console.print(f"[bold {style}]--------------------------[/bold {style}]\n")
    
    for key, value in details.items():
        console.print(f"{key} : {value}")
    console.print("")

def print_result(success: bool) -> None:
    """Print the final result text."""
    if success:
        console.print("[bold green]SUCCESS[/bold green]\n")
    else:
        console.print("[bold red]FAILED[/bold red]\n")
