"""Display functions for console output."""

from typing import List, Dict
from src.models.task import Task


def display_tasks(tasks: List[Task]) -> None:
    """Display all tasks in formatted output.

    Args:
        tasks: List of Task objects to display
    """
    print("\n=== Your Tasks ===\n")

    if not tasks:
        display_empty_list_message()
        return

    for task in tasks:
        print(f"{task}")
        if task.description:
            print(f"    Description: {task.description}")
        else:
            print("    Description:")
        print()

    # Display summary
    counts = {
        'total': len(tasks),
        'complete': sum(1 for t in tasks if t.completed),
        'incomplete': sum(1 for t in tasks if not t.completed)
    }
    display_task_summary(counts)


def display_success(message: str) -> None:
    """Display a success message.

    Args:
        message: Success message to display
    """
    print(f"\n✓ {message}\n")


def display_error(message: str) -> None:
    """Display an error message.

    Args:
        message: Error message to display
    """
    print(f"\n✗ Error: {message}\n")


def display_empty_list_message() -> None:
    """Display message when task list is empty."""
    print("No tasks found. Add your first task to get started!\n")


def display_task_summary(counts: Dict[str, int]) -> None:
    """Display task count summary.

    Args:
        counts: Dictionary with 'total', 'complete', and 'incomplete' counts
    """
    print(f"Total: {counts['total']} tasks "
          f"({counts['complete']} complete, {counts['incomplete']} incomplete)\n")


def pause() -> None:
    """Wait for user to press Enter to continue."""
    input("Press Enter to continue...")
