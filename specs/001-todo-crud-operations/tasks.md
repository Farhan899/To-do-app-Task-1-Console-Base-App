---

description: "Task list for to-do CRUD operations implementation"
---

# Tasks: To-do CRUD Operations

**Input**: Design documents from `/specs/001-todo-crud-operations/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as the project will use Python's built-in unittest module.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Setup Python project with standard library only
- [X] T003 [P] Configure project directory structure (src/, tests/, etc.)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task data structure (class) in src/models/task.py with id, title, description, and completion status
- [X] T005 [P] Implement input validation and error handling infrastructure in src/utils/validation.py
- [X] T006 Create TaskManager service with basic structure in src/services/task_manager.py
- [X] T007 Setup unique identifier assignment for tasks in src/services/task_manager.py
- [X] T008 Create main menu loop structure in src/cli/menu.py
- [X] T009 Create main application entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: User can add a new to-do item with a title and optional description

**Independent Test**: Can be fully tested by adding a new task with a title and optional description, then verifying it appears in the task list

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Unit test for Task model validation in tests/unit/test_task.py
- [X] T011 [P] [US1] Contract test for add_task method in tests/unit/test_task_manager.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Implement Task model with validation in src/models/task.py
- [X] T013 [US1] Implement add_task method in src/services/task_manager.py
- [X] T014 [US1] Implement user interface for adding tasks in src/cli/menu.py
- [X] T015 [US1] Add task title and description validation (1-200 chars for title, max 1000 for description)
- [X] T016 [US1] Add error handling for invalid inputs in src/cli/menu.py
- [X] T017 [US1] Add functionality to main.py to connect UI to service layer

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: User can see all their tasks in one place, with clear indication of their completion status

**Independent Test**: Can be fully tested by displaying the list of all tasks with their details and completion status

### Tests for User Story 2 ⚠️

- [X] T018 [P] [US2] Contract test for get_all_tasks method in tests/unit/test_task_manager.py
- [X] T019 [P] [US2] Integration test for viewing tasks in tests/integration/test_cli.py

### Implementation for User Story 2

- [X] T020 [P] [US2] Implement get_all_tasks method in src/services/task_manager.py
- [X] T021 [US2] Implement display function for tasks in src/cli/menu.py
- [X] T022 [US2] Add readable formatting for task list with completion status in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Complete/Incomplete (Priority: P1)

**Goal**: User can update the completion status of a task as they progress through their work

**Independent Test**: Can be fully tested by toggling a task's completion status and verifying the change is reflected in the system

### Tests for User Story 3 ⚠️

- [X] T023 [P] [US3] Contract test for toggle_task_status method in tests/unit/test_task_manager.py
- [X] T024 [P] [US3] Unit test for toggle functionality in tests/unit/test_task.py

### Implementation for User Story 3

- [X] T025 [P] [US3] Implement toggle_task_status method in src/services/task_manager.py
- [X] T026 [US3] Implement user interface for marking tasks as complete in src/cli/menu.py
- [X] T027 [US3] Add task selection by ID functionality in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: User can modify the title or description of an existing task

**Independent Test**: Can be fully tested by updating a task's title/description and verifying the changes are saved and reflected

### Tests for User Story 4 ⚠️

- [X] T028 [P] [US4] Contract test for update_task method in tests/unit/test_task_manager.py
- [X] T029 [P] [US4] Integration test for updating tasks in tests/integration/test_cli.py

### Implementation for User Story 4

- [X] T030 [P] [US4] Implement update_task method in src/services/task_manager.py
- [X] T031 [US4] Implement user interface for updating tasks in src/cli/menu.py
- [X] T032 [US4] Add validation for updated task details in src/models/task.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: User can remove tasks that are no longer relevant or needed

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list

### Tests for User Story 5 ⚠️

- [X] T033 [P] [US5] Contract test for delete_task method in tests/unit/test_task_manager.py
- [X] T034 [P] [US5] Integration test for deleting tasks in tests/integration/test_cli.py

### Implementation for User Story 5

- [X] T035 [P] [US5] Implement delete_task method in src/services/task_manager.py
- [X] T036 [US5] Implement user interface for deleting tasks in src/cli/menu.py
- [X] T037 [US5] Add confirmation prompts for task deletion in src/cli/menu.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T038 [P] Add comprehensive user documentation in README.md
- [X] T039 Code cleanup and refactoring following "Correctness Over Cleverness" principle
- [X] T040 Ensure all functions follow "Single Responsibility" principle
- [X] T041 [P] Add additional unit tests covering error cases in tests/unit/
- [X] T042 Verify all user inputs are properly validated to prevent crashes
- [X] T043 Run quickstart.md validation to ensure instructions work

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/UI
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Task model validation in tests/unit/test_task.py"
Task: "Contract test for add_task method in tests/unit/test_task_manager.py"

# Launch all implementation for User Story 1 together:
Task: "Implement Task model with validation in src/models/task.py"
Task: "Implement add_task method in src/services/task_manager.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence