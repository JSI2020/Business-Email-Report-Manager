"""Main assistant for the Business Email & Report Manager assignment."""

import json
import os
import re

try:
    from dotenv import load_dotenv
except ImportError:
    # This keeps the project runnable before dependencies are installed.
    def load_dotenv():
        return False


try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


from tools import analyze_data, calculate, format_report, web_search


class BusinessAssistant:
    """AI-assisted business writing and reporting helper."""

    def __init__(self):
        # Load environment variables from a local .env file when one exists.
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")

        # The assistant works without OpenAI by using template fallback text.
        self.client = OpenAI(api_key=api_key) if api_key and OpenAI else None
        self.functions = {
            "calculate": calculate,
            "web_search": web_search,
            "analyze_data": analyze_data,
            "format_report": format_report,
        }

    def _use_llm_or_template(self, prompt: str, fallback_text: str) -> str:
        """Use OpenAI when configured, otherwise return the safe template."""
        if not self.client:
            return fallback_text

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You write clear, professional business content.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.4,
            )
            return response.choices[0].message.content.strip()
        except Exception:
            return fallback_text

    def write_email(self, purpose, recipient, tone, research_topic=None):
        """Create a professional email with optional mock research."""
        if not purpose or not recipient or not tone:
            return "Error: Please provide an email purpose, recipient, and tone."

        research_text = ""
        if research_topic and str(research_topic).strip():
            research_result = web_search(research_topic)
            research_text = research_result.get("results", "")

        fallback_text = f"""Subject: {str(purpose).strip().title()}

Dear {str(recipient).strip().title()},

I hope you are doing well. I am writing to share an update regarding {str(purpose).strip()}.

This message is prepared in a {str(tone).strip()} tone so it is clear, respectful, and appropriate for the audience. The key goal is to communicate the main point while keeping the next steps easy to understand.

{f"Relevant research insight: {research_text}" if research_text else "Based on the current business context, this update is intended to support timely and informed decision-making."}

Please let me know if you have any questions or would like to discuss this in more detail.

Best regards,
[Your Name]"""

        prompt = (
            "Write a professional business email with a subject line, greeting, "
            "3 to 5 short paragraphs, closing, and signature placeholder.\n"
            f"Purpose: {purpose}\nRecipient: {recipient}\nTone: {tone}\n"
            f"Research insight: {research_text or 'None'}"
        )
        return self._use_llm_or_template(prompt, fallback_text)

    def generate_report(self, report_type, data, period):
        """Generate a structured business report using the tools module."""
        if not report_type or not data or not period:
            return "Error: Please provide report type, data, and period."

        sum_result = analyze_data(data, "sum")
        average_result = analyze_data(data, "average")
        max_result = analyze_data(data, "max")
        min_result = analyze_data(data, "min")
        growth_result = analyze_data(data, "growth")
        trend_result = analyze_data(data, "trend")
        report_template = format_report(report_type, data, period)

        title = report_template.get("header", f"{report_type.title()} Report - {period}")
        report_date = report_template.get("date", "Not specified")

        fallback_text = f"""{title}
Date: {report_date}

Executive Summary
This report reviews {str(report_type).strip()} performance for {str(period).strip()}. The analysis uses the provided business data to identify performance levels, movement, and possible next steps.

Key Metrics
- Total: {sum_result.get("result")}
- Average: {average_result.get("result")}
- Highest Value: {max_result.get("result")}
- Lowest Value: {min_result.get("result")}
- Growth: {growth_result.get("result")}%
- Trend: {trend_result.get("result")}

Data Analysis
The data shows a {trend_result.get("result")} pattern across the selected period. The total and average values provide a quick view of overall performance, while the highest and lowest values show the range of results.

Recommendations
- Review the strongest period and identify what contributed to performance.
- Investigate any weak points or unusual changes in the data.
- Use the trend and growth results to guide the next business decision."""

        prompt = (
            "Create a professional business report with title, date, executive "
            "summary, key metrics, analysis, and recommendations.\n"
            f"Report type: {report_type}\nPeriod: {period}\nData: {data}\n"
            f"Metrics: total={sum_result}, average={average_result}, max={max_result}, "
            f"min={min_result}, growth={growth_result}, trend={trend_result}"
        )
        return self._use_llm_or_template(prompt, fallback_text)

    def summarize_meeting(self, notes, date, attendees=None):
        """Summarize meeting notes and extract decisions and action items."""
        if not notes or not date:
            return "Error: Please provide meeting notes and a meeting date."

        note_lines = self._split_notes(notes)
        action_keywords = ["will", "to prepare", "to lead", "need to", "assigned"]
        decision_keywords = ["approved", "decided", "agreed", "set"]

        action_items = self._find_keyword_lines(note_lines, action_keywords)
        decisions = self._find_keyword_lines(note_lines, decision_keywords)
        next_meeting = self._find_next_meeting(notes)
        discussion_points = note_lines[:5] if note_lines else [str(notes).strip()]
        attendee_text = attendees if attendees else "Not specified"

        return f"""Meeting Summary
Date: {date}
Attendees: {attendee_text}

Summary
The meeting covered the main business topics listed in the notes, including progress updates, decisions, and follow-up work.

Key Discussion Points
{self._format_bullets(discussion_points)}

Decisions Made
{self._format_bullets(decisions or ["No clear decisions were detected."])}

Action Items
{self._format_bullets(action_items or ["No clear action items were detected."])}

Next Meeting Date
{next_meeting or "No next meeting date was detected."}"""

    def analyze_business_data(self, query, data):
        """Answer a business data question using calculated metrics."""
        if not query or not data:
            return "Error: Please provide an analysis query and business data."

        sum_result = analyze_data(data, "sum")
        average_result = analyze_data(data, "average")
        max_result = analyze_data(data, "max")
        min_result = analyze_data(data, "min")
        growth_result = analyze_data(data, "growth")
        trend_result = analyze_data(data, "trend")

        trend_value = trend_result.get("result")
        growth_value = growth_result.get("result")
        recommendation = "Continue monitoring the data and investigate the drivers behind the trend."
        if trend_value == "increasing":
            recommendation = "Build on the current momentum and identify the actions causing growth."
        elif trend_value == "decreasing":
            recommendation = "Review possible causes of decline and prepare a corrective action plan."
        elif trend_value == "stable":
            recommendation = "Look for opportunities to improve performance beyond the current baseline."

        return f"""Business Data Analysis

Answer to Query
{query}

Calculated Values
- Total: {sum_result.get("result")}
- Average: {average_result.get("result")}
- Highest Value: {max_result.get("result")}
- Lowest Value: {min_result.get("result")}
- Growth: {growth_value}%
- Trend: {trend_value}

Interpretation
The data shows a {trend_value} trend. Growth from the first value to the last value is {growth_value}%, which helps explain the overall direction of the business performance.

Recommendation
{recommendation}"""

    def draft_client_communication(self, comm_type, client, context, tone):
        """Draft a professional client-facing message."""
        if not comm_type or not client or not context or not tone:
            return "Error: Please provide communication type, client, context, and tone."

        comm_type_clean = str(comm_type).strip().lower()
        supported_types = {
            "project proposal": "I would like to share a project proposal based on your current needs.",
            "status update": "I am writing to provide a clear update on the current project status.",
            "response to inquiry": "Thank you for your inquiry. I am happy to provide more information.",
            "follow-up message": "I wanted to follow up on our recent conversation and outline the next step.",
        }
        opening = supported_types.get(
            comm_type_clean,
            "I am writing to share an important business communication with you.",
        )

        fallback_text = f"""Dear {str(client).strip()},

{opening}

Context:
{str(context).strip()}

In a {str(tone).strip()} tone, I would like to confirm that our focus is on providing clear communication, reliable follow-through, and a practical next step.

Please review the information above and let me know a convenient time to discuss the next action.

Best regards,
[Your Name]"""

        prompt = (
            "Draft a professional client communication with greeting, body, "
            "clear call-to-action, closing, and signature placeholder.\n"
            f"Type: {comm_type}\nClient: {client}\nContext: {context}\nTone: {tone}"
        )
        return self._use_llm_or_template(prompt, fallback_text)

    def process_request(self, request):
        """Route simple natural language requests to the correct feature."""
        if not request or not str(request).strip():
            return "Error: Please enter a request."

        request_text = str(request).strip()
        request_lower = request_text.lower()
        sample_data = '{"Jan": 50000, "Feb": 65000, "Mar": 70000}'

        if "email" in request_lower or "write email" in request_lower:
            return self.write_email(request_text, "stakeholders", "professional")
        if "report" in request_lower:
            return self.generate_report("sales", sample_data, "Q1 2026")
        if "meeting" in request_lower or "summarize" in request_lower:
            return self.summarize_meeting(request_text, "Not specified")
        if "analyze" in request_lower or "data" in request_lower or "revenue" in request_lower:
            return self.analyze_business_data(request_text, sample_data)
        if "client" in request_lower or "proposal" in request_lower or "follow-up" in request_lower:
            client = self._extract_client_name(request_text)
            return self.draft_client_communication("project proposal", client, request_text, "professional")

        return self.help_text()

    def help_text(self):
        """Explain the assistant features, tools, and example inputs."""
        return """Business Email & Report Manager Help

Features
1. Write Smart Email - creates professional emails with optional mock research.
2. Generate Business Report - builds structured reports from business data.
3. Summarize Meeting - summarizes notes, decisions, and action items.
4. Analyze Business Data - calculates metrics and explains trends.
5. Draft Client Communication - creates proposals, updates, inquiry responses, and follow-ups.

Tools
- Calculator: basic math, percentages, and growth calculations.
- Mock Web Search: business research without internet access.
- Data Analyzer: totals, averages, min, max, count, trend, and growth.
- Report Formatter: structured report templates.

Example Inputs
- write an email to stakeholders about Q2 sales
- generate a Q1 sales report from Jan Feb Mar data
- summarize these meeting notes
- analyze this revenue data
- draft a project proposal for ABC Technologies"""

    def _split_notes(self, notes):
        """Split notes into short readable points."""
        parts = re.split(r"[\n.;]+", str(notes))
        return [part.strip() for part in parts if part.strip()]

    def _find_keyword_lines(self, lines, keywords):
        """Find note lines that contain any keyword from a list."""
        matches = []
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in keywords):
                matches.append(line)
        return matches

    def _find_next_meeting(self, notes):
        """Detect a simple phrase that mentions the next meeting."""
        match = re.search(r"next meeting[^.\n;]*", str(notes), flags=re.IGNORECASE)
        return match.group(0).strip() if match else None

    def _format_bullets(self, items):
        """Format a list of text values as bullet points."""
        return "\n".join(f"- {item}" for item in items)

    def _extract_client_name(self, request):
        """Try to find a client name after the word 'for'."""
        match = re.search(r"\bfor\s+([A-Za-z0-9 &.-]+)", request)
        return match.group(1).strip() if match else "Client"


