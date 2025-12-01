#!/usr/bin/env python3
"""
Interactive CLI for SVG Code Cleaner
"""

import sys
import os
from pathlib import Path

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.prompt import Prompt, Confirm
    from rich.syntax import Syntax
    from rich.text import Text
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("Note: Install 'rich' for better UI: pip install rich")


def clean_svg(escaped_svg: str) -> str:
    """
    Clean escaped SVG code by removing escape characters.
    """
    # Replace escaped quotes
    cleaned = escaped_svg.replace('\\"', '"')
    
    # Replace escaped newlines with actual newlines
    cleaned = cleaned.replace('\\n', '\n')
    
    # Replace other common escape sequences
    cleaned = cleaned.replace('\\t', '\t')
    cleaned = cleaned.replace('\\r', '\r')
    cleaned = cleaned.replace('\\\\', '\\')
    
    return cleaned


def format_svg(svg: str) -> str:
    """
    Format SVG code with proper indentation.
    """
    try:
        import xml.dom.minidom
        dom = xml.dom.minidom.parseString(svg)
        formatted = dom.toprettyxml(indent="  ")
        # Remove XML declaration if present
        if formatted.startswith('<?xml'):
            formatted = '\n'.join(formatted.split('\n')[1:])
        return formatted.strip()
    except:
        return svg


def get_multiline_input(console, prompt_text="Paste your SVG code (press Ctrl+D or Ctrl+Z when done):"):
    """Get multiline input from user."""
    if RICH_AVAILABLE:
        console.print(f"\n[bold cyan]{prompt_text}[/bold cyan]")
        console.print("[dim]Tip: Paste your escaped SVG code here[/dim]\n")
    else:
        print(f"\n{prompt_text}\n")
    
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass
    except KeyboardInterrupt:
        if RICH_AVAILABLE:
            console.print("\n[yellow]Cancelled[/yellow]")
        else:
            print("\nCancelled")
        return None
    
    return '\n'.join(lines)


def display_cleaned_svg(console, cleaned_svg: str):
    """Display the cleaned SVG in a nice format."""
    if RICH_AVAILABLE:
        syntax = Syntax(cleaned_svg, "xml", theme="monokai", line_numbers=True)
        console.print("\n")
        console.print(Panel(syntax, title="[bold green]Cleaned SVG Code[/bold green]", border_style="green"))
        console.print(f"\n[dim]Length: {len(cleaned_svg)} characters[/dim]")
    else:
        print("\n" + "="*60)
        print("CLEANED SVG CODE:")
        print("="*60)
        print(cleaned_svg)
        print("="*60)
        print(f"\nLength: {len(cleaned_svg)} characters\n")


def save_to_file(console, cleaned_svg: str, default_filename: str = "cleaned_svg.svg"):
    """Save cleaned SVG to a file."""
    if RICH_AVAILABLE:
        filename = Prompt.ask("\n[bold]Enter filename[/bold]", default=default_filename)
    else:
        filename = input(f"\nEnter filename (default: {default_filename}): ").strip() or default_filename
    
    try:
        filepath = Path(filename)
        filepath.write_text(cleaned_svg, encoding='utf-8')
        
        if RICH_AVAILABLE:
            console.print(f"\n[bold green]✓[/bold green] Saved to [cyan]{filepath.absolute()}[/cyan]")
        else:
            print(f"\n✓ Saved to {filepath.absolute()}")
        return True
    except Exception as e:
        if RICH_AVAILABLE:
            console.print(f"\n[bold red]✗[/bold red] Error saving file: {e}")
        else:
            print(f"\n✗ Error saving file: {e}")
        return False


def show_menu(console):
    """Display the main menu."""
    if RICH_AVAILABLE:
        title = Text("SVG Code Cleaner", style="bold blue")
        console.print(Panel(title, border_style="blue"))
        console.print("\n[bold]Options:[/bold]")
        console.print("  1. Clean SVG code")
        console.print("  2. Clean from file")
        console.print("  3. Exit")
    else:
        print("\n" + "="*60)
        print("SVG CODE CLEANER")
        print("="*60)
        print("\nOptions:")
        print("  1. Clean SVG code")
        print("  2. Clean from file")
        print("  3. Exit")


def clean_from_file(console, filepath: str):
    """Clean SVG code from a file."""
    try:
        path = Path(filepath)
        if not path.exists():
            if RICH_AVAILABLE:
                console.print(f"[bold red]✗[/bold red] File not found: {filepath}")
            else:
                print(f"✗ File not found: {filepath}")
            return None
        
        content = path.read_text(encoding='utf-8')
        cleaned = clean_svg(content)
        formatted = format_svg(cleaned)
        return formatted
    except Exception as e:
        if RICH_AVAILABLE:
            console.print(f"[bold red]✗[/bold red] Error reading file: {e}")
        else:
            print(f"✗ Error reading file: {e}")
        return None


def main():
    console = Console() if RICH_AVAILABLE else None
    
    if RICH_AVAILABLE:
        console.print("[bold green]Welcome to SVG Code Cleaner![/bold green]\n")
    else:
        print("Welcome to SVG Code Cleaner!\n")
    
    while True:
        show_menu(console if RICH_AVAILABLE else None)
        
        if RICH_AVAILABLE:
            choice = Prompt.ask("\n[bold]Select an option[/bold]", choices=["1", "2", "3"], default="1")
        else:
            choice = input("\nSelect an option (1-3): ").strip() or "1"
        
        if choice == "1":
            # Clean SVG code from input
            svg_input = get_multiline_input(console if RICH_AVAILABLE else None)
            if svg_input is None:
                continue
            
            if not svg_input.strip():
                if RICH_AVAILABLE:
                    console.print("[yellow]No input provided[/yellow]")
                else:
                    print("No input provided")
                continue
            
            # Clean and format
            cleaned = clean_svg(svg_input)
            formatted = format_svg(cleaned)
            
            # Display result
            display_cleaned_svg(console if RICH_AVAILABLE else None, formatted)
            
            # Ask to save
            if RICH_AVAILABLE:
                save = Confirm.ask("[bold]Save to file?[/bold]", default=True)
            else:
                save = input("Save to file? (y/n): ").strip().lower() == 'y'
            
            if save:
                save_to_file(console if RICH_AVAILABLE else None, formatted)
        
        elif choice == "2":
            # Clean from file
            if RICH_AVAILABLE:
                filepath = Prompt.ask("\n[bold]Enter file path[/bold]")
            else:
                filepath = input("\nEnter file path: ").strip()
            
            formatted = clean_from_file(console if RICH_AVAILABLE else None, filepath)
            if formatted:
                display_cleaned_svg(console if RICH_AVAILABLE else None, formatted)
                
                if RICH_AVAILABLE:
                    save = Confirm.ask("[bold]Save cleaned version to new file?[/bold]", default=True)
                else:
                    save = input("Save cleaned version to new file? (y/n): ").strip().lower() == 'y'
                
                if save:
                    save_to_file(console if RICH_AVAILABLE else None, formatted)
        
        elif choice == "3":
            if RICH_AVAILABLE:
                console.print("\n[bold green]Goodbye![/bold green]")
            else:
                print("\nGoodbye!")
            break
        
        else:
            if RICH_AVAILABLE:
                console.print("[yellow]Invalid option[/yellow]")
            else:
                print("Invalid option")
        
        if RICH_AVAILABLE:
            console.print("\n" + "─"*60 + "\n")
        else:
            print("\n" + "─"*60 + "\n")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
        sys.exit(0)

