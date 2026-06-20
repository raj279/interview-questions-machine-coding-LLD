"""
We are building a task management system.
We initialize this system with a list of tasks, and we want a method that prints the tasks in the order that we want
people to complete them.

The task management system is initialized with a list of objects, where each object represents an existing task.
The data model for the task has the following structure:

```
task = {
   "id": int, # unique identifier
   "description": str,
   "is_done": bool, # true if done
   "due_date": str | None, # ISO format: "YYYY-MM-DD" or None/null
   "parent_id": int | None, # unique identifier of parent task, if any
   "assignee": str | None, # user identifier or None/null if unassigned
   "is_high_priority": bool, # True if task is marked high priority
   "created_at": int # Unix epoch time in seconds
}
```

Write a method for this system that lives on a dashboard that is accessed frequently:

`print_prioritized_tasks` should print tasks in priority order in the following format:

```
"Task ID: {id}, Description: {description}"
```

If there is a parent task, add the additional suffix ", parent: {parent_task_description}" to the output.

Here are the rules for how to filter and prioritize these tasks:

Filtering Rules:

* Only include tasks where the task is not done, not assigned, and there isn't
already a task with the same description and due date (sometimes duplicates are
generated).

Prioritization Rules:
Tasks must be printed in a priority order following these rules:

Order tasks by:
   * Earliest "due_date" (if present).
   * If due dates are missing or the same, then prefer high priority tasks over low priority.
   * If same priority, then prefer oldest tasks

We want to see good OOP practices.
"""

from typing import Any


class TaskManager:
    def __init__(self, tasks: list[dict[str, Any]]) -> None:
        pass

    def print_prioritized_tasks(self) -> None:
        pass


def main() -> None:
    tasks: list[dict[str, Any]] = [
        {"id": 1, "description": "Example description", "is_done": False, "due_date": "1971-01-01", "parent_id": None, "assignee": None, "is_high_priority": True, "created_at": 1000},
    ]

    task_manager = TaskManager(tasks=tasks)
    task_manager.print_prioritized_tasks()


if __name__ == "__main__":
    main()