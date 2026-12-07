"""Pytest tests for the free local chess tools directory."""

import pytest

from ascale_chess_tools.directory import search_tools, validate_tool


class TestDirectoryInitialization:
    """Tests that the directory data structures are correctly set up."""

    def test_tool_categories_not_empty(self):
        """All category lists must have at least one tool."""
        from ascale_chess_tools.directory import TOOL_CATEGORIES
        for cat, tools in TOOL_CATEGORIES.items():
            assert len(tools) > 0, f"Category '{cat}' has no tools"

    def test_every_tool_has_description(self):
        """Every tool entry must be a non-empty string."""
        from ascale_chess_tools.directory import TOOL_CATEGORIES
        for cat, tools in TOOL_CATEGORIES.items():
            for tool in tools:
                assert isinstance(tool, str), f"Tool in '{cat}' is not a string"
                assert tool.strip(), f"Tool in '{cat}' is empty/whitespace"


class TestSearchTools:
    """Tests for the search_tools function."""

    def test_search_by_category(self):
        """Searching by category returns only tools in that category."""
        results = search_tools(category="opening-databases")
        assert len(results) > 0
        for r in results:
            assert r["category"] == "opening-databases"

    def test_search_by_keyword(self):
        """Searching by keyword returns matching tools."""
        results = search_tools(keyword="opening")
        assert len(results) > 0
        for r in results:
            assert "opening" in r["description"].lower()

    def test_search_no_results(self):
        """Search with no matching category/keyword returns empty list."""
        results = search_tools(category="nonexistent-category")
        assert results == []

    def test_search_both_category_and_keyword(self):
        """Search with both category and keyword filters by both."""
        results = search_tools(category="analysis-utilities", keyword="engine")
        assert len(results) > 0
        for r in results:
            assert r["category"] == "analysis-utilities"
            assert "engine" in r["description"].lower()


class TestValidateTool:
    """Tests for the validate_tool function."""

    def test_valid_offline_tool_returns_true(self):
        """Offline tools without account requirements should validate True."""
        valid = [
            "Stockfish Chess Engine - Offline strong open-source engine",
            "PGN Mentor - Offline PGN viewer and editor",
        ]
        for desc in valid:
            assert validate_tool(desc) is True, f"Failed for: {desc}"

    def test_invalid_account_required_returns_false(self):
        """Tools requiring accounts should validate False."""
        invalid = [
            "Chess.com desktop app - Requires account login",
            "Lichess analysis board - Requires account for saved analysis",
        ]
        for desc in invalid:
            assert validate_tool(desc) is False, f"Failed for: {desc}"

    def test_invalid_internet_verification_returns_false(self):
        """Tools with internet verification should validate False."""
        invalid = [
            "SomeTool - Requires internet verification",
            "Online-only chess trainer",
        ]
        for desc in invalid:
            assert validate_tool(desc) is False, f"Failed for: {desc}"