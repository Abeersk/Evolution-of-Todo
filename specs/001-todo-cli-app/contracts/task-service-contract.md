# API Contracts for Command-line Todo Application

## Task Service Interface

### add_task(title: str, description: str) -> dict
**Purpose**: Add a new task to the task list
**Input**:
- title: String (1-200 characters)
- description: String (0-1000 characters)
**Output**:
- success: Boolean
- task: Task object with id, title, description, status
- message: String confirmation message
**Error cases**:
- Invalid input parameters
- System unable to store task

### get_all_tasks() -> dict
**Purpose**: Retrieve all tasks in the system
**Input**: None
**Output**:
- tasks: Array of Task objects
- count: Number of tasks returned
**Error cases**:
- No tasks exist (returns empty array)

### get_task_by_id(task_id: int) -> dict
**Purpose**: Retrieve a specific task by its ID
**Input**:
- task_id: Integer ID of the task
**Output**:
- task: Task object or null if not found
- found: Boolean indicating if task exists
**Error cases**:
- Task ID does not exist

### update_task(task_id: int, title: str = None, description: str = None) -> dict
**Purpose**: Update an existing task's details
**Input**:
- task_id: Integer ID of the task
- title: Optional string (1-200 characters)
- description: Optional string (0-1000 characters)
**Output**:
- success: Boolean
- task: Updated Task object
- message: String confirmation message
**Error cases**:
- Task ID does not exist
- Invalid input parameters

### delete_task(task_id: int) -> dict
**Purpose**: Remove a task from the system
**Input**:
- task_id: Integer ID of the task
**Output**:
- success: Boolean
- message: String confirmation message
**Error cases**:
- Task ID does not exist

### toggle_task_status(task_id: int) -> dict
**Purpose**: Toggle a task's status between pending and complete
**Input**:
- task_id: Integer ID of the task
**Output**:
- success: Boolean
- task: Updated Task object with new status
- message: String confirmation message
**Error cases**:
- Task ID does not exist