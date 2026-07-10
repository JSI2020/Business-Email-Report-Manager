"""Business tools for the Business Email & Report Manager project.

This module keeps the helper tools separate from the main assistant class.
Each tool returns a dictionary so the future assistant can use results safely.
"""

import ast
import json
import operator
import re
from datetime import date


SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _evaluate_math_node(node):
    """Evaluate a small math expression tree using only approved operators."""
    if isinstance(node, ast.Expression):
        return _evaluate_math_node(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in SAFE_OPERATORS:
        left_value = _evaluate_math_node(node.left)
        right_value = _evaluate_math_node(node.right)
        return SAFE_OPERATORS[type(node.op)](left_value, right_value)

    if isinstance(node, ast.UnaryOp) and type(node.op) in SAFE_OPERATORS:
        value = _evaluate_math_node(node.operand)
        return SAFE_OPERATORS[type(node.op)](value)

    raise ValueError("Expression contains unsupported characters or operations.")


def calculate(expression: str):
    """Safely calculate basic math, percentages, and growth formulas."""
    original_expression = expression

    if not expression or not str(expression).strip():
        return {
            "status": "error",
            "result": None,
            "expression": original_expression,
            "message": "Please provide a math expression.",
        }

    try:
        cleaned_expression = str(expression).strip()

        # Convert phrases like "15% of 200" into a normal math expression.
        percent_match = re.fullmatch(
            r"\s*(-?\d+(?:\.\d+)?)\s*%\s+of\s+(-?\d+(?:\.\d+)?)\s*",
            cleaned_expression,
            flags=re.IGNORECASE,
        )
        if percent_match:
            percent = float(percent_match.group(1))
            number = float(percent_match.group(2))
            result = percent / 100 * number
            return {
                "status": "success",
                "result": result,
                "expression": original_expression,
                "message": f"Calculated {percent}% of {number}.",
            }

        # Only allow numbers, spaces, decimal points, parentheses, and math operators.
        if not re.fullmatch(r"[0-9\s\.\+\-\*\/\(\)]+", cleaned_expression):
            raise ValueError("Only numbers and +, -, *, /, parentheses are allowed.")

        parsed_expression = ast.parse(cleaned_expression, mode="eval")
        result = _evaluate_math_node(parsed_expression)

        return {
            "status": "success",
            "result": result,
            "expression": original_expression,
            "message": "Calculation completed successfully.",
        }
    except ZeroDivisionError:
        return {
            "status": "error",
            "result": None,
            "expression": original_expression,
            "message": "Cannot divide by zero.",
        }
    except Exception as error:
        return {
            "status": "error",
            "result": None,
            "expression": original_expression,
            "message": str(error),
        }


def web_search(query: str):
    """Return mock business research results without using the internet."""
    if not query or not str(query).strip():
        return {
            "status": "error",
            "query": query,
            "results": "Please provide a search query.",
            "source": "mock_business_search",
        }

    search_query = str(query).strip()
    query_lower = search_query.lower()

    mock_results = {
        "market trends": (
            "Market trend research suggests businesses are prioritizing automation, "
            "data-driven decisions, and faster customer response times."
        ),
        "industry news": (
            "Recent industry news highlights steady investment in digital operations, "
            "customer experience, and productivity tools."
        ),
        "competitor": (
            "Competitor research suggests similar companies are improving service speed, "
            "pricing transparency, and personalized communication."
        ),
        "best practices": (
            "Best practices include clear messaging, measurable goals, consistent follow-up, "
            "and regular performance reviews."
        ),
        "ai adoption": (
            "AI adoption is growing in sales, reporting, customer support, and workflow "
            "automation, especially where teams need faster analysis."
        ),
        "sales strategy": (
            "Strong sales strategies focus on qualified leads, clear value propositions, "
            "pipeline tracking, and timely client follow-up."
        ),
        "customer retention": (
            "Customer retention improves when companies provide reliable support, proactive "
            "updates, loyalty incentives, and personalized success planning."
        ),
    }

    for keyword, result_text in mock_results.items():
        if keyword in query_lower:
            return {
                "status": "success",
                "query": search_query,
                "results": result_text,
                "source": "mock_business_search",
            }

    return {
        "status": "success",
        "query": search_query,
        "results": (
            "General mock business research suggests focusing on customer needs, "
            "operational efficiency, financial performance, and clear communication."
        ),
        "source": "mock_business_search",
    }


def parse_business_data(data_string: str):
    """Parse JSON list or dictionary data and return numeric values."""
    if not data_string or not str(data_string).strip():
        raise ValueError("Please provide business data in JSON format.")

    parsed_data = json.loads(data_string)

    if isinstance(parsed_data, list):
        raw_values = parsed_data
    elif isinstance(parsed_data, dict):
        raw_values = list(parsed_data.values())
    else:
        raise ValueError("Data must be a JSON list or dictionary.")

    return safe_number_list(raw_values)


def safe_number_list(values):
    """Convert values to numbers and reject non-numeric entries."""
    numbers = []
    for value in values:
        try:
            numbers.append(float(value))
        except (TypeError, ValueError) as error:
            raise ValueError(f"Non-numeric value found: {value}") from error

    if not numbers:
        raise ValueError("Data must contain at least one number.")

    return numbers


def detect_trend(values):
    """Detect whether values are increasing, decreasing, stable, or mixed."""
    if len(values) < 2:
        return "stable"

    first_value = values[0]
    tolerance = max(abs(first_value) * 0.02, 1)

    if max(values) - min(values) <= tolerance:
        return "stable"

    increases = 0
    decreases = 0

    for index in range(1, len(values)):
        difference = values[index] - values[index - 1]
        if abs(difference) <= tolerance:
            continue
        if difference > 0:
            increases += 1
        else:
            decreases += 1

    comparisons = max(len(values) - 1, 1)
    if increases / comparisons >= 0.6:
        return "increasing"
    if decreases / comparisons >= 0.6:
        return "decreasing"
    return "mixed"


def calculate_growth(values):
    """Calculate percentage growth from the first value to the last value."""
    if len(values) < 2:
        raise ValueError("Growth requires at least two values.")

    first_value = values[0]
    last_value = values[-1]

    if first_value == 0:
        raise ValueError("Cannot calculate growth when the first value is zero.")

    return ((last_value - first_value) / first_value) * 100


def analyze_data(data_string: str, operation: str):
    """Analyze JSON business data with common metric operations."""
    if not operation or not str(operation).strip():
        return {
            "status": "error",
            "operation": operation,
            "result": None,
            "count": 0,
            "values": [],
            "message": "Please provide an analysis operation.",
        }

    operation_name = str(operation).strip().lower()

    try:
        values = parse_business_data(data_string)
        count = len(values)

        if operation_name == "sum":
            result = sum(values)
            message = "Calculated the total of all values."
        elif operation_name == "average":
            result = sum(values) / count
            message = "Calculated the average value."
        elif operation_name == "max":
            result = max(values)
            message = "Found the highest value."
        elif operation_name == "min":
            result = min(values)
            message = "Found the lowest value."
        elif operation_name == "count":
            result = count
            message = "Counted the number of values."
        elif operation_name == "trend":
            result = detect_trend(values)
            message = f"Detected a {result} trend."
        elif operation_name == "growth":
            result = calculate_growth(values)
            message = "Calculated percentage growth from first value to last value."
        else:
            raise ValueError("Operation must be sum, average, max, min, count, trend, or growth.")

        return {
            "status": "success",
            "operation": operation_name,
            "result": result,
            "count": count,
            "values": values,
            "message": message,
        }
    except Exception as error:
        return {
            "status": "error",
            "operation": operation_name,
            "result": None,
            "count": 0,
            "values": [],
            "message": str(error),
        }


def format_report(report_type: str, data: str, period: str):
    """Create a simple report template dictionary for business reports."""
    report_name = str(report_type).strip().lower() if report_type else "business"
    report_period = str(period).strip() if period else "Not specified"

    report_templates = {
        "sales": {
            "header": f"Sales Report - {report_period}",
            "focus": "sales activity, revenue movement, and customer opportunities",
        },
        "revenue": {
            "header": f"Revenue Report - {report_period}",
            "focus": "income performance, growth, and financial drivers",
        },
        "performance": {
            "header": f"Performance Report - {report_period}",
            "focus": "business goals, operational progress, and improvement areas",
        },
        "quarterly": {
            "header": f"Quarterly Business Report - {report_period}",
            "focus": "quarterly progress, key metrics, and next-quarter priorities",
        },
    }

    template = report_templates.get(
        report_name,
        {
            "header": f"Business Report - {report_period}",
            "focus": "business performance, key metrics, and recommendations",
        },
    )

    sections = [
        {
            "title": "Executive Summary",
            "bullet_points": [
                f"Review overall {template['focus']}.",
                "Highlight the most important business outcomes.",
            ],
        },
        {
            "title": "Key Metrics",
            "bullet_points": [
                "Total value: to be calculated from provided data.",
                "Average value: to be calculated from provided data.",
                "Growth rate: to be calculated when enough data is available.",
            ],
        },
        {
            "title": "Data Analysis",
            "bullet_points": [
                f"Source data: {data}",
                "Compare values across the selected period.",
            ],
        },
        {
            "title": "Recommendations",
            "bullet_points": [
                "Identify the strongest business opportunity.",
                "Create a follow-up action plan based on the findings.",
            ],
        },
    ]

    return {
        "status": "success",
        "header": template["header"],
        "period": report_period,
        "date": date.today().isoformat(),
        "sections": sections,
        "message": "Report template created successfully.",
    }


if __name__ == "__main__":
    print("Testing tools.py")
    print(calculate("15% of 200"))
    print(calculate("(75000 - 50000) / 50000 * 100"))
    print(web_search("market trends in AI"))
    print(analyze_data('{"Jan": 50000, "Feb": 65000, "Mar": 70000}', "average"))
    print(analyze_data("[50000, 55000, 60000, 65000]", "growth"))
    print(format_report("sales", '{"Jan": 50000, "Feb": 65000}', "Q1 2026"))
