<!--
Sync Impact Report:
- Version: NEW → 1.0.0 (Initial constitution)
- Change Type: Initial ratification
- Principles Added:
  1. Python Console Architecture
  2. In-Memory Storage Only
  3. Claude Code Generation
  4. Spec-Driven Development
  5. Clean Code Principles
  6. Five Core Features Only
  7. Proper Error Handling
- Templates Updated:
  ✅ plan-template.md - Constitution Check section aligns with 7 principles
  ✅ spec-template.md - Functional requirements align with 5 features scope
  ✅ tasks-template.md - Task structure aligns with clean code and testing principles
- Deferred Items: None
-->

# Todo.App Phase I Constitution

## Core Principles

### I. Python Console Architecture

This application MUST be implemented as a command-line (console) Python application.

**Rules:**
- All user interaction happens via the terminal/console
- No GUI, web interface, or graphical components
- Use stdin for input and stdout for output
- Clear, user-friendly console prompts and messages

**Rationale:** Phase I focuses on core logic and functionality without the complexity of UI frameworks. Console applications are simple, testable, and allow focus on business logic.

### II. In-Memory Storage Only

All task data MUST be stored in memory during application runtime. NO persistence mechanisms are allowed.

**Rules:**
- No database connections (SQLite, PostgreSQL, MySQL, etc.)
- No file I/O for data persistence (JSON, CSV, pickle, etc.)
- Data structures (lists, dictionaries) hold all task data in RAM
- Data is lost when the application exits
- No caching layers or external storage services

**Rationale:** Phase I is a learning exercise focused on core Python programming concepts without the complexity of data persistence. This constraint simplifies development and testing.

### III. Claude Code Generation

All code MUST be generated using Claude Code. Manual coding by humans is explicitly forbidden.

**Rules:**
- Every line of code written by Claude Code
- Developers may only provide specifications and requirements
- Code reviews and testing are allowed
- Configuration files may be manually edited if absolutely necessary

**Rationale:** This ensures consistency with the project's goal of demonstrating AI-assisted development and maintains uniform code quality and style.

### IV. Spec-Driven Development

Development MUST follow the Spec-Driven Development methodology using Spec-Kit Plus.

**Rules:**
- Every feature starts with a specification in `specs/<feature>/spec.md`
- Specifications are reviewed and approved before implementation planning
- Implementation plans documented in `specs/<feature>/plan.md`
- Tasks broken down in `specs/<feature>/tasks.md`
- No code written without approved spec → plan → tasks workflow
- All artifacts versioned and tracked

**Rationale:** Spec-driven development ensures clear requirements, reduces rework, enables systematic implementation, and creates documentation as a natural byproduct of development.

### V. Clean Code Principles

All code MUST follow clean code principles emphasizing readability, modularity, and single responsibility.

