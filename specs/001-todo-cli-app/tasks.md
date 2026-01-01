# Tasks: Command-line Todo Application

## Feature Overview
Implementation of a command-line Todo application with interactive menu system that allows users to add, view, update, delete, and mark tasks as complete/incomplete. The application stores all data in memory with no external persistence and follows clean architecture principles with separation of concerns between data models, CLI interface, and business logic.

## Dependencies
- Python 3.13+
- Standard library only (no external dependencies)

## Implementation Strategy
- MVP approach: Start with core functionality (add/view tasks) then add remaining features
- Each user story is independently testable
- Clean architecture with separation of concerns

## Parallel Execution Examples
- Task model and CLI menu can be developed in parallel
- Task service and CLI menu can be developed in parallel after Task model is complete

## Phases

### Phase 1: Setup
Initialize project structure and basic files

- [x] T001 Create src directory structure (src/, src/models/, src/services/, src/cli/)
- [x] T002 Initialize main.py with basic structure in src/main.py

### Phase 2: Foundational Components
Core components needed for all user stories

- [x] T003 [P] Create Task model class in src/models/task.py
- [x] T004 [P] Create TaskList collection class in src/models/task.py
- [x] T005 [P] Create TaskService with basic operations in src/services/task_service.py

### Phase 3: User Story 1 - Add New Tasks (Priority: P1)
As a user, I want to add new tasks to my todo list so that I can keep track of things I need to do. The system should accept a title and description, assign an ID, and store it in memory with a default "pending" status.

**Independent Test**: Can be fully tested by adding a task with title and description and verifying it appears in the task list with a unique ID and "pending" status.

- [x] T006 [US1] Implement add_task functionality in TaskService
- [x] T007 [US1] Create CLI function for adding tasks in src/cli/menu.py
- [x] T008 [US1] Integrate add task functionality with main menu

### Phase 4: User Story 2 - View All Tasks (Priority: P1)
As a user, I want to view all my tasks so that I can see what I need to do. The system should display all tasks with their ID, status icon (✔️ for complete, ❌ for pending), title, and description.

**Independent Test**: Can be fully tested by adding tasks and then viewing the complete list with proper status indicators.

- [x] T009 [US2] Implement get_all_tasks functionality in TaskService
- [x] T010 [US2] Create CLI function for viewing tasks in src/cli/menu.py
- [x] T011 [US2] Integrate view tasks functionality with main menu

### Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)
As a user, I want to mark tasks as complete or incomplete so that I can track my progress. The system should allow me to toggle the status of a specific task by its ID.

**Independent Test**: Can be fully tested by marking tasks as complete/incomplete and verifying the status changes persist in the system.

- [x] T012 [US3] Implement toggle_task_status functionality in TaskService
- [x] T013 [US3] Create CLI function for marking tasks complete/incomplete in src/cli/menu.py
- [x] T014 [US3] Integrate mark complete/incomplete functionality with main menu

### Phase 6: User Story 4 - Update Task Details (Priority: P3)
As a user, I want to update the title and/or description of a task so that I can correct mistakes or add more information. The system should allow me to modify these details for a specific task by its ID.

**Independent Test**: Can be fully tested by updating a task's details and verifying the changes persist in the system.

- [x] T015 [US4] Implement update_task functionality in TaskService
- [x] T016 [US4] Create CLI function for updating tasks in src/cli/menu.py
- [x] T017 [US4] Integrate update task functionality with main menu

### Phase 7: User Story 5 - Delete Tasks (Priority: P3)
As a user, I want to delete tasks I no longer need so that I can keep my list clean and manageable. The system should remove a specific task by its ID after confirming the user wants to delete it.

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

- [x] T018 [US5] Implement delete_task functionality in TaskService
- [x] T019 [US5] Create CLI function for deleting tasks in src/cli/menu.py
- [x] T020 [US5] Integrate delete task functionality with main menu

### Phase 8: Polish & Cross-Cutting Concerns
Final integration and polish

- [x] T021 Implement main menu loop with all options in src/main.py
- [x] T022 Add error handling and validation throughout the application
- [x] T023 Add confirmation prompts for destructive actions (delete)
- [x] T024 Implement return to main menu after each operation
- [x] T025 Test complete workflow and fix any integration issues