class Task:
    def __init__(self, id: int, description: str, is_done: bool, due_date: str | None, parent_id: int | None, assignee: str | None, is_high_priority: bool, created_at: int) -> None:
        self.id = id
        self.description = description
        self.is_done = is_done
        self.due_date = due_date
        self.parent_id = parent_id
        self.assignee = assignee
        self.is_high_priority = is_high_priority
        self.created_at = created_at

class TaskManager:
    def __init__(self, tasks: list[dict[str, Any]]) -> None:
        self.tasks = [Task(**task) for task in tasks]
    
    def sort_tasks(self, tasks: list[Task]) -> list[Task]:
        # Sort tasks based on the prioritization rules
        return sorted(tasks, key=lambda task: (
            task.due_date if task.due_date else "9999-12-31",  # Earliest due date first
            not task.is_high_priority,  # High priority first
            task.created_at  # Oldest tasks first
        ))

    def print_prioritized_tasks(self) -> None:
        # Filter tasks based on the given rules
        s = set()
        filtered_tasks = []
        for task in self.tasks:
            if not task.is_done and task.assignee is None:
                key = (task.description, task.due_date)
                if key not in s:
                    s.add(key)
                    filtered_tasks.append(task)
        
        sorted_tasks = self.sort_tasks(filtered_tasks)
        for task in sorted_tasks:
            if task.parent_id is not None:
                parent_task = next((t for t in self.tasks if t.id == task.parent_id), None)
                parent_description = parent_task.description if parent_task else "Unknown"
                print(f"Task ID: {task.id}, Description: {task.description}, parent: {parent_description}")
            else:
                print("Task ID: {}, Description: {}".format(task.id, task.description), end="\n")

def main() -> None:
    tasks: list[dict[str, Any]] = [
        {"id": 1, "description": "Should be 2nd", "is_done": False, "due_date": "2025-09-20", "parent_id": None, "assignee": None, "is_high_priority": True, "created_at": 1000},
        {"id": 2, "description": "Should be 1st", "is_done": False, "due_date": "2025-09-15", "parent_id": None, "assignee": None, "is_high_priority": False, "created_at": 1001},
        {"id": 3, "description": "Should be 4th", "is_done": False, "due_date": None, "parent_id": None, "assignee": None, "is_high_priority": True, "created_at": 900},
        {"id": 4, "description": "Should be 5th", "is_done": False, "due_date": None, "parent_id": None, "assignee": None, "is_high_priority": False, "created_at": 800},
        {"id": 5, "description": "Should be 6th", "is_done": False, "due_date": None, "parent_id": 4, "assignee": None, "is_high_priority": False, "created_at": 850},
        {"id": 6, "description": "Filtered out because done", "is_done": True, "due_date": "2025-09-10", "parent_id": None, "assignee": None, "is_high_priority": True, "created_at": 500},
        {"id": 7, "description": "Filtered out because assigned", "is_done": False, "due_date": "2025-09-10", "parent_id": None, "assignee": "user123", "is_high_priority": False, "created_at": 600},
        {"id": 8, "description": "Should be 1st", "is_done": False, "due_date": "2025-09-15", "parent_id": None, "assignee": None, "is_high_priority": True, "created_at": 2000},
        {"id": 9, "description": "Should be 5th", "is_done": False, "due_date": None, "parent_id": None, "assignee": None, "is_high_priority": False, "created_at": 860},
        {"id": 10, "description": "Should be 3rd", "is_done": False, "due_date": "2025-09-20", "parent_id": None, "assignee": None, "is_high_priority": False, "created_at": 1000},
        {"id": 0, "description": "Zero parent", "is_done": False, "due_date": None, "parent_id": None, "assignee": None, "is_high_priority": False, "created_at": 10000},
        {"id": 11, "description": "Child of zero", "is_done": False, "due_date": None, "parent_id": 0, "assignee": None, "is_high_priority": False, "created_at": 10001},   
    ]

    task_manager = TaskManager(tasks=tasks)
    task_manager.print_prioritized_tasks()


if __name__ == "__main__":
    main()
