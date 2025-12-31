# Data Model: Todo Console Application (Phase I)

**Feature**: Todo Console Application
**Created**: 2025-12-31
**Status**: Approved

## Overview

This document defines the data entities and their relationships for the Todo Console Application. The data model is intentionally simple, using in-memory Python data structures to store task information during runtime.

## Entities

### Task

**Purpose**: Represents a single todo item with title, description, and completion status.

**Attributes**:

| Attribute | Type | Required | Default | Validation | Description |
|-----------|------|----------|---------|------------|-------------|
| `id` | int | Yes | Auto-generated | > 0, unique, sequential | Unique identifier assigned on creation, starts at 1 |
| `title` | str | Yes | None | Non-empty after trim | Short summary of the task |
| `description` | str | No | "" (empty string) | None | Additional details about the task |
| `completed` | bool | Yes | False | None | Task completion status |

**Validation Rules**:

- **title**:
  - Must not be None
  - Must not be empty string after `strip()`
  - Minimum length: 1 character (after trimming)
  - Maximum length: No hard limit (practical limit ~200 chars for readability)
  - Allowed characters: Any Unicode text

- **description**:
  - Can be None (converted to empty string)
  - Can be empty string
  - Trimmed of leading/trailing whitespace
  - Maximum length: No hard limit (practical limit ~1000 chars for readability)
  - Allowed characters: Any Unicode text

- **id**:
  - Automatically generated, never provided by user
  - Sequential: starts at 1, increments by 1
  - Never reused within a session (even after task deletion)
  - Always positive integer

- **completed**:
  - Boolean value only (True/False)
  - Defaults to False on creation
  - Togglable via status toggle operation

**Behavior**:

- **Immutable ID**: Once assigned, a task's ID never changes
- **Mutable Fields**: title, description, and completed can all be updated
- **Status Toggle**: `completed` flips between True and False
- **Display Format**: Task provides status icon based on `completed` value
  - True → "[X]" (complete)
  - False → "[ ]" (incomplete)

**Example Instances**:

```python
# New task (just created)
Task(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False)

# Updated task
Task(id=1, title="Buy groceries and fruit", description="Milk, eggs, bread, apples", completed=False)

# Completed task
Task(id=1, title="Buy groceries and fruit", description="Milk, eggs, bread, apples", completed=True)
```

### TaskManager (State Container)

**Purpose**: Manages the collection of tasks and provides CRUD operations.

**State**:

| Attribute | Type | Description |
|-----------|------|-------------|
| `tasks` | List[Task] | In-memory list of all active tasks |
| `next_id` | int | Counter tracking the next available task ID |

**Invariants**:

- `tasks` list may contain gaps in IDs (after deletions)
- `next_id` is always greater than any existing task ID
- `next_id` starts at 1 and only increments (never decrements)
- All task IDs in `tasks` list are unique
- `tasks` list ordered by insertion (not by ID)

**Operations**: See plan.md for method signatures

## Relationships

**No relationships** - This is a simple single-entity model. Tasks are independent of each other with no parent-child, association, or reference relationships.

## Storage Strategy

### In-Memory Storage

- **Primary Store**: Python `list` containing Task objects
- **Lookup**: Linear search by ID (acceptable for 1-100 tasks)
- **Persistence**: None - all data lost when application exits
- **Thread Safety**: Not required (single-threaded console application)

### ID Generation Strategy

**Sequential Counter Approach**:

1. Initialize `next_id` to 1 on application startup
2. When creating a task:
   - Assign current `next_id` value to new task
   - Increment `next_id` by 1
3. Never decrement `next_id` (even after deletions)
4. IDs never reused within a session

**Example Sequence**:

```
Initial state: tasks=[], next_id=1

Add task "A": tasks=[Task(1, "A", "", False)], next_id=2
Add task "B": tasks=[Task(1, "A", ...), Task(2, "B", ...)], next_id=3
Delete task 1: tasks=[Task(2, "B", ...)], next_id=3 (unchanged)
Add task "C": tasks=[Task(2, "B", ...), Task(3, "C", ...)], next_id=4
```

**Rationale**:
- Simple to implement (no complex ID tracking)
- No collisions possible (IDs always unique)
- Maintains audit trail (gaps indicate deletions)
- No performance concerns for small datasets

### Alternative Approaches Considered

| Approach | Pros | Cons | Decision |
|----------|------|------|----------|
| **Dictionary (ID → Task)** | Fast O(1) lookup by ID | More complex, overkill for scope | Rejected: unnecessary complexity |
| **Database** | Persistent, scalable | Violates constitution | Rejected: prohibited |
| **Reuse IDs (fill gaps)** | No gaps in ID sequence | Complex tracking, confusing to users | Rejected: violates spec |
| **UUID** | Globally unique | Overkill, hard to type/remember | Rejected: sequential IDs simpler |

## Data Lifecycle

### Task Creation

```
User Input → Validation → TaskManager.add_task() →
  Generate ID → Create Task object → Add to list → Return Task
```

**Validation**: Title must be non-empty (after trim)
**Side Effects**: Increments `next_id`, adds to `tasks` list
**Returns**: Newly created Task object

### Task Retrieval

```
Task ID → TaskManager.get_task_by_id() →
  Linear search in tasks list → Return Task or None
```

**Validation**: ID must exist in current task list
**Side Effects**: None (read-only)
**Returns**: Task object if found, None otherwise

