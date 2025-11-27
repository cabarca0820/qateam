# QA Team POC

This is a Proof of Concept for a QA Team of AI Agents.

## Prerequisites

- Python 3.8+
- `google-genai` package
- `google-adk` package (ensure you have access to this)

## Setup

1.  **Set your Google API Key:**
    You need a Google API Key to run the agents.
    ```bash
    export GOOGLE_API_KEY='your_api_key_here'
    ```

2.  **Install Dependencies:**
    (If not already installed)
    ```bash
    pip install google-genai
    # Install google-adk if available as a package or ensure it's in your PYTHONPATH
    ```

## Running the Application

To start the QA Team orchestrator:

```bash
python qa_team_poc/main.py
```


## Using ADK Web

You can use the built-in ADK Web UI to interact with your agents.

```bash
adk web qa_team_poc/agents
```

This will start a local server at `http://127.0.0.1:8000`.

