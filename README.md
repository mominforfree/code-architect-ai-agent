# Code Architect - Multi-Agent AI Developer

Code Architect is a command-line multi-agent AI system that works like a small local software development team on your desktop.
You give it a coding prompt, and different agents collaborate to plan, generate, run, review, and fix Python code automatically.

Example prompt:

```text
Build a Python script that calculates compound interest for 10 years, prints yearly balance, and saves a line chart.
```

---

## Overview

This project demonstrates a multi-agent workflow using Python and the OpenAI API.

The system contains three main agents:

1. **PM Agent**
   Converts the user's prompt into clear software requirements.

2. **Coder Agent**
   Generates Python code based on the requirements.

3. **Reviewer Agent**
   Executes the generated code using a controlled subprocess, checks for errors, and sends feedback back to the Coder Agent.

If the generated code fails, the traceback/error is passed back to the Coder Agent, which attempts to fix the code.
The system retries automatically for a limited number of attempts.

---

## How It Works

```text
User Prompt
    ↓
PM Agent creates structured requirements
    ↓
Coder Agent generates Python code
    ↓
Code is saved inside workspace/solution.py
    ↓
Reviewer Agent runs the code
    ↓
If successful → final output is shown
If failed → error is sent back to Coder Agent
    ↓
Coder Agent fixes the code and retries
```

---

## Features

* Multi-agent architecture
* PM Agent for requirement breakdown
* Coder Agent for Python code generation
* Reviewer Agent for code execution and error checking
* Automatic retry and debugging loop
* Saves generated code to a workspace folder
* Saves every coding attempt separately
* Logs agent activity
* Blocks unsafe or blocking patterns like `input()` and `plt.show()`
* Supports chart generation by saving plots as image files
* Beginner-friendly command-line interface

---

## Project Structure

```text
code-architect/
│
├── agents/
│   ├── pm_agent.py
│   ├── coder_agent.py
│   └── reviewer_agent.py
│
├── tools/
│   ├── file_tools.py
│   └── execution_tools.py
│
├── workspace/
│   ├── solution.py
│   ├── logs.txt
│   ├── attempts/
│   └── outputs/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Folder Explanation

### `agents/`

This folder contains the AI agents.

* `pm_agent.py`
  Converts the user's request into structured software requirements.

* `coder_agent.py`
  Generates clean Python code based on the requirements.
  If the previous code fails, it uses the previous error to generate a corrected version.

* `reviewer_agent.py`
  Reviews the generated code by running it through the execution tool.

---

### `tools/`

This folder contains the tools used by the agents.

* `file_tools.py`
  Handles file writing, file reading, logging, and saving coding attempts.

* `execution_tools.py`
  Runs the generated Python file using a restricted subprocess.
  It captures output, catches errors, handles timeouts, and blocks interactive code.

---

### `workspace/`

This folder stores generated files.

* `solution.py`
  The latest generated Python solution.

* `logs.txt`
  Stores activity logs from the agent workflow.

* `attempts/`
  Stores every generated code attempt.

* `outputs/`
  Stores output files such as charts, images, or generated reports.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/code-architect-ai-agent.git
cd code-architect-ai-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

---

## Usage

Run the project:

```bash
python main.py
```

Then enter a coding prompt:

```text
Build a Python script that calculates compound interest for 10 years and saves a line chart in workspace/outputs/compound_interest.png.
```

---

## Example Prompts

```text
Build a Python script that calculates compound interest for 5 years and prints the final amount.
```

```text
Create a Python program that calculates mean, median, and mode from a list of numbers.
```

```text
Build a Python script that creates a bar chart of monthly sales and saves it as an image.
```

```text
Create a BMI calculator using fixed sample values and print the result.
```

```text
Build a Python script that simulates dice rolling 100 times and prints the frequency of each number.
```

---

## Why This Project Matters

This project is not just a basic chatbot.
It shows how AI agents can work together in a structured software development workflow.

It demonstrates:

* Agent-based architecture
* Tool usage
* Code generation
* Code execution
* Error handling
* Debugging loop
* Workspace management
* Practical AI automation

---

## Future Improvements

* Add Docker-based sandbox execution
* Add real OpenAI function calling tools
* Add Streamlit web interface
* Add test generation using pytest
* Add support for multi-file projects
* Add GitHub pull request automation
* Add memory for previous user projects

---

## Tech Stack

* Python
* OpenAI API
* python-dotenv
* Rich
* Matplotlib
* Subprocess
* Pathlib

---

## Author

Built as a portfolio project to demonstrate multi-agent AI development, code generation, tool usage, and automated debugging workflows.
