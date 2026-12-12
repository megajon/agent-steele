# Agent Steele

Agent Steele is an evolving AI engineering project exploring tool calling,
persistent memory, research automation, Model Context Protocol (MCP), and
multi-agent orchestration. Its objective is to build a practical personal AI
assistant while developing clear, testable foundations for more capable agent
systems.

The current implementation is a synchronous command-line assistant. The broader
research areas below describe the project's direction, not completed features.

## Implemented capabilities

- Interactive terminal conversations using the OpenAI Agents SDK.
- Configurable model selection, defaulting to `gpt-4.1-mini`.
- Hosted web search through `WebSearchTool`.
- Two local function tools: current date/time with timezone, and basic system
  information (OS, OS version, architecture, and Python version).
- Conversation context through `SQLiteSession("steele-local")`. No database path
  is passed: the installed SDK defaults to an **in-memory** SQLite database.
  Context is retained during the process, but is not persisted across restarts.
- A maximum of five agent turns per submitted prompt, blank-input handling,
  `exit`/`quit`, and graceful keyboard/EOF termination.
- Configuration helpers and a separate PostgreSQL connection diagnostic using
  SSL and a ten-second connection timeout. PostgreSQL is not wired into chat.
- Three automated tests for database URL configuration.

The agent instructions request source URLs for research and treat external
content as untrusted. These instructions are guidance, not a security boundary
or a guarantee that answers are accurate.

## Technology stack

Python, OpenAI Agents SDK, OpenAI API, python-dotenv, SQLite (via the SDK),
Psycopg 3 for the optional PostgreSQL helper, and pytest. `requirements.txt`
contains the existing pinned environment snapshot, including transitive and
currently unused packages. Installed MCP, browser, and HTTP libraries do not
mean those integrations are implemented. The snapshot includes `pywin32`, so
installation as supplied targets Windows; other platforms may need dependency
adjustments.

## Architecture and directory structure

```text
Terminal input -> main.py -> create_agent() -> Runner.run_sync()
                                            |-> OpenAI model / hosted web search
                                            |-> local date/time and system tools
                                            `-> in-memory SQLiteSession

.env / process environment -> config.py -> model and credential configuration
                                      `-> db.py -> PostgreSQL (separate helper)
```

```text
agent-steele/
|-- steele/
|   |-- __init__.py
|   |-- main.py          # Interactive entry point and session lifecycle
|   |-- agent.py         # Instructions, model selection, and tool registration
|   |-- tools.py         # Local function tools
|   |-- config.py        # dotenv loading and environment accessors
|   `-- db.py            # Optional PostgreSQL connection helper
|-- tests/
|   `-- test_config.py   # Database URL configuration tests
|-- data/                # Local private data; ignored by Git
|-- migrations/          # Reserved directory; currently empty
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- README.md
`-- LICENSE
```

Empty directories are not tracked by Git. There is no migration framework,
background worker, web interface, MCP integration, or agent handoff layer yet.

## Installation (Windows PowerShell)

The existing development environment uses Python 3.14.0. Other Python versions
have not been validated for this pinned dependency snapshot. Install Python
with the Windows launcher available, then run:

```powershell
git clone https://github.com/megajon/agent-steele.git
Set-Location agent-steele
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

For an existing checkout, begin with `Set-Location` to that directory. Copy the
example only when creating a new `.env`; preserve any existing local settings.
If PowerShell blocks activation, use the virtual environment interpreter
directly, for example `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.
Activation is optional and no execution-policy change is required.

### Environment configuration

The application reads these three variables through `steele/config.py`:

| Variable | Purpose | Default / requirement |
| --- | --- | --- |
| `OPENAI_API_KEY` | Authenticate OpenAI requests | Required to launch chat; supply your own key locally |
| `OPENAI_MODEL` | Select the model | `gpt-4.1-mini` when unset or empty |
| `DATABASE_URL` | PostgreSQL connection string | Required only for `steele.db`; unused by chat |

`python-dotenv` loads `.env`; existing process environment values take precedence.
A PostgreSQL URL has the form `postgresql://USER:PASSWORD@HOST:5432/DATABASE`.
Use real values only in private configuration, and URL-encode special characters
in credentials. The database helper enforces `sslmode="require"`; it does not
configure certificate verification or create database tables.

## Launching Agent Steele

From the repository root with the environment activated:

```powershell
python -m steele.main
```

Or without activation:

```powershell
.\.venv\Scripts\python.exe -m steele.main
```

Enter a prompt at `You:`. Type `exit` or `quit`, or press Ctrl+C, to stop.
Each nonempty prompt can make real API requests. The CLI reports exception
class names instead of full error details.

To explicitly test your separately configured PostgreSQL connection:

```powershell
python -m steele.db
```

This connects to the configured server and prints its database name and version.
It is not required for the assistant and should not be run with private output
shared publicly.

## Automated tests

```powershell
python -m pytest -q
```

Without activation, use `.\.venv\Scripts\python.exe -m pytest -q`.
The current three tests set or remove `DATABASE_URL` using pytest's monkeypatch
fixture. They check valid, missing, and empty configuration without making API
requests or connecting to a database. They do not cover chat, tools, research
quality, or integration behavior.

## API usage, privacy, and costs

You need an OpenAI API account with access to the configured model and hosted
web search. Model requests and hosted tools can incur charges; consult your
account's current pricing and usage controls before running the assistant.
The five-turn limit bounds agent iterations per prompt, not dollars or total
session usage. Conversation context can increase input-token usage as a session
grows. No cost estimator, application spending cap, or retry policy is implemented.

Prompts, conversation context, and tool results may be sent to OpenAI. The Agents
SDK may also export traces containing inputs, outputs, and tool data under its
default tracing configuration. Review SDK tracing settings before using private
data. The system-information tool exposes basic machine metadata to the agent.
Do not enter secrets or sensitive personal data into prompts.

`.env`, virtual environments, Python caches, private data directories, local
SQLite databases and their sidecars, and common conversation-history paths are
excluded by `.gitignore`. Keep personal files in `data/` or `private/`; ignore
rules cannot detect arbitrary sensitive content in other files. Review eligible
files before every public commit. Persistent conversation storage, if added,
will need retention and access-control decisions as well as Git exclusions.

## Development roadmap (planned)

- Durable conversation storage and structured memory with retention controls.
- Repeatable research workflows with source validation and evaluation.
- MCP server connections and explicit tool permissions.
- Multi-agent orchestration, handoffs, and task coordination.
- Broader unit and mocked integration tests, followed by CI automation.
- Dependency cleanup, portability validation, and clearer runtime/dev separation.
- Usage observability and configurable cost controls.

These are development goals; no implementation timeline is promised.

## License

MIT License. Copyright (c) 2026 Jonathan Seubert. See [LICENSE](LICENSE).
