"""Menu and handler functions for the console interface."""

from src.services.task_manager import TaskManager
from src.cli.display import (
    display_tasks, display_success, display_error,
    display_empty_list_message, pause
)
from src.cli.input_handler import (
    get_integer_input, get_task_id, get_task_title,
    get_task_description
)


def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Todo Application ===\n")
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark task as complete/incomplete")
    print("6. Exit\n")


def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        Valid menu choice (1-6), or 0 if invalid
    """
    choice = get_integer_input("Select an option (1-6): ", 1, 6)
    return choice if choice is not None else 0


def add_task_handler(task_manager: TaskManager) -> None:
    """Handle adding a new task.

    Args:
        task_manager: TaskManager instance
    """
    print("\n=== Add New Task ===\n")

    # Get title
    title = get_task_title("Enter task title: ", required=True)
    if title is None:
        pause()
        return

    # Get description
    description = get_task_description(
        "Enter task description (optional, press Enter to skip): "
    )

    # Add task
    try:
        task = task_manager.add_task(title, description)
        display_success(f"Task added successfully! (ID: {task.id})")
    except ValueError as e:
        display_error(str(e))

    pause()


def view_tasks_handler(task_manager: TaskManager) -> None:
    """Handle viewing all tasks.

    Args:
        task_manager: TaskManager instance
    """
    tasks = task_manager.get_all_tasks()
    display_tasks(tasks)
    pause()


def update_task_handler(task_manager: TaskManager) -> None:
    """Handle updating an existing task.

    Args:
        task_manager: TaskManager instance
    """
    print("\n=== Update Task ===\n")

    # Get task ID
    task_id = get_task_id("Enter task ID: ", task_manager)
    if task_id is None:
        pause()
        return

    # Get current task
    task = task_manager.get_task_by_id(task_id)

    # Get new title
    print(f"Current title: {task.title}")
    new_title = input("Enter new title (or press Enter to keep current): ").strip()

    # Get new description
    print(f"Current description: {task.description if task.description else ''}")
    new_description = input(
        "Enter new description (or press Enter to keep current): "
    ).strip()

    # Check if any changes
    if not new_title and not new_description:
        print("\nNo changes made.")
        pause()
        return

    # Update task
    try:
        title_to_update = new_title if new_title else None
        desc_to_update = new_description if new_description or new_description == "" else None

        if task_manager.update_task(task_id, title_to_update, desc_to_update):
            display_success("Task updated successfully!")
        else:
            display_error(f"Task with ID {task_id} not found")
    except ValueError as e:
        display_error(str(e))

    pause()


def delete_task_handler(task_manager: TaskManager) -> None:
    """Handle deleting a task.

    Args:
        task_manager: TaskManager instance
    """
    print("\n=== Delete Task ===\n")

    # Get task ID
    task_id = get_task_id("Enter task ID to delete: ", task_manager)
    if task_id is None:
        pause()
        return

    # Delete task
    if task_manager.delete_task(task_id):
        display_success("Task deleted successfully!")
    else:
        display_error(f"Task with ID {task_id} not found")

    pause()


def toggle_status_handler(task_manager: TaskManager) -> None:
    """Handle toggling task completion status.

    Args:
        task_manager: TaskManager instance
    """
    print("\n=== Toggle Task Status ===\n")

    # Get task ID
    task_id = get_task_id("Enter task ID: ", task_manager)
    if task_id is None:
        pause()
        return

    # Toggle status
    if task_manager.toggle_task_status(task_id):
        task = task_manager.get_task_by_id(task_id)
        status_text = "complete" if task.completed else "incomplete"
        display_success(f"Task marked as {status_text}!")
    else:
        display_error(f"Task with ID {task_id} not found")

    pause()


def run_app(task_manager: TaskManager) -> None:
    """Run the main application loop.

    Args:
        task_manager: TaskManager instance
    """
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == 0:
            # Invalid input, loop will re-display menu
            pause()
            continue
        elif choice == 1:
            add_task_handler(task_manager)
        elif choice == 2:
            view_tasks_handler(task_manager)
        elif choice == 3:
            update_task_handler(task_manager)
        elif choice == 4:
            delete_task_handler(task_manager)
        elif choice == 5:
            toggle_status_handler(task_manager)
        elif choice == 6:
            print("\nGoodbye! All tasks have been cleared.\n")
            break
