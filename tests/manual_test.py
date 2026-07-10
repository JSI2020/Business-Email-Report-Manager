"""Manual smoke tests for Business Email & Report Manager.

Run from the project root with:
python tests/manual_test.py
"""

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from business_assistant import BusinessAssistant  # noqa: E402


def print_result(test_name, passed, details=""):
    """Print a beginner-friendly PASS/FAIL line."""
    status = "PASS" if passed else "FAIL"
    print(f"{status}: {test_name}")
    if details:
        print(f"  {details}")


def contains_text(value, expected_text):
    """Check whether expected text appears in a result string."""
    return expected_text.lower() in str(value).lower()


def main():
    assistant = BusinessAssistant()
    sample_data = '{"Jan": 50000, "Feb": 65000, "Mar": 70000}'

    email = assistant.write_email(
        "Share Q2 sales update",
        "stakeholders",
        "professional",
        "market trends",
    )
    print_result("write_email", contains_text(email, "Subject"))

    report = assistant.generate_report("sales", sample_data, "Q1 2026")
    print_result("generate_report", contains_text(report, "Executive Summary"))

    meeting = assistant.summarize_meeting(
        "Team agreed to update the dashboard. Omar will prepare Q2 numbers. Next meeting set for July 7.",
        "2026-06-30",
        "Sales Team",
    )
    print_result("summarize_meeting", contains_text(meeting, "Action Items"))

    analysis = assistant.analyze_business_data("Analyze monthly revenue growth", sample_data)
    print_result("analyze_business_data", contains_text(analysis, "Calculated Values"))

    client_message = assistant.draft_client_communication(
        "status update",
        "ABC Technologies",
        "The first project milestone has been completed.",
        "professional",
    )
    print_result("draft_client_communication", contains_text(client_message, "Dear ABC Technologies"))

    routed = assistant.process_request("draft a project proposal for ABC Technologies")
    print_result("process_request", contains_text(routed, "ABC Technologies"))


if __name__ == "__main__":
    main()
