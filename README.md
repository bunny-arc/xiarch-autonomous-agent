# Autonomous Research & Workspace AI Agent

An autonomous AI agent built with **LangGraph** and **Google Gemini (`gemini-3.8-flash`)** for the Xiarch Bharat AI Agentic Intern screening assessment. The agent perceives its environment, reasons over goals dynamically without hardcoded rules, executes tools independently, and iterates until the objective is complete.

## Architecture

The agent implements a continuous **Perceive → Reason → Act → Observe** state graph:
- **Reasoning Engine (`agent.py`):** Uses `ChatGoogleGenerativeAI` (`gemini-3.8-flash`) with dynamic tool calling to plan steps, decide which tool to invoke next, refine queries on poor results, and determine task completion.
- **Perception & Action Tools (`tools.py`):**
  - `web_search`: Queries live web information via DuckDuckGo (`ddgs`).
  - `list_workspace_files`: Inspects existing files in the sandboxed `./workspace` directory.
  - `read_workspace_file`: Reads file contents for context and verification.
  - `write_workspace_file`: Creates structured Markdown/text deliverables in `./workspace`.
- **CLI Runner (`main.py`):** Streams live `[Reasoning -> Action]`, `[Observation]`, and `[Final Answer]` logs to the terminal.

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/bunny-arc/xiarch-autonomous-agent.git
   cd xiarch-autonomous-agent
