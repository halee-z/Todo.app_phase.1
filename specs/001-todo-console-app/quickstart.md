# Quickstart Guide: Todo Console Application (Phase I)

**Version**: 1.0.0
**Last Updated**: 2025-12-31
**Audience**: End users

## What is This?

A simple, easy-to-use console application for managing your daily tasks. Add tasks, view your list, mark items complete, update details, or delete tasks you no longer need. All from your command line!

**Key Features**:
- ✅ Add tasks with titles and descriptions
- ✅ View all your tasks at a glance
- ✅ Update task details anytime
- ✅ Mark tasks complete when finished
- ✅ Delete tasks you no longer need
- ✅ Simple menu-driven interface

**Important**: All tasks are stored in memory only. When you close the app, your tasks are lost. This is a Phase I limitation - perfect for quick, temporary task lists!

## Prerequisites

**Required**:
- Python 3.13 or higher installed on your computer
- A terminal/command prompt application

**Check Your Python Version**:
```bash
python --version
```

If you see `Python 3.13.x` or higher, you're ready! If not, download Python from [python.org](https://www.python.org/downloads/).

## Installation

**No installation required!** Just clone or download the repository:

```bash
# Clone the repository
git clone <repository-url>
cd todo.App

# That's it! You're ready to run.
```

## Running the Application

### Quick Start

```bash
# From the project root directory
python src/main.py
```

You'll see the main menu:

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

### Alternative Method

```bash
# Run as a module
python -m src.main
```

Both methods work identically.

## Basic Usage

### Adding Your First Task

1. Select option **1** from the main menu
2. Enter a title when prompted (e.g., "Buy groceries")
3. Enter a description (optional - press Enter to skip)
4. See confirmation: `✓ Task added successfully! (ID: 1)`
5. Press Enter to return to menu

**Example**:
```
Select an option (1-6): 1

=== Add New Task ===

Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

✓ Task added successfully! (ID: 1)

Press Enter to continue...
```

### Viewing Your Tasks

1. Select option **2** from the main menu
2. See all your tasks with IDs, titles, descriptions, and status
3. Notice the status icons: `[ ]` = incomplete, `[X]` = complete
4. Press Enter to return to menu

**Example**:
```
Select an option (1-6): 2

=== Your Tasks ===

[1] [ ] Buy groceries
    Description: Milk, eggs, bread

[2] [X] Call dentist
    Description: Schedule annual checkup

[3] [ ] Write project report
    Description:

Total: 3 tasks (1 complete, 2 incomplete)

Press Enter to continue...
```

**Empty List**:
```
=== Your Tasks ===

No tasks found. Add your first task to get started!

Press Enter to continue...
```

### Marking a Task Complete

1. Select option **5** from the main menu
2. Enter the task ID (the number in brackets)
3. See confirmation with new status
4. The status toggles: incomplete → complete or complete → incomplete

**Example**:
```
Select an option (1-6): 5

=== Toggle Task Status ===

Enter task ID: 1

✓ Task marked as complete!

Press Enter to continue...
```

### Updating a Task

1. Select option **3** from the main menu
2. Enter the task ID you want to update
3. See the current title
4. Enter a new title (or press Enter to keep current)
5. See the current description
6. Enter a new description (or press Enter to keep current)
7. See confirmation

**Example**:
```
Select an option (1-6): 3

=== Update Task ===

Enter task ID: 1
Current title: Buy groceries
Enter new title (or press Enter to keep current): Buy groceries and fruit
Current description: Milk, eggs, bread
Enter new description (or press Enter to keep current): Milk, eggs, bread, apples

✓ Task updated successfully!

Press Enter to continue...
```

**Partial Update** (only change description):
```
Enter task ID: 1
Current title: Buy groceries
Enter new title (or press Enter to keep current): [press Enter]
Current description: Milk, eggs, bread
Enter new description (or press Enter to keep current): Milk, eggs, bread, cheese

✓ Task updated successfully!
```

### Deleting a Task

1. Select option **4** from the main menu
2. Enter the task ID you want to delete
3. See confirmation
4. The task is permanently removed

**Example**:
```
Select an option (1-6): 4

=== Delete Task ===

Enter task ID to delete: 2

✓ Task deleted successfully!

Press Enter to continue...
```

**Note**: Deleted task IDs are never reused. If you delete task 2, the next new task will not get ID 2 - it will get the next available ID in sequence.

### Exiting the Application

1. Select option **6** from the main menu
2. See goodbye message
3. Application closes

