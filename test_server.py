import db
import os

def test_workflow():
    print("Initializing DB...")
    db.init_db()
    
    print("\n--- Testing Project Creation ---")
    project = db.create_project("My New Project", "Tracking my personal goals")
    print(project)
    
    projects = db.list_projects()
    assert len(projects) > 0
    project_id = projects[-1]['id']
    print(f"Verified project created with ID: {project_id}")
    
    print("\n--- Testing Task Addition ---")
    task = db.add_task(project_id, "Complete MCP Server", "Finish the code", "high", "2023-12-31")
    print(task)
    
    print("\n--- Testing Task Listing ---")
    tasks = db.list_tasks(project_id)
    print(tasks)
    assert any(t['title'] == "Complete MCP Server" for t in tasks)
    
    print("\n--- Testing Reminder Addition ---")
    reminder = db.add_reminder("Buy groceries", "2023-12-01 10:00")
    print(reminder)
    
    print("\n--- Testing Reminder Listing ---")
    reminders = db.list_reminders()
    print(reminders)
    assert any(r['title'] == "Buy groceries" for r in reminders)

    print("\nAll tests passed!")

if __name__ == "__main__":
    if os.path.exists("tracker.db"):
        os.remove("tracker.db") # Start fresh
    test_workflow()
