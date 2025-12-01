#!/usr/bin/env python3
"""
SVG Code Cleaner - Removes escape characters from SVG code
that has been escaped for JSON or template literals.
"""

import sys
import re
import json


def clean_svg(escaped_svg: str) -> str:
    """
    Clean escaped SVG code by removing escape characters.
    
    Args:
        escaped_svg: SVG code with escape characters (e.g., \\", \\n)
    
    Returns:
        Cleaned SVG code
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
        # Try to parse and format XML-like structure
        import xml.dom.minidom
        dom = xml.dom.minidom.parseString(svg)
        formatted = dom.toprettyxml(indent="  ")
        # Remove XML declaration if present
        if formatted.startswith('<?xml'):
            formatted = '\n'.join(formatted.split('\n')[1:])
        return formatted.strip()
    except:
        # If parsing fails, just return cleaned version
        return svg


def main():
    if len(sys.argv) > 1:
        # Read from command line argument
        input_svg = sys.argv[1]
    else:
        # Read from stdin
        input_svg = sys.stdin.read()
    
    # Clean the SVG
    cleaned = clean_svg(input_svg)
    
    # Format it nicely
    formatted = format_svg(cleaned)
    
    print(formatted)


if __name__ == '__main__':
    main()

