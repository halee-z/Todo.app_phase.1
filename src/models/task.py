"""Task model for the Todo application."""


class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier (auto-generated, never reused)
        title: Short summary of the task (required, non-empty)
        description: Additional details (optional)
        completed: Completion status (default False)
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """Initialize a Task instance.

        Args:
            task_id: Unique identifier for the task
            title: Task title (must be non-empty after stripping whitespace)
            description: Optional task description
            completed: Task completion status (default False)

        Raises:
            ValueError: If title is empty after stripping whitespace
        """
        stripped_title = title.strip()
        if not stripped_title:
            raise ValueError("Task title cannot be empty")

        self.id = task_id
        self.title = stripped_title
        self.description = description.strip() if description else ""
        self.completed = completed

    def toggle_status(self) -> None:
        """Toggle the completion status of the task."""
        self.completed = not self.completed

    def get_status_icon(self) -> str:
        """Get the status icon for display.

        Returns:
            "[X]" if completed, "[ ]" if incomplete
        """
        return "[X]" if self.completed else "[ ]"

    def __str__(self) -> str:
        """Return a string representation of the task.

        Returns:
            Formatted string with ID, status icon, and title
        """
        return f"[{self.id}] {self.get_status_icon()} {self.title}"
