# Autonomous QA Agent

**A small, AI-assisted portfolio project by Rachid Ouddaghour — QA / Software Testing (ISTQB CTFL).**

Transform a user story or acceptance criteria into a risk-aware test plan. The agent has bounded autonomy: it reviews its test design and decides whether a single revision is required.

## Try it in seconds

Open `index.html` in your browser. Select **Load sample**, then **Generate test plan**. The offline mode uses prewritten QA scenarios for a login example and generic templates for other requirements. It is not generative AI.

## Real AI mode (OpenAI)

1. Install Python 3 (https://www.python.org/downloads/).
2. Open a terminal in this project folder.
3. Run `python server.py` (or `python3 server.py` on macOS/Linux).
4. Enter your OpenAI API key when prompted (input is hidden). A browser opens at http://127.0.0.1:8765.
5. Paste a non-confidential requirement and generate a report.

No external Python libraries are required. The server calls the OpenAI Responses API. API access and billing are separate from ChatGPT; three to five requests are made per run. Default model: `gpt-6.3-astra`; if your API account does not allow this model, set the environment variable `OPENAI_MODEL` to an available model supporting JSON output. Never commit your API key. The key stays in the server process, not in the browser or repository.

## Workflow

```mermaid
flowchart TD
    A[Requirement] --> B[Analyse criteria and risks]
    B --> C[Generate scenarios]
    C --> D[Review test design]
    D --> E{Revision recommended?}
    E -->|Yes| F[Revise once]
    F --> G[Final review]
    G --> H[Report and CSV]
    E -->|No| H
```

Features: positive, negative, boundary and robustness scenarios; observable expected results; risk and ambiguity identification; criterion mapping; conditional review and revision; CSV export.

## Architecture

| File | Purpose |
| --- | --- |
| index.html | Responsive UI and offline demonstration |
| agent.py | Prompt orchestration, output validation and bounded revision |
| server.py | Local HTTP server and API access |
| test_agent.py | Unit tests using mocked LLM responses |
| GUIDE_FR.md | Beginner's guide to publishing and presenting this project |

## QA and limitations

Run `python -m unittest -v` from the project directory. Unit tests cover the standard flow, revision, revision limit, input validation, and malformed model output. They use mocked responses. Real model integration requires your own API key and has not been verified against a live OpenAI endpoint in this delivery.

The agent designs tests; it does not execute them. The review is an LLM judgment, not a verified coverage metric. Generated scenarios and assumptions require human validation. The offline mode is deterministic, not AI. No credentials or real customer requirements should be entered into the demo.

## Development approach

This prototype was created through AI-assisted development with ChatGPT/Codex: product specification, code generation, design, test automation and documentation. I use it as a learning project to connect software testing fundamentals with LLM-assisted QA workflows. The goal is to learn to validate and explain AI-generated software, not to claim that I hand-wrote the code.

## Roadmap

- Add a curated dataset of user stories and expected scenarios.
- Measure test-design quality with reproducible evaluations.
- Add Gherkin export and traceability matrices.

OpenAI API: https://platform.openai.com/docs
