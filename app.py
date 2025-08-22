#made by team x cutehack
import requests
import time
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel

API_URL = "https://rb.kingraho.shop/numinfo.php?ajax=1&num={}"
console = Console()

def fetch_number_info(number: str):
    """Fetch number info from API"""
    try:
        response = requests.get(API_URL.format(number), timeout=10)
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list) and len(data) > 0:
                if "owner" in data[0]:
                    data[0].pop("owner")
                return data[0]
            return {"error": "No data found"}
        else:
            return {"error": f"HTTP {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}

def main():
    number = console.input("[bold green]📞 Enter phone number[/bold green]: ")

    console.print(f"\n[cyan]🔎 Searching info for:[/cyan] [bold]{number}[/bold]\n")

    with Progress(
        SpinnerColumn(style="bold magenta"),
        TextColumn("[progress.description]{task.description}", style="bold cyan"),
        transient=True,
        console=console
    ) as progress:
        task = progress.add_task("Fetching details...", total=None)
        time.sleep(1.5)
        info = fetch_number_info(number)
        progress.stop_task(task)

    if "error" in info:
        console.print(Panel(f"[red]❌ {info['error']}[/red]", title="Error"))
    else:
        rows = []
        for key, value in info.items():
            pretty_key = key.replace("_", " ").title()
            rows.append(f"[bold cyan]{pretty_key}[/bold cyan]: [white]{value if value else 'N/A'}[/white]")

        console.print(Panel("\n".join(rows), title="📋 Result", border_style="green"))

if __name__ == "__main__":
    main()
