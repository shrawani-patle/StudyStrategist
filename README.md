# StudyStrategist

An AI study assistant for exam preparation. It generates easy notes, finds the most repeated topics in past question papers, and builds a study schedule across multiple exams. A built-in agent can re-plan when you miss a day.

## Features

- **Notes generator:** simple notes with examples and practice questions for any topic
- **PYQ analyser:** reads past question papers (text-based PDFs) and shows the most repeated chapters and topics
- **Study planner:** schedules multiple exams using exam dates, subject strength, and daily study hours
- **Study agent:** chat with the planner, and it uses tools to re-plan, mark topics done, and update your settings

## How it works

1. `plan_input.py` collects your exams, dates, and strength in each subject.
2. `analyse_pyq.py` reads past papers and counts topic frequency.
3. `planner.py` builds a day-by-day plan. Weaker subjects, closer exams, and frequently asked topics get priority.
4. `agent.py` lets you talk to the planner. The AI decides which tool to use (show plan, re-plan, mark topic done, change strength, change hours).

## Concepts used

Generative AI, agentic AI (tool calling), prompt engineering, structured JSON output, PDF text extraction, scheduling logic

## Tech stack

Python, Gemini API, pdfplumber, python-dotenv

## Setup

1. Install the libraries:

   `pip install google-genai python-dotenv pdfplumber`

2. Get a free API key from Google AI Studio.
3. Create a `.env` file in the project folder:

   `GEMINI_API_KEY=your_key_here`

4. Put past papers in `pyqs/<SubjectName>/` (for example `pyqs/TOC/paper1.pdf`).

## Usage

1. `python analyse_pyq.py` (enter the subject folder name)
2. `python plan_input.py` (enter exams, dates, strength, daily hours)
3. `python planner.py` (builds the plan)
4. `python agent.py` (chat with the study agent)

## Current limitations

- Works with text-based PDFs only (scanned papers are not supported yet)
- Command-line only for now

## Roadmap

- [ ] Web interface with Streamlit
- [ ] Notes generation for a full syllabus
- [ ] Scanned PDF support

## About

My first project, built to learn how AI agents work.