# Todo.App - Phase I: In-Memory Python Console Application

A simple, console-based todo application for managing daily tasks. Built following Spec-Driven Development methodology with clean code principles.

## Features

- ✅ **Add tasks** with titles and optional descriptions
- ✅ **View all tasks** with completion status indicators
- ✅ **Update task** titles and descriptions
- ✅ **Delete tasks** you no longer need
- ✅ **Mark tasks** as complete or incomplete
- ✅ **Error handling** for invalid inputs - never crashes!

## Requirements

- **Python 3.13+** (required)
- **UV** (recommended for package management)
- No external dependencies - uses Python standard library only

## Installation

### Option 1: Using UV (Recommended)

1. **Install UV** (if not already installed):
   ```bash
   # On macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # On Windows
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd todo.App
   ```

3. **Sync project** (UV will automatically create virtual environment and install dependencies):
   ```bash
   uv sync
   ```

### Option 2: Manual Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd todo.App
   ```

2. **Verify Python version**:
   ```bash
   python --version
   # Should show Python 3.13.x or higher
   ```

3. **Create virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the Application

### With UV (Recommended)

```bash
# Run directly using UV
uv run todo

# Or use the module
uv run python src/main.py
```

### Without UV

From the project root directory:

```bash
python src/main.py
```

Or run as a module:

```bash
python -m src.main
```

## Usage

The application presents a simple menu interface:

```
=== Todo Application ===

1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark task as complete/incomplete
6. Exit

Select an option (1-6): _
```

### Quick Start Example

1. **Add a task**: Select option `1`, enter "Buy groceries", optionally add description
2. **View tasks**: Select option `2` to see all tasks with their status
3. **Mark complete**: Select option `5`, enter the task ID
4. **Exit**: Select option `6` when done

## Important Notes

### In-Memory Only

⚠️ **All tasks are stored in memory only**. When you exit the application, all tasks are lost. This is intentional for Phase I - perfect for quick, temporary task lists.

### Data Persistence

Phase I does not support:
- Saving tasks to files
- Database storage
- Backup or recovery

Your tasks exist only while the application is running!

## Project Structure

```
todo.App/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task data model
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_manager.py  # Business logic
│   └── cli/
│       ├── __init__.py
│       ├── menu.py          # Menu and handlers
│       ├── input_handler.py # Input validation
│       └── display.py       # Output formatting
├── tests/
│   └── manual_test_cases.md # Manual test scenarios
├── specs/                   # Specification documents
├── pyproject.toml          # Project configuration
└── README.md               # This file
```

## Architecture

The application follows a clean 3-layer architecture:

1. **Models Layer** (`src/models/`): Data structures (Task)
2. **Services Layer** (`src/services/`): Business logic (TaskManager)
3. **CLI Layer** (`src/cli/`): User interface (menu, input, display)

## Development

### Code Quality Standards

- Follows PEP 8 style guidelines
- Clean code principles (SRP, DRY, descriptive names)
- Functions < 20 lines
- Comprehensive error handling
- Self-documenting code with docstrings

### Constitution Compliance

This project follows the **Todo.App Phase I Constitution** (`.specify/memory/constitution.md`):

- ✅ Python Console Architecture only
- ✅ In-memory storage (no persistence)
- ✅ AI-generated code (Claude Code)
- ✅ Spec-Driven Development workflow
- ✅ Clean code principles
- ✅ Exactly five core features
- ✅ Proper error handling

### Documentation

- **Specification**: `specs/001-todo-console-app/spec.md`
- **Implementation Plan**: `specs/001-todo-console-app/plan.md`
- **Data Model**: `specs/001-todo-console-app/data-model.md`
- **User Guide**: `specs/001-todo-console-app/quickstart.md`
- **Tasks**: `specs/001-todo-console-app/tasks.md`

## Testing

Phase I uses manual testing. See `tests/manual_test_cases.md` for comprehensive test scenarios.

### Quick Validation

1. **Add 2-3 tasks** with different titles and descriptions
2. **View tasks** - confirm all appear correctly
3. **Mark one complete** - verify status changes to [X]
4. **Update a task** - change title or description
5. **Delete a task** - confirm removal
6. **Test error handling** - try invalid inputs (empty title, non-numeric ID, etc.)

All operations should work smoothly without crashes.

## Troubleshooting

### "Python not found"

Install Python 3.13+ from [python.org](https://www.python.org/downloads/)

### "No module named 'src'"

Make sure you're in the project root directory (`todo.App/`) when running the command.

### Import errors

Verify all `__init__.py` files exist in `src/` and subdirectories.

### Application crashes

This shouldn't happen! If it does, please report the issue with details about what you were doing.

## Future Phases

Phase I establishes the foundation. Future phases may include:

- 📂 Data persistence (files, database)
- 🏷️ Advanced features (priorities, due dates, tags)
- 🔍 Search and filtering
- 🌐 Web interface
- 👥 Multi-user support
- 📱 Mobile apps

## Contributing

This project follows Spec-Driven Development:

1. All changes must start with a specification
2. Specifications are reviewed and approved
3. Implementation plan created
4. Tasks broken down
5. Code generated following the plan

See `.specify/` directory for SDD workflow and templates.

## License

[License information]

## Contact

[Contact information]

---

**Version**: 1.0.0
**Phase**: I (In-Memory Console Application)
**Status**: Production Ready
**Last Updated**: 2025-12-31