def _input_with_default(prompt, default=None):
    """Read input and return a default value when the user enters nothing."""
    value = input(prompt).strip()
    if value:
        return value
    return default


def _print_result(result):
    """Print a clear divider around assistant output."""
    print("\n--- Result ---")
    print(result)
    print("--------------\n")


def main():
    """Run the menu-based command-line interface."""
    assistant = BusinessAssistant()

    while True:
        print("Welcome to Business Email & Report Manager")
        print()
        print("Options:")
        print("1. Write Smart Email")
        print("2. Generate Business Report")
        print("3. Summarize Meeting")
        print("4. Analyze Business Data")
        print("5. Draft Client Communication")
        print("6. Natural Language Request")
        print("7. Help")
        print("8. Exit")
        print()

        choice = input("Choose an option (1-8): ").strip()

        try:
            if choice == "1":
                purpose = input("Email purpose: ").strip()
                recipient = input("Recipient type/name: ").strip()
                tone = input("Tone (formal/professional/friendly): ").strip()
                research_topic = _input_with_default("Optional research topic: ", None)
                _print_result(assistant.write_email(purpose, recipient, tone, research_topic))
            elif choice == "2":
                report_type = input("Report type (sales/revenue/performance/quarterly): ").strip()
                data = input("Data as JSON list or dictionary: ").strip()
                period = input("Period (example: Q1 2026): ").strip()
                _print_result(assistant.generate_report(report_type, data, period))
            elif choice == "3":
                notes = input("Meeting notes: ").strip()
                meeting_date = input("Meeting date: ").strip()
                attendees = _input_with_default("Optional attendees: ", None)
                _print_result(assistant.summarize_meeting(notes, meeting_date, attendees))
            elif choice == "4":
                query = input("Analysis query: ").strip()
                data = input("Data as JSON list or dictionary: ").strip()
                _print_result(assistant.analyze_business_data(query, data))
            elif choice == "5":
                comm_type = input("Communication type: ").strip()
                client = input("Client name/company: ").strip()
                context = input("Context/details: ").strip()
                tone = input("Tone: ").strip()
                _print_result(assistant.draft_client_communication(comm_type, client, context, tone))
            elif choice == "6":
                request = input("Enter your request: ").strip()
                _print_result(assistant.process_request(request))
            elif choice == "7":
                _print_result(assistant.help_text())
            elif choice == "8":
                print("Goodbye.")
                break
            else:
                print("Please choose a valid option from 1 to 8.\n")
        except Exception as error:
            print(f"Something went wrong: {error}\n")


if __name__ == "__main__":
    main()
