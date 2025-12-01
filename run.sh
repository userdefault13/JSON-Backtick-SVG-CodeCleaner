#!/bin/bash
# Helper script to run the SVG Code Cleaner CLI

# Activate virtual environment if it exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# Run the CLI
python cli.py

