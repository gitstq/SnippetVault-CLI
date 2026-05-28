"""
CLI interface for SnippetVault
"""
import sys
import re
import pyperclip
from typing import List, Optional

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.syntax import Syntax
from rich import box
from fuzzywuzzy import fuzz

from .database import SnippetDatabase
from .utils import detect_language, suggest_tags, format_timestamp


console = Console()


def get_db() -> SnippetDatabase:
    """Get database instance"""
    return SnippetDatabase()


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """
    🗂️  SnippetVault - Intelligent Code Snippet Manager
    
    A lightweight CLI tool for managing code snippets efficiently.
    
    Examples:
        sv add                    # Add a new snippet interactively
        sv search python          # Search for Python snippets
        sv list --lang python     # List all Python snippets
        sv stats                  # Show usage statistics
    """
    pass


@cli.command()
@click.option('--title', '-t', help='Snippet title')
@click.option('--code', '-c', help='Code content')
@click.option('--language', '-l', help='Programming language')
@click.option('--description', '-d', help='Snippet description')
@click.option('--tags', help='Comma-separated tags')
@click.option('--from-clipboard', '-p', is_flag=True, help='Read code from clipboard')
def add(title: Optional[str], code: Optional[str], language: Optional[str],
        description: Optional[str], tags: Optional[str], from_clipboard: bool):
    """Add a new code snippet"""
    
    # Interactive mode if no required args provided
    if not title:
        title = click.prompt("📌 Title")
    
    if from_clipboard:
        try:
            code = pyperclip.paste()
            console.print("📋 Code loaded from clipboard", style="green")
        except Exception:
            console.print("❌ Failed to read clipboard", style="red")
            return
    
    if not code:
        console.print("📝 Enter code (press Ctrl+D or type 'EOF' on new line to finish):")
        lines = []
        while True:
            try:
                line = input()
                if line.strip().upper() == 'EOF':
                    break
                lines.append(line)
            except EOFError:
                break
        code = '\n'.join(lines)
    
    if not code.strip():
        console.print("❌ Code content is required", style="red")
        return
    
    # Auto-detect language if not provided
    if not language:
        language = detect_language(code)
        if language == 'text':
            language = click.prompt("🔤 Language", default='text')
    
    if not description:
        description = click.prompt("📝 Description (optional)", default='', show_default=False)
    
    # Auto-suggest tags
    tag_list = []
    if tags:
        tag_list = [t.strip() for t in tags.split(',')]
    else:
        suggested = suggest_tags(code, language)
        if suggested:
            console.print(f"💡 Suggested tags: {', '.join(suggested)}")
        tags_input = click.prompt("🏷️  Tags (comma-separated, optional)", default='', show_default=False)
        if tags_input:
            tag_list = [t.strip() for t in tags_input.split(',')]
    
    db = get_db()
    snippet_id = db.add_snippet(
        title=title,
        code=code,
        language=language.lower(),
        description=description,
        tags=tag_list
    )
    
    console.print(f"✅ Snippet added successfully! ID: {snippet_id}", style="green")


@cli.command()
@click.argument('query', required=False)
@click.option('--language', '-l', help='Filter by language')
@click.option('--tag', '-t', multiple=True, help='Filter by tag')
@click.option('--limit', '-n', default=20, help='Limit results')
def search(query: Optional[str], language: Optional[str], tag: tuple, limit: int):
    """Search for code snippets"""
    db = get_db()
    
    tags_list = list(tag) if tag else None
    results = db.search_snippets(
        query=query or '',
        language=language or '',
        tags=tags_list,
        limit=limit
    )
    
    if not results:
        console.print("🔍 No snippets found", style="yellow")
        return
    
    # Fuzzy sort if query provided
    if query:
        results.sort(key=lambda x: fuzz.ratio(query.lower(), x['title'].lower()), reverse=True)
    
    console.print(f"\n📊 Found {len(results)} snippet(s)\n", style="bold blue")
    
    for snippet in results:
        # Create syntax highlighted code block
        syntax = Syntax(
            snippet['code'],
            snippet['language'],
            theme='monokai',
            line_numbers=True,
            word_wrap=True
        )
        
        # Create info panel
        tags_display = snippet['tags'] or 'None'
        info = f"[bold cyan]ID:[/] {snippet['id']} | " \
               f"[bold green]Lang:[/] {snippet['language']} | " \
               f"[bold yellow]Tags:[/] {tags_display} | " \
               f"[bold magenta]Used:[/] {snippet['usage_count']}x"
        
        panel = Panel(
            syntax,
            title=f"[bold white]{snippet['title']}[/]",
            subtitle=info,
            box=box.ROUNDED,
            border_style="blue"
        )
        console.print(panel)
        console.print()


