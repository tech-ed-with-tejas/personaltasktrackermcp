# Personal Project Tracker MCP Server

A local Model Context Protocol (MCP) server for tracking personal projects, tasks, and reminders. Built with Python, `fastmcp`, and SQLite.

## Features

- **Project Management**: Create, list, and track projects.
- **Task Tracking**: Add tasks to projects with priorities and due dates.
- **Reminders**: Set and list reminders.
- **Local Storage**: All data is stored securely in a local SQLite database (`tracker.db`).

## Prerequisites

- Python 3.10 or higher
- `uv` package manager (recommended) or `pip`

## Installation

1.  Clone this repository.
2.  Install dependencies:
    ```bash
    uv sync
    # OR
    pip install fastmcp
    ```

## Usage

### Running the Server

To start the MCP server:

```bash
uv run server.py
# OR
python server.py
```

### Connecting to Claude Desktop

Add the following to your `claude_desktop_config.json` (usually found in `~/Library/Application Support/Claude/` on macOS):

```json
{
  "mcpServers": {
    "project-tracker": {
      "command": "/path/to/uv",
      "args": [
        "run",
        "/ABSOLUTE/PATH/TO/personal_project_tracker/server.py"
      ]
    }
  }
}
```

Replace `/path/to/uv` with your `uv` path (run `which uv` to find it) and update the path to `server.py`.

## Development

- **Run Tests**:
  ```bash
  uv run test_server.py
  ```

## License

[MIT](LICENSE)