**Example**:
```
Select an option (1-6): 6

Goodbye! All tasks have been cleared.
```

**Remember**: All tasks are lost when you exit!

## Common Workflows

### Quick Task Capture Session

Perfect for brainstorming or morning planning:

```
1. Run the app
2. Add several tasks quickly (option 1)
   - Just enter titles, skip descriptions
3. View your list (option 2)
4. Work through tasks, marking complete as you go (option 5)
5. Exit when done
```

### Detailed Task Management

For longer sessions with detailed task tracking:

```
1. Run the app
2. Add tasks with full descriptions (option 1)
3. Periodically view your list (option 2)
4. Update tasks as requirements change (option 3)
5. Mark complete or delete as needed (options 5 & 4)
6. Exit when done
```

### Review and Clean Up

For reviewing and organizing your task list:

```
1. View all tasks (option 2)
2. Delete completed or irrelevant tasks (option 4)
3. Update outdated task details (option 3)
4. Mark recently finished items complete (option 5)
5. View final cleaned list (option 2)
```

## Error Handling & Troubleshooting

### Common Errors and Solutions

#### "Task title cannot be empty"

**Cause**: You pressed Enter without typing a title when adding or updating a task.

**Solution**: Type at least one character for the title. Description is optional, but title is required.

#### "Please enter a valid numeric ID"

**Cause**: You entered text (like "abc") when the app expected a number.

**Solution**: Enter just the number from the brackets in your task list (e.g., "1", "2", "3").

#### "Task with ID [X] not found"

**Cause**: The ID you entered doesn't exist. Either you mistyped it, or that task was previously deleted.

**Solution**: View your task list (option 2) to see valid IDs, then try again with a correct ID.

#### "Invalid option. Please select a number from 1-6"

**Cause**: You entered something other than 1, 2, 3, 4, 5, or 6 at the main menu.

**Solution**: Enter a single digit between 1 and 6.

### The App Won't Start

**Problem**: `python src/main.py` shows an error

**Solutions**:
- **"No module named 'src'"**: Make sure you're in the `todo.App` directory (not inside `src/`)
- **"Python not found"**: Install Python 3.13+ or check your PATH
- **"Permission denied"**: On Unix/Linux, try `chmod +x src/main.py` then `./src/main.py`

### Strange Characters in Output

**Problem**: Task titles or descriptions show boxes, question marks, or weird symbols

**Cause**: Your terminal doesn't support Unicode/special characters

**Solutions**:
- Use standard ASCII characters (letters, numbers, common punctuation)
- On Windows: Use Windows Terminal or PowerShell 7+ (better Unicode support)
- On macOS/Linux: Modern terminals support Unicode by default

### App Crashed

**Problem**: Application exits unexpectedly with an error message

**What to Do**:
1. Note what you were doing when it crashed
2. Try to reproduce the issue
3. If it happens repeatedly, it's a bug - report it
4. Restart the app and continue (your tasks are lost anyway in Phase I)

**Note**: The app is designed to never crash on normal input. If you find a way to crash it, that's a bug!

## Tips & Best Practices

### Effective Task Titles

✅ **Good titles**:
- "Buy groceries for dinner party"
- "Email project proposal to Sarah"
- "Review Q4 financial report"
- "Fix bug in payment processing"