@cli.command()
@click.option('--language', '-l', help='Filter by language')
@click.option('--limit', '-n', default=20, help='Limit results')
def list(language: Optional[str], limit: int):
    """List all snippets"""
    db = get_db()
    
    results = db.search_snippets(language=language or '', limit=limit)
    
    if not results:
        console.print("📭 No snippets found", style="yellow")
        return
    
    table = Table(
        title="📚 Code Snippets",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta"
    )
    
    table.add_column("ID", style="cyan", width=6)
    table.add_column("Title", style="green", min_width=20)
    table.add_column("Language", style="yellow", width=12)
    table.add_column("Tags", style="blue", min_width=15)
    table.add_column("Used", style="magenta", width=6)
    table.add_column("Created", style="dim", width=12)
    
    for snippet in results:
        table.add_row(
            str(snippet['id']),
            snippet['title'][:35] + '...' if len(snippet['title']) > 35 else snippet['title'],
            snippet['language'],
            snippet['tags'][:25] + '...' if snippet['tags'] and len(snippet['tags']) > 25 else (snippet['tags'] or '-'),
            str(snippet['usage_count']),
            format_timestamp(snippet['created_at'])
        )
    
    console.print(table)


@cli.command()
@click.argument('snippet_id', type=int)
def show(snippet_id: int):
    """Display a snippet by ID"""
    db = get_db()
    snippet = db.get_snippet(snippet_id)
    
    if not snippet:
        console.print(f"❌ Snippet #{snippet_id} not found", style="red")
        return
    
    # Increment usage
    db.increment_usage(snippet_id)
    
    # Display snippet
    syntax = Syntax(
        snippet['code'],
        snippet['language'],
        theme='monokai',
        line_numbers=True,
        word_wrap=False
    )
    
    tags_display = snippet['tags'] or 'None'
    description = snippet['description'] or 'No description'
    
    panel = Panel(
        syntax,
        title=f"[bold white]{snippet['title']}[/]",
        subtitle=f"[cyan]{snippet['language']}[/] | [yellow]{tags_display}[/] | Used: {snippet['usage_count']}x",
        box=box.DOUBLE,
        border_style="green"
    )
    
    console.print(f"\n[dim]{description}[/]\n")
    console.print(panel)
    
    # Copy to clipboard option
    if click.confirm("\n📋 Copy to clipboard?"):
        try:
            pyperclip.copy(snippet['code'])
            console.print("✅ Copied to clipboard!", style="green")
        except Exception:
            console.print("❌ Failed to copy", style="red")


@cli.command()
@click.argument('snippet_id', type=int)
def copy(snippet_id: int):
    """Copy snippet code to clipboard"""
    db = get_db()
    snippet = db.get_snippet(snippet_id)
    
    if not snippet:
        console.print(f"❌ Snippet #{snippet_id} not found", style="red")
        return
    
    try:
        pyperclip.copy(snippet['code'])
        db.increment_usage(snippet_id)
        console.print(f"✅ Snippet '{snippet['title']}' copied to clipboard!", style="green")
    except Exception:
        console.print("❌ Failed to copy to clipboard", style="red")


