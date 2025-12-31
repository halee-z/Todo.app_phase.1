"""Input handling and validation functions."""

from typing import Optional
from src.services.task_manager import TaskManager
from src.cli.display import display_error


def get_integer_input(prompt: str, min_val: int, max_val: int) -> Optional[int]:
    """Get and validate integer input within a range.

    Args:
        prompt: Prompt message to display
        min_val: Minimum valid value (inclusive)
        max_val: Maximum valid value (inclusive)

    Returns:
        Valid integer if successful, None if validation fails
    """
    try:
        value = int(input(prompt))
        if min_val <= value <= max_val:
            return value
        else:
            display_error(f"Please enter a number between {min_val} and {max_val}")
            return None
    except ValueError:
        display_error("Please enter a valid number")
        return None


def get_task_id(prompt: str, task_manager: TaskManager) -> Optional[int]:
    """Get and validate a task ID from user input.

    Args:
        prompt: Prompt message to display
        task_manager: TaskManager instance to validate ID exists

    Returns:
        Valid task ID if successful, None if validation fails
    """
    try:
        task_id = int(input(prompt))
        if task_id < 1:
            display_error("Task ID must be a positive number")
            return None

        task = task_manager.get_task_by_id(task_id)
        if not task:
            display_error(f"Task with ID {task_id} not found")
            return None

        return task_id
    except ValueError:
        display_error("Please enter a valid numeric ID")
        return None


def get_task_title(prompt: str, required: bool = True) -> Optional[str]:
    """Get and validate task title from user input.

    Args:
        prompt: Prompt message to display
        required: Whether title is required (default True)

    Returns:
        Valid title string if successful, None if validation fails,
        empty string if not required and user skips
    """
    title = input(prompt).strip()

    if not title:
        if required:
            display_error("Task title cannot be empty. Please provide a title.")
            return None
        else:
            return ""

    return title


def get_task_description(prompt: str) -> str:
    """Get task description from user input.

    Args:
        prompt: Prompt message to display

    Returns:
        Description string (may be empty)
    """
    description = input(prompt).strip()
    return description
