# Quickstart Guide: Command-line Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Setup
1. Clone or create the project directory
2. Ensure Python 3.13+ is installed
3. No additional dependencies needed (using standard library only)

## Running the Application
```bash
uv run python -m src.main
```
or
```bash
python -m src.main
```

## Basic Usage
1. The application starts with an interactive menu
2. Select options by entering the corresponding number
3. Follow the prompts for each operation
4. The application remains active until you choose "Exit"

## Available Operations
- Add a new task (with title and description)
- View all tasks (with status indicators)
- Update task details (by ID)
- Delete tasks (with confirmation)
- Mark tasks as complete/incomplete (by ID)

## Example Workflow
1. Start the application
2. Choose "Add Task" and enter title/description
3. Choose "View Tasks" to see your list
4. Use "Mark Complete" to update task status
5. Exit when finished