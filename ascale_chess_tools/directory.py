"""Curated directory of free offline chess tools and resources."""

from typing import List, Dict, Optional

TOOL_CATEGORIES: Dict[str, List[str]] = {
    "opening-databases": [
        "SCID vs PC (Scid vs PC) - Offline opening database and PGN manager",
        "Chess Opening Trainer - Local opening repertoire builder",
        "Polyglot Opening Book - PGN-based opening book player",
    ],
    "analysis-utilities": [
        "Stockfish Chess Engine - Offline strong open-source engine",
        "JChessEngine - Pure Java offline chess engine",
        "Crafty Chess Engine - Classic offline engine",
    ],
    "training-software": [
        "Chesstempo Tactics Trainer - Offline tactics practice (local database)",
        "Kafka Chess Tactics - Offline tactical training",
        "Game Knot Tactics - Works offline after download",
    ],
    "pgn-viewers": [
        "PGN Mentor - Offline PGN viewer and editor",
        "ChessView - Lightweight PGN viewer",
        "JChessViewer - Java-based PGN viewer",
    ],
    "problematic-tools": [
        "Chess.com desktop app - Requires account, no true offline mode",
        "Lichess analysis board - Requires account for saved analysis",
    ],
}


def search_tools(
    category: Optional[str] = None,
    keyword: Optional[str] = None,
) -> List[Dict[str, str]]:
    """Search the tool directory by category or keyword."""
    results: List[Dict[str, str]] = []
    for cat, tools in TOOL_CATEGORIES.items():
        if category and cat != category:
            continue
        for desc in tools:
            if keyword and keyword.lower() not in desc.lower():
                continue
            results.append({"category": cat, "description": desc})
    return results


def validate_tool(description: str) -> bool:
    """Check that a tool description implies offline/no-account usage."""
    red_flags = [
        "requires account",
        "requires login",
        "internet verification",
        "phone home",
        "subscription",
        "online only",
        "online-only",
        "cloud-only",
    ]
    lowered = description.lower()
    return not any(red_flag in lowered for red_flag in red_flags)