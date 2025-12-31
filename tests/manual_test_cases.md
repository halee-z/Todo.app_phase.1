# Manual Test Cases: Todo Console Application

**Purpose**: Validate all functionality and error handling
**Version**: 1.0.0
**Last Updated**: 2025-12-31

## Test Environment Setup

1. Python 3.13+ installed
2. Application runs from project root: `python src/main.py`
3. Fresh start (no prior data in memory)

## Test Suite 1: Basic Functionality

### TC-001: Application Startup

**Steps**:
1. Run `python src/main.py`

**Expected**:
- Welcome message displays
- Main menu shows with options 1-6
- No errors

**Status**: ⬜ Pass ⬜ Fail

---

### TC-002: Add Task with Title and Description

**Steps**:
1. Select option 1 (Add task)
2. Enter title: "Buy groceries"
3. Enter description: "Milk, eggs, bread"

**Expected**:
- Success message: "✓ Task added successfully! (ID: 1)"
- Pause prompt appears
- Return to main menu

**Status**: ⬜ Pass ⬜ Fail

---

### TC-003: Add Task with Title Only

**Steps**:
1. Select option 1
2. Enter title: "Call dentist"
3. Press Enter (skip description)

**Expected**:
- Success message with ID: 2
- No error about missing description

**Status**: ⬜ Pass ⬜ Fail

---

### TC-004: View Tasks

**Steps**:
1. Add 2-3 tasks (use TC-002, TC-003)
2. Select option 2 (View tasks)

**Expected**:
- Header: "=== Your Tasks ==="
- All tasks listed with format: `[ID] [ ] Title`
- Descriptions indented
- Summary line: "Total: X tasks (Y complete, Z incomplete)"

**Status**: ⬜ Pass ⬜ Fail

---

### TC-005: View Empty Task List

**Steps**:
1. Fresh start (no tasks added)
2. Select option 2

**Expected**:
- Message: "No tasks found. Add your first task to get started!"

**Status**: ⬜ Pass ⬜ Fail

---

### TC-006: Mark Task Complete

**Steps**:
1. Add a task (ID: 1)
2. Select option 5 (Mark complete/incomplete)
3. Enter task ID: 1

**Expected**:
- Success: "✓ Task marked as complete!"
- View tasks shows `[1] [X] ...` (X indicates complete)

**Status**: ⬜ Pass ⬜ Fail

---

### TC-007: Toggle Task Status (Complete → Incomplete)

**Steps**:
1. Mark a task complete (TC-006)
2. Select option 5 again
3. Enter same task ID

**Expected**:
- Success: "✓ Task marked as incomplete!"
- View tasks shows `[1] [ ] ...` (empty box)

**Status**: ⬜ Pass ⬜ Fail

---

### TC-008: Update Task Title

**Steps**:
1. Add task with title "Original Title"
2. Select option 3 (Update task)
3. Enter task ID
4. Enter new title: "Updated Title"
5. Press Enter (keep description)

**Expected**:
- Current title displayed before prompt
- Success: "✓ Task updated successfully!"
- View shows new title

**Status**: ⬜ Pass ⬜ Fail

---

### TC-009: Update Task Description Only

**Steps**:
1. Add task
2. Select option 3
3. Enter task ID
4. Press Enter (keep title)
5. Enter new description: "New description here"

**Expected**:
- Title unchanged
- Description updated
- Success message

**Status**: ⬜ Pass ⬜ Fail

---

### TC-010: Update Both Title and Description

**Steps**:
1. Add task
2. Select option 3
3. Enter task ID
4. Enter new title
5. Enter new description

**Expected**:
- Both fields updated
- Success message

**Status**: ⬜ Pass ⬜ Fail

---

### TC-011: Delete Task

**Steps**:
1. Add 3 tasks (IDs: 1, 2, 3)
2. Select option 4 (Delete task)
3. Enter task ID: 2

**Expected**:
- Success: "✓ Task deleted successfully!"
- View tasks shows only IDs 1 and 3
- Task 2 gone

**Status**: ⬜ Pass ⬜ Fail

