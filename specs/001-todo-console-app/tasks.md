# Tasks: Todo Console Application (Phase I)

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md (available), quickstart.md (available)

**Tests**: Not requested in feature specification - tasks focus on implementation only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All source code under `src/` following constitution requirements

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure (src/, src/models/, src/services/, src/cli/, tests/)
- [ ] T002 Create pyproject.toml with Python 3.13+ requirement and UV configuration
- [ ] T003 [P] Create __init__.py files in src/, src/models/, src/services/, src/cli/
- [ ] T004 [P] Create README.md with project overview, setup instructions, and running instructions
- [ ] T005 [P] Setup virtual environment using UV package manager

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Implement Task class in src/models/task.py with attributes (id, title, description, completed)
- [ ] T007 Add Task validation in constructor (title non-empty after strip) in src/models/task.py
- [ ] T008 [P] Implement toggle_status() method in src/models/task.py
- [ ] T009 [P] Implement get_status_icon() method returning "[X]" or "[ ]" in src/models/task.py
- [ ] T010 [P] Implement __str__() method for Task in src/models/task.py
- [ ] T011 Implement TaskManager class with tasks list and next_id counter in src/services/task_manager.py
- [ ] T012 [P] Implement get_all_tasks() method in src/services/task_manager.py
- [ ] T013 [P] Implement get_task_by_id(task_id) method in src/services/task_manager.py
- [ ] T014 [P] Implement get_task_count() method returning dict with counts in src/services/task_manager.py
- [ ] T015 [P] Implement display_success(message) function in src/cli/display.py
- [ ] T016 [P] Implement display_error(message) function in src/cli/display.py
- [ ] T017 [P] Implement pause() function for "Press Enter to continue" in src/cli/display.py
- [ ] T018 [P] Implement get_integer_input(prompt, min_val, max_val) function in src/cli/input_handler.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks and see their task list - minimum viable functionality

**Independent Test**: Launch app, add 2-3 tasks with different titles/descriptions, view list, confirm all tasks appear with IDs, titles, descriptions, and status

### Implementation for User Story 1

- [ ] T019 Implement add_task(title, description) method with ID generation in src/services/task_manager.py
- [ ] T020 [P] [US1] Implement get_task_title(prompt, required) validation function in src/cli/input_handler.py
- [ ] T021 [P] [US1] Implement get_task_description(prompt) function in src/cli/input_handler.py
- [ ] T022 [US1] Implement display_tasks(tasks) formatting function in src/cli/display.py
- [ ] T023 [US1] Implement display_empty_list_message() function in src/cli/display.py
- [ ] T024 [US1] Implement display_task_summary(counts) function in src/cli/display.py
- [ ] T025 [US1] Implement add_task_handler() function in src/cli/menu.py connecting input → task_manager → display
- [ ] T026 [US1] Implement view_tasks_handler() function in src/cli/menu.py with empty list handling
- [ ] T027 [US1] Add error handling for empty title and invalid inputs in add_task_handler in src/cli/menu.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 5 - Handle Errors Gracefully (Priority: P1)

**Goal**: Ensure application never crashes and provides clear error messages for all invalid inputs

**Independent Test**: Attempt various invalid operations (non-numeric IDs, empty inputs, invalid menu choices) and confirm helpful error messages with app continuing to run

### Implementation for User Story 5

- [ ] T028 [P] [US5] Implement get_task_id(prompt, task_manager) validation function in src/cli/input_handler.py
- [ ] T029 [US5] Implement display_menu() function showing options 1-6 in src/cli/menu.py
- [ ] T030 [US5] Implement get_menu_choice() function with validation (1-6) in src/cli/menu.py
- [ ] T031 [US5] Add input validation error handling in all input_handler functions in src/cli/input_handler.py
- [ ] T032 [US5] Add try-except blocks around all user input operations in menu handlers in src/cli/menu.py
- [ ] T033 [US5] Implement main application loop (run_app) with error recovery in src/cli/menu.py

**Checkpoint**: Error handling infrastructure complete - all user inputs validated and handled gracefully

---

## Phase 5: User Story 3 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Enable users to track progress by toggling task completion status

**Independent Test**: Create a task, mark it complete, view list to confirm status changed to [X], mark incomplete again, confirm returns to [ ]

### Implementation for User Story 3

