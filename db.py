import sqlite3
from datetime import datetime
from typing import List, Optional, Dict, Any

import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'tracker.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'todo',
            priority TEXT DEFAULT 'medium',
            due_date TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects (id)
        )
    ''')
    
    # Reminders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            due_datetime TIMESTAMP NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

# --- Project Operations ---

def create_project(name: str, description: Optional[str] = None) -> Dict[str, Any]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO projects (name, description) VALUES (?, ?)',
        (name, description)
    )
    project_id = cursor.lastrowid
    conn.commit()
    
    project = cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,)).fetchone()
    conn.close()
    return dict(project)

def list_projects() -> List[Dict[str, Any]]:
    conn = get_db_connection()
    projects = conn.execute('SELECT * FROM projects').fetchall()
    conn.close()
    return [dict(p) for p in projects]

def get_project(project_id: int) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    project = conn.execute('SELECT * FROM projects WHERE id = ?', (project_id,)).fetchone()
    conn.close()
    return dict(project) if project else None

# --- Task Operations ---

def add_task(project_id: int, title: str, description: Optional[str] = None, 
             priority: str = 'medium', due_date: Optional[str] = None) -> Dict[str, Any]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        '''INSERT INTO tasks (project_id, title, description, priority, due_date) 
           VALUES (?, ?, ?, ?, ?)''',
        (project_id, title, description, priority, due_date)
    )
    task_id = cursor.lastrowid
    conn.commit()
    
    task = cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    conn.close()
    return dict(task)

def list_tasks(project_id: Optional[int] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    query = 'SELECT * FROM tasks WHERE 1=1'
    params = []
    
    if project_id is not None:
        query += ' AND project_id = ?'
        params.append(project_id)
    
    if status is not None:
        query += ' AND status = ?'
        params.append(status)
        
    tasks = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(t) for t in tasks]

def update_task_status(task_id: int, status: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE tasks SET status = ? WHERE id = ?', (status, task_id))
    conn.commit()
    
    task = cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    conn.close()
    return dict(task) if task else None

# --- Reminder Operations ---

def add_reminder(title: str, due_datetime: str) -> Dict[str, Any]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO reminders (title, due_datetime) VALUES (?, ?)',
        (title, due_datetime)
    )
    reminder_id = cursor.lastrowid
    conn.commit()
    
    reminder = cursor.execute('SELECT * FROM reminders WHERE id = ?', (reminder_id,)).fetchone()
    conn.close()
    return dict(reminder)

def list_reminders(pending_only: bool = True) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    query = 'SELECT * FROM reminders'
    if pending_only:
        query += " WHERE status = 'pending'"
    
    reminders = conn.execute(query).fetchall()
    conn.close()
    return [dict(r) for r in reminders]