---

### TC-012: Exit Application

**Steps**:
1. Select option 6 (Exit)

**Expected**:
- Message: "Goodbye! All tasks have been cleared."
- Application terminates cleanly

**Status**: ⬜ Pass ⬜ Fail

---

## Test Suite 2: Error Handling

### TC-020: Empty Task Title (Add)

**Steps**:
1. Select option 1
2. Press Enter (empty title)

**Expected**:
- Error: "✗ Error: Task title cannot be empty. Please provide a title."
- Return to menu (no crash)

**Status**: ⬜ Pass ⬜ Fail

---

### TC-021: Empty Task Title (Update)

**Steps**:
1. Add a task
2. Select option 3
3. Enter valid task ID
4. Enter empty title (just spaces or Enter)

**Expected**:
- Error: "✗ Error: Task title cannot be empty..."
- Return to menu (no crash)

**Status**: ⬜ Pass ⬜ Fail

---

### TC-022: Invalid Menu Option

**Steps**:
1. At main menu, enter: 0
2. Try again with: 7
3. Try again with: abc

**Expected**:
- Error messages for each invalid input
- Re-prompt for valid option
- No crash

**Status**: ⬜ Pass ⬜ Fail

---

### TC-023: Invalid Task ID (Non-Numeric)

**Steps**:
1. Select option 5 (Toggle)
2. Enter: abc

**Expected**:
- Error: "✗ Error: Please enter a valid numeric ID"
- Return to menu

**Status**: ⬜ Pass ⬜ Fail

---

### TC-024: Invalid Task ID (Negative)

**Steps**:
1. Select option 5
2. Enter: -1

**Expected**:
- Error: "✗ Error: Task ID must be a positive number"
- Return to menu

**Status**: ⬜ Pass ⬜ Fail

---

### TC-025: Task Not Found

**Steps**:
1. Add task with ID 1
2. Select option 3 (Update)
3. Enter task ID: 99 (non-existent)

**Expected**:
- Error: "✗ Error: Task with ID 99 not found"
- Return to menu

**Status**: ⬜ Pass ⬜ Fail

---

### TC-026: Update with No Changes

**Steps**:
1. Add task
2. Select option 3
3. Enter task ID
4. Press Enter (keep title)
5. Press Enter (keep description)

**Expected**:
- Message: "No changes made."
- Return to menu (no error)

**Status**: ⬜ Pass ⬜ Fail

---

## Test Suite 3: Edge Cases

### TC-030: Very Long Title (200+ characters)

**Steps**:
1. Add task with title: [200+ character string]

**Expected**:
- Task created successfully
- Full title stored
- Display may truncate for readability but no data loss

**Status**: ⬜ Pass ⬜ Fail

---

### TC-031: Special Characters in Title

**Steps**:
1. Add task with title: "Test !@#$%^&*() Title"
2. View tasks

**Expected**:
- Special characters accepted
- Display correctly (or terminal encoding issue noted)

**Status**: ⬜ Pass ⬜ Fail

---

### TC-032: Task ID Gaps After Deletion

**Steps**:
1. Add tasks with IDs 1, 2, 3
2. Delete task 2
3. Add new task

**Expected**:
- New task gets ID 4 (not 2)
- IDs never reused
- Tasks 1, 3, 4 exist

**Status**: ⬜ Pass ⬜ Fail

---

### TC-033: Multiple Tasks with Same Title

**Steps**:
1. Add task: "Buy milk"
2. Add another task: "Buy milk"

**Expected**:
- Both tasks created with different IDs
- Both appear in view
- Duplicates allowed

**Status**: ⬜ Pass ⬜ Fail

---

### TC-034: 100 Tasks Performance

**Steps**:
1. Add 100 tasks (can script this)
2. View all tasks
3. Toggle status on task 50
4. Update task 75
5. Delete task 25

**Expected**:
- All operations complete in <1 second
- No performance degradation
- No errors

**Status**: ⬜ Pass ⬜ Fail

---

## Test Suite 4: User Stories Validation

### TC-040: User Story 1 - Create and View

