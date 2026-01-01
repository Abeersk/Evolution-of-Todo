# Data Model for Command-line Todo Application

## Task Entity

**Definition**: Represents a single todo item in the application

**Attributes**:
- `id`: Integer - Auto-incrementing unique identifier for the task
- `title`: String - The title/description of what needs to be done
- `description`: String - Detailed description of the task (optional)
- `status`: String - Current status of the task ("pending" or "complete")

**Validation Rules**:
- `id` must be a positive integer
- `title` must be non-empty string with 1-200 characters
- `description` can be empty or 0-1000 characters
- `status` must be either "pending" or "complete"

**State Transitions**:
- `pending` → `complete` (when task is marked as complete)
- `complete` → `pending` (when task is marked as incomplete)

## TaskList Collection

**Definition**: In-memory collection that stores all Task entities

**Operations**:
- `add_task(title, description)`: Creates a new task with auto-incremented ID and "pending" status
- `get_all_tasks()`: Returns all tasks in the collection
- `get_task_by_id(task_id)`: Returns a specific task or None if not found
- `update_task(task_id, title=None, description=None)`: Updates task details
- `delete_task(task_id)`: Removes a task from the collection
- `toggle_task_status(task_id)`: Changes task status from "pending" to "complete" or vice versa

**Constraints**:
- All operations must validate that the task exists before modification
- IDs must remain unique within the collection
- No persistence beyond the current application session