### Task Update

```
Task ID + New Values → Validation → TaskManager.update_task() →
  Find task → Update fields → Return success status
```

**Validation**:
- ID must exist
- If new title provided, must be non-empty (after trim)
**Side Effects**: Modifies task object in place
**Returns**: Boolean (success/failure)

### Task Deletion

```
Task ID → TaskManager.delete_task() →
  Find task → Remove from list → Return success status
```

**Validation**: ID must exist
**Side Effects**: Removes task from `tasks` list (does NOT decrement `next_id`)
**Returns**: Boolean (success/failure)

### Status Toggle

```
Task ID → TaskManager.toggle_task_status() →
  Find task → Flip completed boolean → Return success status
```

**Validation**: ID must exist
**Side Effects**: Modifies `task.completed` in place
**Returns**: Boolean (success/failure)

## Edge Cases & Constraints

### Empty Task List

**Scenario**: No tasks exist (startup or all deleted)
**Behavior**:
- `get_all_tasks()` returns empty list
- View operation displays friendly message
- Update/delete/toggle operations should check for empty list before prompting for ID

### Maximum Tasks

**Limit**: None enforced (Python list can grow dynamically)
**Practical Limit**: ~100 tasks per session (design target)
**Performance**: Operations remain O(n) where n = task count
**Mitigation**: Acceptable for target scale; no optimization needed

### ID Gaps

**Scenario**: Tasks with IDs 1, 3, 5 exist (2 and 4 deleted)
**Behavior**:
- Valid state - gaps are expected
- `next_id` continues from highest assigned (6 in this example)
- Display still works correctly (shows existing tasks only)
- No issues with lookups (search for exact ID match)

### Long Text Input

**Scenario**: User enters 1000+ character title or description
**Behavior**:
- Accept input (no hard rejection)
- Store full text in memory
- Display may truncate for readability (first 100 chars + "...")
- No data loss (full text retrievable if needed)

### Special Characters & Unicode

**Scenario**: User enters emojis, accented characters, or symbols
**Behavior**:
- Accept all Unicode characters
- Store as-is (Python 3 handles Unicode natively)
- Display depends on terminal encoding support
- If terminal doesn't support character, may show placeholder (terminal issue, not app)

### Concurrent Modifications

**Not Applicable**: Single-threaded console application, one operation at a time. No concurrency concerns.

## Data Integrity

### Guarantees

1. **Unique IDs**: No two tasks ever have the same ID within a session
2. **Non-Null Title**: Every task has a non-empty title at all times
3. **Valid Status**: `completed` is always True or False (never None)
4. **Consistent State**: Operations are atomic (complete or fail, no partial updates)

### Validation Enforcement

- **Creation**: Validate title non-empty before creating Task object
- **Update**: Validate new title non-empty before applying update
- **Lookup**: Check task exists before performing operation
- **Type Safety**: Python type hints encourage correct types (runtime checking optional)

### Error Scenarios

| Scenario | Detection | Handling |
|----------|-----------|----------|
| Empty title on create | Validation in input handler | Reject, display error, re-prompt |
| Empty title on update | Validation in input handler | Reject, display error, re-prompt |
| Invalid ID (non-numeric) | Validation in input handler | Reject, display error, re-prompt |
| Non-existent ID | Lookup returns None | Display "not found" error, return to menu |
| Type mismatch (e.g., string for ID) | Python exception | Catch, display error, re-prompt |

## Future Extensions (Out of Scope)

Potential enhancements for future phases:

- **Priority**: Add integer priority field (1-5)
- **Due Date**: Add datetime field for deadlines
- **Tags**: Add list of string tags for categorization
- **Category**: Add category enum or string
- **Created/Modified Timestamps**: Add datetime fields for audit
- **User Association**: Add user_id for multi-user support
- **Relationships**: Parent/child tasks, dependencies
- **Attachments**: References to files or links

**Phase I Decision**: Keep model minimal. Focus on core functionality with simple data structure.

## Diagram

```
┌─────────────────────────────────────┐
│            Task                     │
├─────────────────────────────────────┤
│ + id: int                          │
│ + title: str                        │
│ + description: str                  │
│ + completed: bool                   │
├─────────────────────────────────────┤
│ + toggle_status(): void            │
│ + get_status_icon(): str           │
│ + __str__(): str                   │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│         TaskManager                 │
├─────────────────────────────────────┤
│ - tasks: List[Task]                │
│ - next_id: int                     │
├─────────────────────────────────────┤
│ + add_task(title, desc): Task      │
│ + get_all_tasks(): List[Task]      │
│ + get_task_by_id(id): Task | None  │
│ + update_task(id, ...): bool       │
│ + delete_task(id): bool            │
│ + toggle_task_status(id): bool     │
│ + get_task_count(): dict           │
└─────────────────────────────────────┘
        │
        │ manages collection of
        ▼
      Task (0..*)
```

## Summary

This data model provides a simple, effective structure for Phase I task management:

- **Single Entity**: Task with 4 attributes
- **In-Memory Storage**: Python list for simplicity
- **Sequential IDs**: Simple counter-based generation
- **No Relationships**: Flat structure, independent tasks
- **Validation**: Title required, IDs auto-generated
- **Constraints**: Constitution-aligned (no persistence, simple design)

The model intentionally avoids complexity, focusing on core requirements while maintaining clean separation between data structure and business logic.
