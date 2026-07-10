# Business Email & Report Manager

## Project Objective

Business Email & Report Manager is an AI-powered business assistant for professional communication, business reporting, meeting summaries, data analysis, and client communication. It is designed as a clean Python assignment project for an Agentic AI Bootcamp.

The assistant can use OpenAI when an API key is available. If no API key is provided, it still runs with safe template-based fallback responses.

## Features / Capabilities

### 1. Smart Email Writer

Creates professional emails based on a purpose, recipient, tone, and optional research topic. If a research topic is provided, the assistant uses the mock web search tool to add business context.

### 2. Report Generator

Generates structured business reports from JSON data. Reports include an executive summary, key metrics, data analysis, and recommendations.

### 3. Meeting Summarizer

Summarizes raw meeting notes into key discussion points, decisions made, action items, and next meeting information when detected.

### 4. Data Analyzer

Analyzes business data using totals, averages, maximum values, minimum values, growth percentage, and trend detection.

### 5. Client Communication Drafter

Drafts professional client messages such as project proposals, status updates, responses to inquiries, and follow-up messages.

## Tools

### Calculator

Safely calculates basic math, percentages, and growth formulas such as `15% of 200` and `(75000 - 50000) / 50000 * 100`.

### Mock Web Search

Returns mock business research for topics such as market trends, industry news, competitor information, best practices, AI adoption, sales strategy, and customer retention.

### Data Analyzer

Parses JSON list or dictionary data and calculates sum, average, max, min, count, trend, and growth.

### Report Formatter

Creates structured report templates with headers, sections, bullet points, dates, and metric placeholders.

## Why This Project Is Useful

This project can help:

- Small business owners create polished business communication quickly
- Sales managers summarize revenue and sales performance
- Marketing professionals prepare client-ready updates
- Team leaders summarize meetings and action items
- Entrepreneurs draft proposals, reports, and follow-up messages

## Project Structure

```text
business-email-report-manager/
├── business_assistant.py
├── tools.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── examples/
│   ├── email_examples.txt
│   ├── report_examples.txt
│   ├── meeting_examples.txt
│   ├── data_analysis_examples.txt
│   └── client_communication_examples.txt
└── tests/
    └── test_features.py
```

## Installation

From the project folder, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Environment Setup

1. Copy `.env.example` to a new file named `.env`.
2. Add `OPENAI_API_KEY` if you have an OpenAI API key.
3. Leave the value empty or skip `.env` if you want to use template fallback responses.
4. Do not commit `.env` to GitHub.

Example `.env`:

```text
OPENAI_API_KEY=your_openai_api_key_here
```

## How to Run

```powershell
python business_assistant.py
```

## CLI Menu

When the app runs, it shows this menu:

```text
Welcome to Business Email & Report Manager

Options:
1. Write Smart Email
2. Generate Business Report
3. Summarize Meeting
4. Analyze Business Data
5. Draft Client Communication
6. Natural Language Request
7. Help
8. Exit
```

## Example Usage

### Smart Email Writer

Menu option: `1`

Example input:

```text
Purpose: Share Q2 sales update
Recipient: stakeholders
Tone: professional
Research topic: market trends
```

Example output:

```text
Subject: Share Q2 Sales Update

Dear Stakeholders,

I hope you are doing well. I am writing to share an update regarding Q2 sales.

Relevant research insight: Market trend research suggests businesses are prioritizing automation, data-driven decisions, and faster customer response times.

Best regards,
[Your Name]
```

### Report Generator

Menu option: `2`

Example input:

```text
Report type: sales
Data: {"Jan": 50000, "Feb": 65000, "Mar": 70000}
Period: Q1 2026
```

Example output:

```text
Sales Report - Q1 2026
Executive Summary
Key Metrics
- Total: 185000.0
- Average: 61666.666666666664
- Growth: 40.0%
Recommendations
```

### Meeting Summarizer

Menu option: `3`

Example input:

```text
Date: 2026-06-30
Attendees: Sales Team, Product Team
Notes: Team agreed to update the sales dashboard. Omar will prepare Q2 numbers. Next meeting set for July 7.
```

Example output:

```text
Meeting Summary
Date: 2026-06-30
Attendees: Sales Team, Product Team
Decisions Made
- Team agreed to update the sales dashboard
Action Items
- Omar will prepare Q2 numbers
Next Meeting Date
Next meeting set for July 7
```

### Data Analyzer

Menu option: `4`

Example input:

```text
Query: Analyze monthly revenue growth
Data: {"Jan": 50000, "Feb": 65000, "Mar": 70000}
```

Example output:

```text
Business Data Analysis
Calculated Values
- Total: 185000.0
- Average: 61666.666666666664
- Highest Value: 70000.0
- Lowest Value: 50000.0
- Growth: 40.0%
- Trend: increasing
```

### Client Communication Drafter

Menu option: `5`

Example input:

```text
Communication type: status update
Client: ABC Technologies
Context: The first project milestone has been completed and the next review is ready.
Tone: professional
```

Example output:

```text
Dear ABC Technologies,

I am writing to provide a clear update on the current project status.

Context:
The first project milestone has been completed and the next review is ready.

Please review the information above and let me know a convenient time to discuss the next action.

Best regards,
[Your Name]
```

## Testing

Run the tool demo block:

```powershell
python tools.py
```

Run a syntax check:

```powershell
python -m py_compile business_assistant.py tools.py tests/test_features.py
```

If `pytest` is installed, run the tests:

```powershell
pytest tests/test_features.py
```

## Mock Web Search Note

The web search tool is mocked for assignment simplicity. It does not use the internet or a real web API. Later, it can be replaced with a real search API such as a business news API or search provider.

## Design Notes

- Uses input validation to catch missing required fields
- Uses try/except error handling in tool functions and LLM fallback logic
- Keeps reusable tools in `tools.py`
- Uses a class-based `BusinessAssistant`
- Works safely without an OpenAI API key by returning template-based fallback content
- Does not hardcode or print API keys

## Submission Checklist

- [x] `business_assistant.py` included
- [x] `tools.py` included
- [x] `README.md` completed
- [x] `requirements.txt` included
- [x] `.env.example` included
- [x] `examples` folder included
- [x] `tests` folder included
- [x] All 5 features implemented
- [x] All 4 tools implemented
- [x] App runs from CLI
- [x] No API key committed