- [ ] T034 [US3] Implement toggle_task_status(task_id) method in src/services/task_manager.py
- [ ] T035 [US3] Implement toggle_status_handler() function in src/cli/menu.py
- [ ] T036 [US3] Add status display to toggle confirmation message in src/cli/menu.py
- [ ] T037 [US3] Add error handling for invalid task ID in toggle_status_handler in src/cli/menu.py

**Checkpoint**: User Stories 1, 5, and 3 are now complete and independently functional

---

## Phase 6: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Enable users to modify task titles and descriptions when requirements change

**Independent Test**: Create a task, update its title from "Original" to "Updated", view list, confirm change persisted

### Implementation for User Story 2

- [ ] T038 [US2] Implement update_task(task_id, title, description) method in src/services/task_manager.py
- [ ] T039 [US2] Implement update_task_handler() function showing current values in src/cli/menu.py
- [ ] T040 [US2] Add logic to handle partial updates (title only or description only) in src/cli/menu.py
- [ ] T041 [US2] Add validation for new title if provided in update_task_handler in src/cli/menu.py
- [ ] T042 [US2] Add error handling for invalid task ID and empty inputs in src/cli/menu.py

**Checkpoint**: User Stories 1, 5, 3, and 2 are now complete

---

## Phase 7: User Story 4 - Delete Unwanted Tasks (Priority: P3)

**Goal**: Enable users to remove tasks that are no longer relevant

**Independent Test**: Create 3 tasks, delete the middle one by ID, view list, confirm only 2 tasks remain with correct task removed

### Implementation for User Story 4

- [ ] T043 [US4] Implement delete_task(task_id) method in src/services/task_manager.py
- [ ] T044 [US4] Implement delete_task_handler() function in src/cli/menu.py
- [ ] T045 [US4] Add confirmation message with task details in delete_task_handler in src/cli/menu.py
- [ ] T046 [US4] Add error handling for invalid task ID in delete_task_handler in src/cli/menu.py

**Checkpoint**: All user stories (1-5) should now be independently functional

---

## Phase 8: Integration & Main Application

**Purpose**: Connect all features into cohesive application with main entry point

- [ ] T047 Implement main() function initializing TaskManager in src/main.py
- [ ] T048 Add menu routing logic connecting menu choices to handlers in src/cli/menu.py
- [ ] T049 Add exit option (6) handling and goodbye message in src/cli/menu.py
- [ ] T050 Add top-level exception handling in main() in src/main.py
- [ ] T051 [P] Add welcome message on application startup in src/main.py
- [ ] T052 Test main application loop: start, add task, view, toggle, update, delete, exit

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final quality checks

- [ ] T053 [P] Add docstrings to all public functions and classes in all modules
- [ ] T054 [P] Verify PEP 8 compliance across all Python files
- [ ] T055 Verify all 23 functional requirements from spec.md are met
- [ ] T056 Test all error scenarios from spec.md edge cases
- [ ] T057 Test with 100 tasks to verify no performance degradation (SC-004)
- [ ] T058 [P] Create tests/manual_test_cases.md documenting test scenarios
- [ ] T059 Verify all success criteria (SC-001 through SC-008) can be achieved
- [ ] T060 Final code review against clean code principles (functions <20 lines, SRP, descriptive names)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order: US1 (P1) → US5 (P1) → US3 (P2) → US2 (P2) → US4 (P3)
- **Integration (Phase 8)**: Depends on all user stories being complete
- **Polish (Phase 9)**: Depends on Integration phase completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories (runs in parallel with US1)
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - Independent of US1/US5
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Independent of US1/US5/US3
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - Independent of all other stories

### Within Each User Story

- All tasks within a user story follow dependency order as listed
- Tasks marked [P] within the same story can run in parallel
- Story complete before moving to Integration phase

### Parallel Opportunities

- **Phase 1 (Setup)**: All tasks marked [P] can run in parallel (T003, T004, T005)
- **Phase 2 (Foundational)**: Tasks T008-T010, T012-T014, T015-T017, T018 can run in parallel (after T006-T007, T011)
- **After Phase 2 completes**: ALL user stories (US1, US5, US3, US2, US4) can start in parallel
- **Within US1**: Tasks T020-T021, T022-T024 can run in parallel
- **Within US5**: Tasks T028, T031 can run in parallel initially
- **Phase 9 (Polish)**: Tasks T053, T054, T058 can run in parallel

---

## Parallel Example: After Foundational Phase

