# Free Local Chess Tools Directory

A curated directory of free offline chess tools and resources for players
concerned about privacy and data collection on chess platforms.

**Education only; never medical advice.**

## Overview

This project provides a curated, privacy-focused directory of chess tools that
work entirely offline — no accounts, no internet verification, no phone-home
behavior, and no data collection. Tools are categorized by function and
vetted to ensure they respect user privacy.

## Installation

```bash
# Install the package (editable mode)
pip install -e .

# Or, if a requirements.txt is preferred:
# pip install -r requirements.txt
```

## Features

- **Offline-first**: All listed tools work without internet accounts or
  connectivity after download.
- **Privacy-curated**: Tools explicitly avoid account requirements, phone-home
  behavior, and data collection.
- **Categorized**: Five main categories: opening-databases, analysis-utilities,
  training-software, pgn-viewers, problematic-tools.
- **Validated**: `validate_tool()` function flags tools that require accounts or
  internet verification.
- **No surveillance**: Curated for players who want study/analysis without
  surveillance or game data collection.

## Validation Examples

```python
from ascale_chess_tools.directory import validate_tool

# Offline tools validate True
validate_tool("Stockfish Chess Engine - Offline strong open-source engine")  # True

# Tools requiring accounts validate False
validate_tool("Chess.com desktop app - Requires account login")  # False
```

## Categories

| Category | Description |
|---|---|
| **opening-databases** | Offline opening database and PGN manager tools |
| **analysis-utilities** | Offline chess engines and analysis utilities |
| **training-software** | Offline tactics trainers |
| **pgn-viewers** | Offline PGN viewer and editor tools |
| **problematic-tools** | Tools that require accounts or have online-only constraints |

---

© 2026 Asdale Dynamics, LLC. MIT License.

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