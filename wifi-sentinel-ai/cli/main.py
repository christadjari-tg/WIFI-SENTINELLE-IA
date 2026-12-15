import platform
import shutil
import socket
import typer
import uvicorn
from rich import print
from rich.panel import Panel
from rich.table import Table
from backend.app.core.config import get_settings

app = typer.Typer(
    name="sentinel",
    help="WIFI SENTINEL AI — plateforme locale d'analyse Wi-Fi.",
    no_args_is_help=True,
)

@app.command()
def version():
    print(f"[bold cyan]WIFI SENTINEL AI[/bold cyan] [green]v{get_settings().app_version}[/green]")

@app.command()
def doctor():
    table = Table(title="Diagnostic de l'environnement")
    table.add_column("Contrôle")
    table.add_column("Résultat")
    table.add_row("Système", f"{platform.system()} {platform.release()}")
    table.add_row("Python", platform.python_version())
    table.add_row("Docker", shutil.which("docker") or "Non détecté")
    table.add_row("Outil iw", shutil.which("iw") or "Non détecté")
    table.add_row("Nom d'hôte", socket.gethostname())
    print(Panel(table, title="WIFI SENTINEL AI", border_style="cyan"))
    print("[dim]Diagnostic en lecture seule : aucune modification du système.[/dim]")

@app.command()
def serve(
    host: str = typer.Option(None, help="Adresse d'écoute (127.0.0.1 par défaut)."),
    port: int = typer.Option(None, min=1, max=65535, help="Port HTTP."),
    reload: bool = typer.Option(False, "--reload", help="Rechargement automatique."),
):
    settings = get_settings()
    bind_host = host or settings.host
    bind_port = port or settings.port
    print(Panel(
        f"API : http://{bind_host}:{bind_port}\nDocumentation : http://{bind_host}:{bind_port}/docs",
        title="WIFI SENTINEL AI", border_style="cyan"
    ))
    uvicorn.run("backend.app.main:app", host=bind_host, port=bind_port, reload=reload)

if __name__ == "__main__":
    app()
