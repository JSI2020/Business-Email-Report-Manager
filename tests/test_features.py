"""Basic tests for the Step 2 business tools."""

from tools import analyze_data, calculate, format_report, web_search


def test_calculate_percentage():
    result = calculate("15% of 200")

    assert result["status"] == "success"
    assert result["result"] == 30


def test_calculate_growth_expression():
    result = calculate("(75000 - 50000) / 50000 * 100")

    assert result["status"] == "success"
    assert result["result"] == 50


def test_web_search_returns_mock_result():
    result = web_search("market trends in AI")

    assert result["status"] == "success"
    assert result["source"] == "mock_business_search"
    assert "Market trend" in result["results"]


def test_analyze_data_average():
    result = analyze_data('{"Jan": 50000, "Feb": 65000, "Mar": 70000}', "average")

    assert result["status"] == "success"
    assert result["result"] == 61666.666666666664
    assert result["count"] == 3


def test_analyze_data_growth():
    result = analyze_data("[50000, 55000, 60000, 65000]", "growth")

    assert result["status"] == "success"
    assert result["result"] == 30


def test_format_report():
    result = format_report("sales", '{"Jan": 50000, "Feb": 65000}', "Q1 2026")

    assert result["status"] == "success"
    assert result["period"] == "Q1 2026"
    assert len(result["sections"]) == 4
