import json
import subprocess
import webbrowser
from pathlib import Path

import typer
from rich import print
from rich.table import Table

app = typer.Typer()
BOOKMARKS_FILE = Path.home() / ".bookmarks.json"


def load():
    if BOOKMARKS_FILE.exists():
        return json.loads(BOOKMARKS_FILE.read_text())
    return []


def save(bookmarks):
    BOOKMARKS_FILE.write_text(json.dumps(bookmarks, indent=2))


@app.command()
def add(url: str, title: str = None, tag: str = None):
    """Add a bookmark."""
    bookmarks = load()
    bookmarks.append({
        "url": url,
        "title": title or url,
        "tag": tag,
        "created": str(datetime.now())
    })
    save(bookmarks)
    print(f"[green]Added bookmark: {title or url}[/]")


@app.command()
def list(tag: str = None):
    """List bookmarks."""
    bookmarks = load()
    
    table = Table(title="📚 Bookmarks")
    table.add_column("#", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("URL", style="blue")
    table.add_column("Tag", style="yellow")
    
    for i, bm in enumerate(bookmarks, 1):
        if tag and bm.get("tag") != tag:
            continue
        table.add_row(str(i), bm["title"], bm["url"][:40], bm.get("tag", "-"))
    print(table)


@app.command()
def search(query: str):
    """Search bookmarks."""
    bookmarks = load()
    results = [bm for bm in bookmarks if query.lower() in bm["title"].lower() or query.lower() in bm["url"].lower()]
    
    if not results:
        print("[yellow]No results[/]")
        return
    
    print(f"[green]Found {len(results)} bookmarks:[/]")
    for i, bm in enumerate(results, 1):
        print(f"{i}. {bm['title']} ({bm['url']})")


@app.command()
def open(index: int):
    """Open bookmark in browser."""
    bookmarks = load()
    if 1 <= index <= len(bookmarks):
        url = bookmarks[index - 1]["url"]
        webbrowser.open(url)
        print(f"[green]Opened: {url}[/]")
    else:
        print("[red]Invalid index[/]")


@app.command()
def export(output: str):
    """Export bookmarks to JSON."""
    bookmarks = load()
    Path(output).write_text(json.dumps(bookmarks, indent=2))
    print(f"[green]Exported to {output}[/]")


@app.command()
def import_(file: str):
    """Import bookmarks from Chrome JSON export."""
    try:
        data = json.loads(Path(file).read_text())
        # Simplified Chrome bookmarks parsing
        bookmarks = []
        for root in data.get("roots", {}).values():
            if isinstance(root, dict):
                for child in root.get("children", []):
                    if child.get("type") == "url":
                        bookmarks.append({
                            "url": child.get("url"),
                            "title": child.get("name"),
                            "tag": None
                        })
        save(bookmarks)
        print(f"[green]Imported {len(bookmarks)} bookmarks[/]")
    except Exception as e:
        print(f"[red]Import failed: {e}[/]")
