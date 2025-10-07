# Thoughtful AI — Simple Support Agent (Technical Screen)

## What this is
A simple support agent that answers questions about Thoughtful AI's Agents (EVA, CAM, PHIL) using a hardcoded dataset. If a question does not match, the agent provides a friendly fallback. Optionally, it can use OpenAI for better fallback responses if you set an API key.

## Files
- 'agent_cli.py' — Command-line interactive agent (primary).
- 'agent_streamlit.py' — Optional web UI (Streamlit).
- 'requirements.txt' — Python dependencies.

## How to run (CLI)
1. Install Python 3.8+.
2. Open Terminal / PowerShell in this folder.
3. (Optional) create and activate a virtual environment:
   '''powershell
   python -m venv venv
   .\venv\Scripts\Activate

## Setup & Usage
### Install dependencies
Run this command in your terminal: pip install -r requirements.txt


### Run the Agent
python agent_cli.py


### Example Queries
Try asking:
What does the eligibility verification agent (EVA) do?
What does the claims processing agent (CAM) do?
How does the payment posting agent (PHIL) work?


For any random or unrelated question, the agent will respond with a fallback message.