**Scenario**: User wants to capture tasks and see their list

**Steps**:
1. Launch app
2. Add task: "Buy groceries" / "Milk, eggs, bread"
3. Add task: "Call dentist" / "Schedule checkup"
4. Add task: "Write report" / (no description)
5. View tasks

**Expected**:
- All 3 tasks display
- IDs: 1, 2, 3
- All show [ ] (incomplete)
- Descriptions show correctly
- Summary: "Total: 3 tasks (0 complete, 3 incomplete)"

**Status**: ⬜ Pass ⬜ Fail

---

### TC-041: User Story 2 - Update Task

**Scenario**: User needs to modify task information

**Steps**:
1. Create task: "Call doctor"
2. Update title to: "Call dentist for appointment"
3. View tasks

**Expected**:
- Title updated successfully
- ID unchanged
- Status unchanged

**Status**: ⬜ Pass ⬜ Fail

---

### TC-042: User Story 3 - Mark Complete

**Scenario**: User wants to track progress

**Steps**:
1. Create task: "Buy groceries"
2. Mark complete
3. View tasks
4. Mark incomplete
5. View tasks

**Expected**:
- After step 3: `[1] [X] Buy groceries`
- After step 5: `[1] [ ] Buy groceries`
- Toggle works both ways

**Status**: ⬜ Pass ⬜ Fail

---

### TC-043: User Story 4 - Delete Task

**Scenario**: User wants to remove irrelevant task

**Steps**:
1. Create 3 tasks
2. Delete middle one (ID: 2)
3. View tasks

**Expected**:
- 2 tasks remain (IDs 1 and 3)
- Task 2 completely removed

**Status**: ⬜ Pass ⬜ Fail

---

### TC-044: User Story 5 - Error Handling

**Scenario**: User makes mistakes without crashing app

**Steps**:
1. Try empty title → see error, continue
2. Try invalid menu option → see error, continue
3. Try non-numeric ID → see error, continue
4. Try non-existent ID → see error, continue

**Expected**:
- All errors handled gracefully
- Clear error messages
- App continues running
- Can complete valid operations after errors

**Status**: ⬜ Pass ⬜ Fail

---

## Test Suite 5: Integration & End-to-End

### TC-050: Complete Workflow

**Scenario**: Full session from start to exit

**Steps**:
1. Start app
2. Add 5 tasks with various titles/descriptions
3. View all tasks
4. Mark 2 tasks complete
5. Update 1 task title
6. Delete 1 task
7. View final state
8. Exit

**Expected**:
- All operations successful
- Final state: 4 tasks (2 complete, 2 incomplete)
- App exits cleanly

**Status**: ⬜ Pass ⬜ Fail

---

## Success Criteria Validation

### SC-001: Add Task Performance

**Test**: Time from selecting "Add task" to confirmation
**Target**: < 10 seconds
**Actual**: ___ seconds
**Status**: ⬜ Pass ⬜ Fail

---

### SC-002: View Tasks Performance

**Test**: Time from selecting "View tasks" to display
**Target**: < 3 seconds
**Actual**: ___ seconds
**Status**: ⬜ Pass ⬜ Fail

---

### SC-005: Error Handling

**Test**: Count crashes with invalid inputs
**Target**: 0 crashes (100% handled)
**Actual**: ___ crashes
**Status**: ⬜ Pass ⬜ Fail

---

### SC-006: Usability

**Test**: New user completes add, view, mark complete without help
**Target**: 90% success rate
**Actual**: ___ % (X/Y users)
**Status**: ⬜ Pass ⬜ Fail

---

### SC-008: Data Consistency

**Test**: Task IDs remain unique, no duplicates, status changes persist
**Result**: ⬜ Pass ⬜ Fail
**Notes**: ___

---

## Test Summary

**Total Test Cases**: 30+
**Passed**: ___
**Failed**: ___
**Blocked**: ___
**Not Run**: ___

**Overall Status**: ⬜ PASS ⬜ FAIL

**Tested By**: ___
**Test Date**: ___
**Environment**: Python ___, OS: ___

**Notes**:
