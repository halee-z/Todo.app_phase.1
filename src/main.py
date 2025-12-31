"""Main entry point for the Todo Console Application."""

from src.services.task_manager import TaskManager
from src.cli.menu import run_app


def main() -> None:
    """Initialize and run the Todo application."""
    try:
        print("\nWelcome to Todo App!\n")

        # Initialize TaskManager
        task_manager = TaskManager()

        # Run main application loop
        run_app(task_manager)

    except KeyboardInterrupt:
        print("\n\nApplication interrupted. Goodbye!\n")
    except Exception as e:
        print(f"\n\nAn unexpected error occurred: {e}")
        print("The application will now exit.\n")


if __name__ == "__main__":
    main()
