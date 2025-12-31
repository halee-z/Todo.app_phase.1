"""TaskManager service for managing todo tasks."""

from typing import List, Optional, Dict
from src.models.task import Task


class TaskManager:
    """Manages the collection of tasks and provides CRUD operations.

    Attributes:
        tasks: In-memory list of all active tasks
        next_id: Counter tracking the next available task ID
    """

    def __init__(self):
        """Initialize TaskManager with empty task list."""
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and add a new task.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            The newly created Task object

        Raises:
            ValueError: If title is empty
        """
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks.

        Returns:
            List of all Task objects
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Find a task by its ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None) -> bool:
        """Update an existing task's title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional, None to keep current)
            description: New description (optional, None to keep current)

        Returns:
            True if task was updated, False if task not found

        Raises:
            ValueError: If provided title is empty
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            stripped_title = title.strip()
            if not stripped_title:
                raise ValueError("Task title cannot be empty")
            task.title = stripped_title

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            True if status was toggled, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.toggle_status()
            return True
        return False

    def get_task_count(self) -> Dict[str, int]:
        """Get counts of tasks by completion status.

        Returns:
            Dictionary with 'total', 'complete', and 'incomplete' counts
        """
        total = len(self.tasks)
        complete = sum(1 for task in self.tasks if task.completed)
        incomplete = total - complete

        return {
            'total': total,
            'complete': complete,
            'incomplete': incomplete
        }