**Rules:**
- Functions/methods do one thing well (Single Responsibility Principle)
- Descriptive names for variables, functions, and classes
- Functions should be small (ideally < 20 lines)
- Avoid deep nesting (max 3 levels)
- No magic numbers or hardcoded values
- Clear separation of concerns
- DRY (Don't Repeat Yourself) - extract common logic
- Comments only when business logic is complex; code should be self-documenting

**Rationale:** Clean code is maintainable, testable, and understandable. It reduces bugs and makes future modifications easier.

### VI. Five Core Features Only

The application MUST implement exactly these five features, no more, no less:

1. **Add task** - Create a new task
2. **View tasks** - Display all tasks
3. **Update task** - Modify an existing task
4. **Delete task** - Remove a task
5. **Mark task as complete/incomplete** - Toggle task status

**Rules:**
- No additional features (tags, priorities, due dates, categories, search, filters, etc.)
- All five features must be implemented
- Features must be fully functional
- Keep implementations simple and focused

**Rationale:** Limiting scope ensures Phase I remains achievable and focused on fundamentals. Additional features can be added in future phases after core functionality is proven.

### VII. Proper Error Handling

The application MUST handle all user input errors gracefully without crashing.

**Rules:**
- Validate all user inputs
- Catch and handle exceptions appropriately
- Provide clear, helpful error messages
- Never expose stack traces to end users
- Handle edge cases (empty lists, invalid IDs, out of range, invalid data types)
- Fail gracefully and allow users to recover
- Use try-except blocks where exceptions are expected

**Rationale:** Robust error handling creates a professional user experience and prevents data loss or corruption. Users should never see cryptic errors or application crashes.

## Technical Standards

### Python Environment

- **Language Version**: Python 3.13 or higher
- **Package Manager**: UV (for environment and dependency management)
- **Virtual Environment**: Required for isolation
- **Dependencies**: Minimal - only what's absolutely necessary
- **Type Hints**: Encouraged but not mandatory for Phase I

### Project Structure

The project MUST follow a clean Python project structure:

```
todo.App/
├── src/                    # All source code here
│   ├── __init__.py
│   ├── main.py            # Entry point
│   ├── models/            # Data models (Task)
│   ├── services/          # Business logic
│   └── cli/               # Console interface
├── tests/                 # Test files (if implemented)
├── specs/                 # Specifications and plans
├── .specify/              # Spec-Kit Plus artifacts
├── pyproject.toml         # Project configuration
├── README.md              # Project documentation
└── .env.example           # Environment template (if needed)
```

**Rules:**
- All application code under `src/`
- Clear separation: models, services, CLI
- One module per responsibility
- Flat structure (avoid deep nesting)

### Code Quality Standards

- **Formatting**: Follow PEP 8 style guide
- **Naming Conventions**:
  - `snake_case` for functions and variables
  - `PascalCase` for classes
  - `UPPER_CASE` for constants
- **Docstrings**: Required for all public functions and classes
- **Comments**: Explain "why", not "what"
- **Line Length**: Maximum 100 characters (soft limit)

## Development Workflow

### Required Workflow Stages

1. **Specification** (`/sp.specify`) - Define what needs to be built
2. **Planning** (`/sp.plan`) - Design the solution architecture
3. **Task Breakdown** (`/sp.tasks`) - Break work into concrete tasks
4. **Implementation** (`/sp.implement`) - Generate code following the plan
5. **Validation** - Test that requirements are met

### Quality Gates

Before moving to the next stage:

- **Specification Complete**: All functional requirements documented, edge cases identified, success criteria defined
- **Plan Approved**: Architecture decisions made, structure defined, constitution compliance verified
- **Tasks Ready**: All implementation tasks broken down, dependencies identified, acceptance criteria clear
- **Implementation Done**: All tasks completed, error handling in place, code follows clean code principles
- **Validation Passed**: Manual testing confirms all five features work correctly

### Git Workflow

- **Branching**: Feature branches for each major component
- **Commits**: Small, focused commits with clear messages
- **Commit Format**: `<type>: <description>` (e.g., "feat: add task creation", "fix: handle empty task list")
- **Pull Requests**: Required before merging to main
- **Reviews**: Code review before merge (by human or AI)

## Governance

This constitution is the authoritative source of truth for the Todo.App Phase I project. All development decisions must align with these principles.

### Amendment Process

1. Constitution changes require explicit documentation
2. Version number must be incremented (semantic versioning)
3. All dependent templates and artifacts must be updated
4. Changes must be reviewed and approved
5. Migration plan required for breaking changes

### Compliance

- All pull requests must verify constitution compliance
- Spec-Driven Development workflow is mandatory
- Any complexity beyond these principles must be explicitly justified
- When in doubt, consult `.specify/memory/constitution.md`

### Enforcement

- Constitution supersedes all other guidance
- Violations should be caught in review
- If a principle conflicts with implementation needs, amend the constitution first
- Document all exceptions with clear justification

---

**Version**: 1.0.0
**Ratified**: 2025-12-31
**Last Amended**: 2025-12-31
