# Free Local Chess Tools Directory

A curated directory of free offline chess tools and resources for players
concerned about privacy and data collection on chess platforms.

**Education only; never medical advice.**

## Usage

Copy-paste these commands to install and run the directory locally:

```bash
# Clone or cd into the project
cd free-local-chess-tools-directory

# Install dependencies
pip install -r requirements.txt

# Run the directory search
python -c "from ascale_chess_tools.directory import search_tools; print(search_tools(category='opening-databases'))"

# Validate a tool description
python -c "from ascale_chess_tools.directory import validate_tool; print(validate_tool('Stockfish Chess Engine - Offline strong open-source engine'))"

# Run the automated tests
pytest
```

## Features

- **Offline-first**: All listed tools work without internet accounts or connectivity after download.
- **Privacy-curated**: Tools explicitly avoid account requirements, phone-home behavior, and data collection.
- **Categorized**: Five main categories: opening-databases, analysis-utilities, training-software, pgn-viewers, problematic-tools.
- **Validated**: `validate_tool()` function flags tools that require accounts or internet verification.

## Directory Structure

```
free-local-chess-tools-directory/
├── idea.md
├── README.md
├── LICENSE
├── ascale_chess_tools/
│   ├── __init__.py
│   ├── directory.py
│   └── (more modules as needed)
├── tests/
│   └── test_directory.py
└── STATUS.md
```

## Search Examples

```python
from ascale_chess_tools.directory import search_tools

# Find all analysis utilities
search_tools(category="analysis-utilities")

# Find tools mentioning "Stockfish"
search_tools(keyword="Stockfish")

# Find everything
search_tools()
```