# Blue MCP Server

A lightweight FastAPI-hosted Model Context Protocol (MCP) server exposing sample tools, prompts, and resources. The project includes a demo async client you can run locally to validate the server end-to-end.

## Features
- **FastAPI + FastMCP** server with registerable tools, resources, and prompts.
- **Environment-driven config** loaded via `.env` so credentials and deployment details stay private.
- **Async demo client** (`test_client.py`) that lists MCP tools/resources/prompts and performs a sample tool call.

## Requirements
- Python 3.10+
- `pip` / `venv`
- Access to the `blue-mcp` GitHub repository

Install dependencies after activating your virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Environment Variables
All sensitive values should stay in `.env` (already present locally). Never commit that file: it is ignored via `.gitignore`. Use `.env.example` as a template for onboarding teammates.

| Variable | Purpose | Default |
| --- | --- | --- |
| `APP_NAME` | Display name used by FastAPI/FastMCP | `RemoteDemoMCP` |
| `HOST` | Address uvicorn binds to | `0.0.0.0` |
| `PORT` | Port uvicorn listens on | `15808` |
| `MOUNT_PATH` | Base path for MCP routing | `/` |
| `PUBLIC_MCP_URL` | Optional externally reachable MCP endpoint | derived from host/port |
| `MCP_REMOTE_URL` | Override for the demo client URL | derived from host/port |

> Keep the existing `.env` file with current credentials. Update values there as needed; never print or commit them.

## Running the server

```bash
uvicorn server:build_app --host ${HOST:-0.0.0.0} --port ${PORT:-15808} --reload
```

Or simply:

```bash
python server.py
```

You should see output similar to:

```
[MCP] RemoteDemoMCP at http://0.0.0.0:15808/  (MCP endpoints under /mcp)
```

## Checking with the demo client

Ensure the server is running, then execute:

```bash
python test_client.py
```

The script reads `MCP_REMOTE_URL`/`PUBLIC_MCP_URL`/defaults from `.env` and prints the tools, resources, prompts, and a sample `add` invocation.

## Preparing to push to GitHub

1. **Initialize/git fetch** (once per workspace):
   ```bash
   git init
   git remote add origin https://github.com/amirhosseinzolfi/blue-mcp.git
   git fetch origin
   git checkout -b main || git checkout main
   ```
2. **Review changes**: `git status` and `git diff` (make sure `.env` is untracked).
3. **Commit**:
   ```bash
   git add .
   git commit -m "Improve MCP config + docs"
   ```
4. **Push**:
   ```bash
   git push -u origin main
   ```

> If you already have history on GitHub, pull/rebase before pushing: `git pull --rebase origin main`.

## Troubleshooting
- Uvicorn fails to bind: verify `PORT` is free or update `.env`.
- Client cannot connect: set `MCP_REMOTE_URL` to the public URL the server exposes.
- Dependency issues: ensure `.venv` is active and run `pip install -r requirements.txt` again.

## License
Refer to the license in the GitHub repository if applicable.
