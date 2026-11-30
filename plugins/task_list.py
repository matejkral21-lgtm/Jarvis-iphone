"""Persistent local task list for JARVIS."""
from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from threading import RLock
from uuid import uuid4


TASKS_FILE = Path.home() / ".jarvis" / "tasks.json"
_LOCK = RLock()
_MAX_TASKS = 500
_MAX_TITLE_LENGTH = 240


PLUGIN = {
    "name": "task_list",
    "description": (
        "Manage a private task list stored locally on this computer. Use operation "
        "'add' to save a task, 'list' to show open tasks, or 'complete' only when "
        "the user says a task is done. For completion, pass the exact task_id from "
        "a prior list result; never guess an ID. This is not for timed reminders."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "operation": {
                "type": "STRING",
                "enum": ["add", "list", "complete"],
                "description": "Task operation to perform.",
            },
            "title": {
                "type": "STRING",
                "description": "Task title for add; exact title may be used for complete if unique.",
            },
            "task_id": {
                "type": "STRING",
                "description": "Exact ID shown by list, required to complete a specific task.",
            },
            "include_completed": {
                "type": "BOOLEAN",
                "description": "For list, also include completed tasks.",
            },
        },
        "required": ["operation"],
    },
}


def _read_tasks() -> list[dict]:
    if not TASKS_FILE.exists():
        return []

    data = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    if not isinstance(data, list) or len(data) > _MAX_TASKS:
        raise ValueError("The task file has an invalid format.")

    for task in data:
        if (
            not isinstance(task, dict)
            or not isinstance(task.get("id"), str)
            or not isinstance(task.get("title"), str)
            or task.get("status") not in {"open", "done"}
        ):
            raise ValueError("The task file contains an invalid task.")
    return data


def _write_tasks(tasks: list[dict]) -> None:
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    temp_path: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=TASKS_FILE.parent,
            prefix=".tasks-",
            suffix=".tmp",
            delete=False,
        ) as temp_file:
            temp_path = temp_file.name
            json.dump(tasks, temp_file, ensure_ascii=False, indent=2)
            temp_file.write("\n")
        os.replace(temp_path, TASKS_FILE)
    finally:
        if temp_path and os.path.exists(temp_path):
            os.unlink(temp_path)


def _list_tasks(include_completed: bool) -> str:
    tasks = _read_tasks()
    visible = tasks if include_completed else [
        task for task in tasks if task["status"] == "open"
    ]
    if not visible:
        return "There are no tasks to show."

    lines = []
    for task in visible[:30]:
        marker = "done" if task["status"] == "done" else "open"
        lines.append(f"{task['id']} [{marker}] {task['title']}")
    if len(visible) > 30:
        lines.append(f"Showing 30 of {len(visible)} tasks.")
    return "\n".join(lines)


def _complete_task(task_id: str, title: str) -> str:
    tasks = _read_tasks()
    requested_id = task_id.strip()
    requested_title = " ".join(title.split()).casefold()

    if requested_id:
        matches = [task for task in tasks if task["id"] == requested_id]
    elif requested_title:
        matches = [
            task for task in tasks
            if task["title"].casefold() == requested_title
        ]
    else:
        return "Provide the exact task ID from the task list."

    if not matches:
        return "No matching task was found; list tasks to get the exact ID."
    if len(matches) > 1:
        ids = ", ".join(task["id"] for task in matches)
        return f"That title matches multiple tasks. Use one exact ID: {ids}."

    task = matches[0]
    if task["status"] == "done":
        return f"Task {task['id']} is already complete."
    task["status"] = "done"
    task["completed_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
    _write_tasks(tasks)
    return f"Completed task {task['id']}: {task['title']}."


def run(parameters: dict, player=None, session_memory=None) -> str:
    operation = str(parameters.get("operation", "")).strip().lower()
    try:
        with _LOCK:
            if operation == "add":
                title = " ".join(str(parameters.get("title", "")).split())
                if not title:
                    return "A task title is required."
                if len(title) > _MAX_TITLE_LENGTH:
                    return f"Task titles must be {_MAX_TITLE_LENGTH} characters or fewer."
                tasks = _read_tasks()
                if len(tasks) >= _MAX_TASKS:
                    return "The task list is full; no task was added."
                task = {
                    "id": uuid4().hex[:8],
                    "title": title,
                    "status": "open",
                    "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                }
                tasks.append(task)
                _write_tasks(tasks)
                return f"Added task {task['id']}: {title}."

            if operation == "list":
                return _list_tasks(bool(parameters.get("include_completed", False)))

            if operation == "complete":
                return _complete_task(
                    str(parameters.get("task_id", "")),
                    str(parameters.get("title", "")),
                )

        return "Choose add, list, or complete."
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        return f"The local task list could not be updated: {exc}"
