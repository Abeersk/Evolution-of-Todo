"""
CLI Menu for the Command-line Todo Application.

This module defines the CLI interface functions that allow users to
interact with the task management system through a menu-driven interface.
"""
try:
    from ..services.task_service import TaskService
except ImportError:
    from services.task_service import TaskService


def show_main_menu():
    """
    Display the main menu and handle user selection.
    This function runs in a loop until the user chooses to exit.
    """
    task_service = TaskService()

    while True:
        print("\n" + "="*50)
        print("           COMMAND-LINE TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("-"*50)

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            add_task_cli(task_service)
        elif choice == "2":
            view_tasks_cli(task_service)
        elif choice == "3":
            update_task_cli(task_service)
        elif choice == "4":
            delete_task_cli(task_service)
        elif choice == "5":
            toggle_task_status_cli(task_service)
        elif choice == "6":
            print("\nThank you for using the Command-line Todo Application!")
            print("Goodbye!\n")
            break
        else:
            print("\n❌ Invalid option. Please select a number between 1 and 6.")


def add_task_cli(task_service: TaskService):
    """
    Handle the CLI interaction for adding a new task.

    Args:
        task_service (TaskService): The task service to use for operations
    """
    print("\n📝 ADD NEW TASK")
    print("-" * 30)

    # Get task title
    while True:
        title = input("Enter task title: ").strip()
        if title:
            break
        print("❌ Title cannot be empty. Please enter a valid title.")

    # Get task description (optional)
    description = input("Enter task description (optional, press Enter to skip): ").strip()

    # Add the task using the service
    result = task_service.add_task(title, description)

    # Display result
    if result["success"]:
        print(f"\n✅ {result['message']}")
        print(f"   Task ID: {result['task']['id']}")
        print(f"   Title: {result['task']['title']}")
        print(f"   Description: {result['task']['description']}")
        print(f"   Status: {result['task']['status']}")
    else:
        print(f"\n❌ {result['message']}")


def view_tasks_cli(task_service: TaskService):
    """
    Handle the CLI interaction for viewing all tasks.

    Args:
        task_service (TaskService): The task service to use for operations
    """
    print("\n📋 ALL TASKS")
    print("-" * 30)

    result = task_service.get_all_tasks()

    if result["count"] == 0:
        print("📭 No tasks found. Your list is empty!")
    else:
        print(f"Total tasks: {result['count']}")
        print()
        for task in result["tasks"]:
            status_icon = "❌" if task["status"] == "pending" else "✅"
            print(f"{status_icon} [{task['id']}] {task['title']}")
            if task["description"]:
                print(f"    Description: {task['description']}")
            print()


def update_task_cli(task_service: TaskService):
    """
    Handle the CLI interaction for updating a task.

    Args:
        task_service (TaskService): The task service to use for operations
    """
    print("\n✏️ UPDATE TASK")
    print("-" * 30)

    # Get task ID
    try:
        task_id_input = input("Enter task ID to update: ").strip()
        task_id = int(task_id_input)
    except ValueError:
        print(f"\n❌ Invalid task ID: '{task_id_input}'. Please enter a valid number.")
        return

    # Check if task exists
    task_result = task_service.get_task_by_id(task_id)
    if not task_result["success"]:
        print(f"\n❌ {task_result['message']}")
        return

    print(f"Current task: {task_result['task']['title']}")
    print(f"Current description: {task_result['task']['description']}")

    # Get new title (optional)
    new_title_input = input("Enter new title (press Enter to keep current): ").strip()
    new_title = new_title_input if new_title_input else None

    # Get new description (optional)
    new_description_input = input("Enter new description (press Enter to keep current): ").strip()
    new_description = new_description_input if new_description_input else None

    # Update the task
    result = task_service.update_task(task_id, new_title, new_description)

    # Display result
    if result["success"]:
        print(f"\n✅ {result['message']}")
        print(f"   Updated task: {result['task']['title']}")
        print(f"   Updated description: {result['task']['description']}")
    else:
        print(f"\n❌ {result['message']}")


def delete_task_cli(task_service: TaskService):
    """
    Handle the CLI interaction for deleting a task.

    Args:
        task_service (TaskService): The task service to use for operations
    """
    print("\n🗑️ DELETE TASK")
    print("-" * 30)

    # Get task ID
    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        task_id = int(task_id_input)
    except ValueError:
        print(f"\n❌ Invalid task ID: '{task_id_input}'. Please enter a valid number.")
        return

    # Confirm deletion
    confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").strip().lower()
    if confirm not in ['y', 'yes']:
        print("\n❌ Task deletion cancelled.")
        return

    # Delete the task
    result = task_service.delete_task(task_id)

    # Display result
    if result["success"]:
        print(f"\n✅ {result['message']}")
    else:
        print(f"\n❌ {result['message']}")


def toggle_task_status_cli(task_service: TaskService):
    """
    Handle the CLI interaction for toggling task status.

    Args:
        task_service (TaskService): The task service to use for operations
    """
    print("\n🔄 MARK TASK COMPLETE/INCOMPLETE")
    print("-" * 30)

    # Get task ID
    try:
        task_id_input = input("Enter task ID to toggle status: ").strip()
        task_id = int(task_id_input)
    except ValueError:
        print(f"\n❌ Invalid task ID: '{task_id_input}'. Please enter a valid number.")
        return

    # Check if task exists
    task_result = task_service.get_task_by_id(task_id)
    if not task_result["success"]:
        print(f"\n❌ {task_result['message']}")
        return

    current_status = task_result['task']['status']
    print(f"Current status for '{task_result['task']['title']}': {current_status}")

    # Toggle the status
    result = task_service.toggle_task_status(task_id)

    # Display result
    if result["success"]:
        new_status = "complete" if result['task']['status'] == "complete" else "pending"
        print(f"\n✅ {result['message']}")
        print(f"   Task '{result['task']['title']}' is now {new_status}.")
    else:
        print(f"\n❌ {result['message']}")