Once Phase 2 (Foundational) completes, launch all user stories in parallel:

```bash
# If team has 5 developers, assign one story per developer:
Developer A: User Story 1 (Tasks T019-T027)
Developer B: User Story 5 (Tasks T028-T033)
Developer C: User Story 3 (Tasks T034-T037)
Developer D: User Story 2 (Tasks T038-T042)
Developer E: User Story 4 (Tasks T043-T046)

# All stories complete independently, then integrate in Phase 8
```

Or with AI code generation, generate all stories in sequence:

```bash
# Single developer or AI sequential approach:
1. Complete Phase 1 (Setup)
2. Complete Phase 2 (Foundational)
3. Complete Phase 3 (US1 - MVP) → Test independently
4. Complete Phase 4 (US5 - Errors) → Test independently
5. Complete Phase 5 (US3 - Status) → Test independently
6. Complete Phase 6 (US2 - Update) → Test independently
7. Complete Phase 7 (US4 - Delete) → Test independently
8. Complete Phase 8 (Integration) → Test full application
9. Complete Phase 9 (Polish) → Final validation
```

---

## Implementation Strategy

### MVP First (User Story 1 + Error Handling Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Create and View Tasks)
4. Complete Phase 4: User Story 5 (Error Handling)
5. Complete Phase 8: Integration (with only US1 + US5)
6. **STOP and VALIDATE**: Test US1 + US5 independently
7. MVP ready! Basic task management with error handling works.

**This gives you**: A working console app that can add and view tasks with proper error handling. Perfect for initial validation and user feedback before implementing update, toggle, and delete features.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 + 5 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 3 (Toggle) → Test independently → Deploy/Demo
4. Add User Story 2 (Update) → Test independently → Deploy/Demo
5. Add User Story 4 (Delete) → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers or parallel AI generation:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Stream A: User Story 1 + 5 (MVP path)
   - Stream B: User Story 3 (Status toggle)
   - Stream C: User Story 2 (Update)
   - Stream D: User Story 4 (Delete)
3. Stories complete and integrate independently
4. Integration phase combines all streams

---

## Task Summary

**Total Tasks**: 60 tasks
**Setup Phase**: 5 tasks
**Foundational Phase**: 13 tasks (BLOCKING - must complete first)
**User Story 1 (P1)**: 9 tasks - Create and View
**User Story 5 (P1)**: 6 tasks - Error Handling
**User Story 3 (P2)**: 4 tasks - Toggle Status
**User Story 2 (P2)**: 5 tasks - Update Task
**User Story 4 (P3)**: 4 tasks - Delete Task
**Integration Phase**: 6 tasks
**Polish Phase**: 8 tasks

**MVP Scope** (Minimum Viable Product):
- Phase 1 (Setup): 5 tasks
- Phase 2 (Foundational): 13 tasks
- Phase 3 (US1): 9 tasks
- Phase 4 (US5): 6 tasks
- Phase 8 (Integration - subset): 3-4 tasks
- **Total for MVP**: ~36 tasks

**Parallel Opportunities Identified**: 15+ tasks can run in parallel across different phases

**Independent Test Criteria**:
- ✅ US1: Add 2-3 tasks, view list, confirm display
- ✅ US5: Test invalid inputs, confirm error messages and no crashes
- ✅ US3: Create task, toggle status twice, confirm changes
- ✅ US2: Create task, update title and description, confirm changes
- ✅ US4: Create 3 tasks, delete middle one, confirm removal

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All paths are relative to repository root (D:\todo.App)
- Follow constitution: clean code, error handling, exactly 5 features, in-memory only

---

## Validation Checklist

Before marking tasks.md as complete, verify:

- ✅ All tasks follow checklist format: `- [ ] [ID] [P?] [Story?] Description`
- ✅ Task IDs are sequential (T001-T060)
- ✅ All user story tasks have [Story] label
- ✅ File paths included in task descriptions
- ✅ Tasks organized by user story (one phase per story)
- ✅ Each user story has independent test criteria
- ✅ Dependencies section shows story completion order
- ✅ Parallel opportunities documented
- ✅ MVP scope identified (Setup + Foundational + US1 + US5)
- ✅ Total task count matches summary (60 tasks)

**Status**: ✅ READY FOR IMPLEMENTATION

Run `/sp.implement` to begin executing tasks, or start manually with Phase 1.