@cli.command()
@click.argument('snippet_id', type=int)
@click.option('--title', '-t', help='New title')
@click.option('--code', '-c', help='New code')
@click.option('--language', '-l', help='New language')
@click.option('--description', '-d', help='New description')
@click.option('--tags', help='New tags (comma-separated)')
def edit(snippet_id: int, title: Optional[str], code: Optional[str],
         language: Optional[str], description: Optional[str], tags: Optional[str]):
    """Edit a snippet"""
    db = get_db()
    
    snippet = db.get_snippet(snippet_id)
    if not snippet:
        console.print(f"❌ Snippet #{snippet_id} not found", style="red")
        return
    
    updates = {}
    if title:
        updates['title'] = title
    if code:
        updates['code'] = code
    if language:
        updates['language'] = language
    if description:
        updates['description'] = description
    if tags is not None:
        updates['tags'] = tags
    
    if not updates:
        console.print("⚠️  No changes specified", style="yellow")
        return
    
    if db.update_snippet(snippet_id, **updates):
        console.print(f"✅ Snippet #{snippet_id} updated successfully!", style="green")
    else:
        console.print("❌ Failed to update snippet", style="red")


@cli.command()
@click.argument('snippet_id', type=int)
@click.confirmation_option(prompt='Are you sure you want to delete this snippet?')
def delete(snippet_id: int):
    """Delete a snippet"""
    db = get_db()
    
    if db.delete_snippet(snippet_id):
        console.print(f"✅ Snippet #{snippet_id} deleted", style="green")
    else:
        console.print(f"❌ Snippet #{snippet_id} not found", style="red")


@cli.command()
def stats():
    """Show usage statistics"""
    db = get_db()
    stats_data = db.get_stats()
    
    # Create stats table
    table = Table(
        title="📊 SnippetVault Statistics",
        box=box.ROUNDED,
        show_header=False
    )
    
    table.add_column("Metric", style="cyan", width=20)
    table.add_column("Value", style="green")
    
    table.add_row("Total Snippets", str(stats_data['total_snippets']))
    table.add_row("Total Tags", str(stats_data['total_tags']))
    table.add_row("Top Language", stats_data['top_language'] or 'N/A')
    
    if stats_data['top_snippet']:
        top = stats_data['top_snippet']
        table.add_row("Most Used Snippet", f"{top['title']} ({top['usage_count']}x)")
    
    console.print(table)
    
    # Show language distribution
    languages = db.list_languages()
    if languages:
        console.print("\n📈 Languages:", style="bold")
        for lang in languages[:10]:
            count = len(db.search_snippets(language=lang))
            bar = "█" * min(count, 20)
            console.print(f"  {lang:12} {bar} ({count})")
    
    # Show popular tags
    tags = db.list_tags()
    if tags:
        console.print("\n🏷️  Popular Tags:", style="bold")
        tag_list = ", ".join([f"{t['name']}({t['usage_count']})" for t in tags[:15]])
        console.print(f"  {tag_list}")


@cli.command()
@click.argument('filepath')
def export(filepath: str):
    """Export snippets to JSON file"""
    db = get_db()
    
    try:
        db.export_data(filepath)
        console.print(f"✅ Snippets exported to {filepath}", style="green")
    except Exception as e:
        console.print(f"❌ Export failed: {e}", style="red")


@cli.command()
@click.argument('filepath')
def import_(filepath: str):
    """Import snippets from JSON file"""
    db = get_db()
    
    try:
        imported = db.import_data(filepath)
        console.print(f"✅ {imported} snippet(s) imported successfully!", style="green")
    except Exception as e:
        console.print(f"❌ Import failed: {e}", style="red")


@cli.command()
def tags():
    """List all tags"""
    db = get_db()
    tags_list = db.list_tags()
    
    if not tags_list:
        console.print("🏷️  No tags found", style="yellow")
        return
    
    table = Table(
        title="🏷️  All Tags",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta"
    )
    
    table.add_column("Tag", style="cyan")
    table.add_column("Usage Count", style="green")
    
    for tag in tags_list:
        table.add_row(tag['name'], str(tag['usage_count']))
    
    console.print(table)


if __name__ == '__main__':
    cli()
