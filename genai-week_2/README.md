# Week 2 - Research Agent

## Overview

This project is a research assistant built for Week 2 of the GenAI track. The agent can search the web, fetch webpage content, and generate answers using an LLM through OpenRouter. The project also includes a terminal-based user interface (TUI) built using Textual.

## Features

* Tool-calling agent loop
* Web search using Serper API
* Webpage fetching using Requests and Trafilatura
* Research answer generation using OpenRouter
* Textual-based terminal interface
* Multi-step reasoning with tool usage
* Keyboard shortcuts for the TUI

## Project Structure

week_2/

├── builds/

│   ├── build1_custom_tools.py

│   ├── build2_sdk_tools.py

│   └── build3_tui.py

│

├── project/

│   ├── agent.py

│   ├── tools.py

│   ├── tui.py

│   └── SUBMISSION.md

│

├── requirements.txt

├── .env.example

├── .gitignore

└── README.md

## Installation

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a file named `.env` in the root directory.

Example:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
SERPER_API_KEY=your_serper_api_key
```

Do not upload your `.env` file to GitHub.

## Running the Agent

Run the command-line version:

```bash
cd project
python agent.py
```

## Running the TUI

```bash
cd project
python tui.py
```

## Keyboard Shortcuts

| Shortcut | Action                    |
| -------- | ------------------------- |
| Ctrl + L | Clear displayed chat      |
| Ctrl + K | Clear history and display |
| Ctrl + Q | Quit application          |

## Technologies Used

* Python
* OpenAI SDK
* OpenRouter
* Requests
* Trafilatura
* Serper API
* Textual
* python-dotenv

## Notes

This project was developed as part of the Week 2 assignment on tools, agents, and terminal user interfaces. The implementation demonstrates tool calling, web research workflows, and interactive terminal applications.
