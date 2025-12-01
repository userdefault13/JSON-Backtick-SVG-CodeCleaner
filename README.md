# JSON-Backtick-SVG-CodeCleaner

A tool to clean SVG code that has been escaped for JSON or template literals.

## Installation

```bash
# Create and activate virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies (optional, for enhanced UI)
pip install -r requirements.txt
```

## Usage

### Interactive CLI (Recommended)

**Option 1: Using the helper script (easiest)**
```bash
./run.sh
```

**Option 2: Activate venv manually**
```bash
source .venv/bin/activate
python cli.py
```

**Option 3: Use venv Python directly**
```bash
.venv/bin/python cli.py
```

The interactive CLI provides:
- 🎨 Beautiful formatted output with syntax highlighting (if `rich` is installed)
- 📝 Easy paste/input interface
- 💾 Save cleaned SVG to file
- 📂 Clean SVG from existing files
- 🔄 Loop through multiple cleanings

### Command Line Script

```bash
# From command line argument
python clean_svg.py '<svg xmlns=\"http://www.w3.org/2000/svg\"...>'

# From stdin
echo '<svg xmlns=\"http://www.w3.org/2000/svg\"...>' | python clean_svg.py
```

### What it does

- Removes escape characters (`\"` → `"`)
- Converts escaped newlines (`\n` → actual newlines)
- Formats the SVG with proper indentation
- Handles other common escape sequences

## Example

**Input:**
```
<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 64 64\"><style>.gotchi-primary{fill:#ff2a7a;}\n        .gotchi-secondary{fill:#ffc3df;}\n...
```

**Output:**
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <style>
    .gotchi-primary{fill:#ff2a7a;}
    .gotchi-secondary{fill:#ffc3df;}
    ...
```

The cleaned SVG has been saved to `cleaned_svg.svg`.

