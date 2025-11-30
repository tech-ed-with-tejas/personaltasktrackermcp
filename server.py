from fastmcp import FastMCP
import db
from typing import List, Optional

# Initialize the MCP server
mcp = FastMCP("Personal Project Tracker")

# Initialize database on module load
db.init_db()

# --- Resources ---

@mcp.resource("projects://list")
def list_projects_resource() -> str:
    """List all projects as a JSON string."""
    import json
    projects = db.list_projects()
    return json.dumps(projects, indent=2, default=str)

@mcp.resource("tasks://{project_id}/list")
def list_tasks_resource(project_id: int) -> str:
    """List all tasks for a specific project as a JSON string."""
    import json
    tasks = db.list_tasks(project_id=project_id)
    return json.dumps(tasks, indent=2, default=str)

# --- Tools ---

@mcp.tool()
def create_project(name: str, description: str = None) -> str:
    """Create a new project.
    
    Args:
        name: The name of the project.
        description: A brief description of the project.
    """
    project = db.create_project(name, description)
    return f"Created project '{project['name']}' with ID {project['id']}"

@mcp.tool()
def list_projects() -> str:
    """List all projects."""
    projects = db.list_projects()
    if not projects:
        return "No projects found."
    
    result = "Projects:\n"
    for p in projects:
        result += f"- [{p['id']}] {p['name']} ({p['status']})\n"
    return result

@mcp.tool()
def add_task(project_id: int, title: str, description: str = None, priority: str = 'medium', due_date: str = None) -> str:
    """Add a task to a project.
    
    Args:
        project_id: The ID of the project.
        title: The title of the task.
        description: Detailed description of the task.
        priority: Priority level (low, medium, high).
        due_date: Due date in YYYY-MM-DD format.
    """
    task = db.add_task(project_id, title, description, priority, due_date)
    return f"Added task '{task['title']}' to project {project_id} (Task ID: {task['id']})"

@mcp.tool()
def list_tasks(project_id: int = None, status: str = None) -> str:
    """List tasks, optionally filtered by project or status.
    
    Args:
        project_id: Filter by project ID.
        status: Filter by task status (e.g., 'todo', 'done').
    """
    tasks = db.list_tasks(project_id, status)
    if not tasks:
        return "No tasks found."
    
    result = "Tasks:\n"
    for t in tasks:
        result += f"- [{t['id']}] {t['title']} ({t['status']}) - Priority: {t['priority']}\n"
    return result

@mcp.tool()
def update_task_status(task_id: int, status: str) -> str:
    """Update the status of a task.
    
    Args:
        task_id: The ID of the task.
        status: The new status (e.g., 'in-progress', 'done').
    """
    task = db.update_task_status(task_id, status)
    if task:
        return f"Updated task {task_id} status to '{status}'"
    return f"Task {task_id} not found."

@mcp.tool()
def add_reminder(title: str, due_datetime: str) -> str:
    """Add a reminder.
    
    Args:
        title: The reminder text.
        due_datetime: When to remind, in YYYY-MM-DD HH:MM format.
    """
    reminder = db.add_reminder(title, due_datetime)
    return f"Added reminder: '{title}' for {due_datetime}"

@mcp.tool()
def list_reminders() -> str:
    """List all pending reminders."""
    reminders = db.list_reminders()
    if not reminders:
        return "No pending reminders."
    
    result = "Reminders:\n"
    for r in reminders:
        result += f"- [{r['id']}] {r['title']} at {r['due_datetime']}\n"
    return result

if __name__ == "__main__":
    mcp.run()