❌ **Poor titles**:
- "Do stuff" (too vague)
- "Task" (meaningless)
- "!!!" (empty, just symbols)
- "" (empty - won't be accepted)

### When to Use Descriptions

**Use descriptions for**:
- Lists (e.g., shopping items, subtasks)
- Context (e.g., "Due Friday", "Depends on John's approval")
- Details (e.g., "Bug #1234 - users can't log in on mobile")
- References (e.g., "See email from yesterday", "Follow-up from meeting")

**Skip descriptions for**:
- Self-explanatory tasks (e.g., "Take out trash")
- Very quick items (e.g., "Buy milk")
- When you're in a hurry (add them later via update!)

### Managing Task Limits

Since Phase I is in-memory only:

**Do**:
- Keep sessions short (1-2 hours)
- Focus on 5-20 active tasks at a time
- Delete completed tasks you don't need to see
- Use this for daily/weekly planning, not long-term storage

**Don't**:
- Try to manage 100+ tasks (hard to navigate, easy to lose data)
- Store critical information (it's lost on exit!)
- Expect tasks to persist between sessions

### Keyboard Shortcuts

(None specific to the app, but terminal shortcuts work):

- **Ctrl+C**: Force quit (emergency only - tasks lost!)
- **Ctrl+L** or `clear`: Clear terminal screen (cosmetic)
- **Up/Down arrows**: Recall previous inputs (terminal feature)
- **Tab**: No autocomplete (simple text input)

## Limitations (Phase I)

This is Phase I, which means:

**❌ No Persistence**
- Tasks are lost when you exit
- No save or load functionality
- No file or database storage

**❌ No Advanced Features**
- No priorities, due dates, or tags
- No search or filter functionality
- No categories or sorting
- No task notes or attachments

**❌ No Multi-User**
- Single user only
- No authentication or accounts
- No sharing or collaboration

**❌ No Undo/Redo**
- Deletions are permanent (for the session)
- No command history
- No reverting changes

**These are intentional limitations!** Phase I focuses on core functionality and clean code. Future phases will add more features.

## What's Next?

Enjoying the app? Future phases may include:

- 📂 **Persistence**: Save tasks to a file or database
- 🏷️ **Advanced Features**: Priorities, due dates, tags, categories
- 🔍 **Search & Filter**: Find tasks quickly
- 🌐 **Web Interface**: Access via browser
- 👥 **Multi-User**: Share tasks with others
- 📱 **Mobile Apps**: iOS and Android versions

**For Phase I**: Focus on learning the workflow and giving feedback on the core experience!

## Frequently Asked Questions

### Can I save my tasks?

**No, not in Phase I.** All tasks are lost when you exit. This is intentional - it keeps the codebase simple while we perfect the core features.

### What happens if I enter a really long title?

The app accepts it, but viewing might truncate display for readability. The full text is still stored and can be viewed with the update feature.

### Can I have more than 100 tasks?

Technically yes, but it's not recommended. The app is designed for 1-100 tasks. More than that becomes hard to navigate and you risk losing a lot of work if the app crashes.

### Why do task IDs have gaps?

When you delete task 2 out of tasks 1, 2, 3, you're left with tasks 1 and 3. The next new task gets ID 4 (not 2). This is intentional - IDs are never reused to avoid confusion.

### Can I change a task's ID?

No. IDs are permanent and automatically assigned. They serve as unique identifiers for the task's entire lifetime.

### What if I make a typo?

Use the update feature (option 3) to fix it! You can update the title, description, or both.

### Can I have subtasks or task dependencies?

Not in Phase I. Each task is independent. You can use descriptions to note dependencies (e.g., "Depends on task 5 completion").

### Does this work on Windows/Mac/Linux?

Yes! It's cross-platform. As long as you have Python 3.13+, it works on any OS.

## Getting Help

**Within the App**:
- Menu options are self-explanatory
- Error messages tell you what went wrong
- Prompts indicate what input is expected

**Outside the App**:
- Refer to this quickstart guide
- Check the README.md for technical details
- Review the specification (specs/001-todo-console-app/spec.md) for complete feature documentation

## Appendix: Example Session

Here's a complete example session from start to finish:

```
$ python src/main.py

Welcome to Todo App!

=== Todo Application ===

1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark task as complete/incomplete
6. Exit

Select an option (1-6): 1

=== Add New Task ===

Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

✓ Task added successfully! (ID: 1)

Press Enter to continue... [Enter]

=== Todo Application ===

1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark task as complete/incomplete
6. Exit

Select an option (1-6): 1

=== Add New Task ===

Enter task title: Call dentist
Enter task description (optional, press Enter to skip): Schedule annual checkup

✓ Task added successfully! (ID: 2)

Press Enter to continue... [Enter]

Select an option (1-6): 2

=== Your Tasks ===

[1] [ ] Buy groceries
    Description: Milk, eggs, bread

[2] [ ] Call dentist
    Description: Schedule annual checkup

Total: 2 tasks (0 complete, 2 incomplete)

Press Enter to continue... [Enter]

Select an option (1-6): 5

=== Toggle Task Status ===

Enter task ID: 1

✓ Task marked as complete!

Press Enter to continue... [Enter]

Select an option (1-6): 2

=== Your Tasks ===

[1] [X] Buy groceries
    Description: Milk, eggs, bread

[2] [ ] Call dentist
    Description: Schedule annual checkup

Total: 2 tasks (1 complete, 1 incomplete)

Press Enter to continue... [Enter]

Select an option (1-6): 6

Goodbye! All tasks have been cleared.

$
```

**That's it!** You now know everything you need to effectively use the Todo Console Application. Enjoy organizing your tasks!
