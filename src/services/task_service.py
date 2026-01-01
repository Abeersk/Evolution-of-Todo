"""
Task Service for the Command-line Todo Application.

This module defines the TaskService class which provides business logic
for task operations, managing the interaction between the CLI interface
and the data models.
"""
from typing import List, Optional
try:
    from ..models.task import Task, TaskList
except ImportError:
    from models.task import Task, TaskList


class TaskService:
    """
    Provides business logic for task operations.

    This service layer manages all task-related operations, handling the
    interaction between the CLI interface and the data models.
    """

    def __init__(self):
        """Initialize the TaskService with a new TaskList."""
        self._task_list = TaskList()

    def add_task(self, title: str, description: str = "") -> dict:
        """
        Creates a new task with auto-incremented ID and "pending" status.

        Args:
            title (str): Title of the new task
            description (str): Description of the new task (optional)

        Returns:
            dict: Result dictionary containing success status and task info
        """
        try:
            new_task = self._task_list.add_task(title, description)
            return {
                "success": True,
                "task": new_task.to_dict(),
                "message": f"Task '{new_task.title}' added successfully!"
            }
        except ValueError as e:
            return {
                "success": False,
                "task": None,
                "message": f"Error adding task: {str(e)}"
            }

    def get_all_tasks(self) -> dict:
        """
        Returns all tasks in the collection.

        Returns:
            dict: Result dictionary containing success status and list of tasks
        """
        tasks = self._task_list.get_all_tasks()
        return {
            "success": True,
            "tasks": [task.to_dict() for task in tasks],
            "count": len(tasks)
        }

    def get_task_by_id(self, task_id: int) -> dict:
        """
        Returns a specific task or None if not found.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            dict: Result dictionary containing success status and task info
        """
        task = self._task_list.get_task_by_id(task_id)
        if task is None:
            return {
                "success": False,
                "task": None,
                "message": f"Task with ID {task_id} not found."
            }
        return {
            "success": True,
            "task": task.to_dict(),
            "found": True
        }

    def update_task(self, task_id: int, title: str = None, description: str = None) -> dict:
        """
        Updates task details.

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            dict: Result dictionary containing success status and task info
        """
        # Check if task exists first
        existing_task = self._task_list.get_task_by_id(task_id)
        if existing_task is None:
            return {
                "success": False,
                "task": None,
                "message": f"Task with ID {task_id} not found."
            }

        # Attempt to update the task
        success = self._task_list.update_task(task_id, title, description)
        if success:
            updated_task = self._task_list.get_task_by_id(task_id)
            return {
                "success": True,
                "task": updated_task.to_dict(),
                "message": f"Task with ID {task_id} updated successfully!"
            }
        else:
            return {
                "success": False,
                "task": None,
                "message": f"Failed to update task with ID {task_id}."
            }

    def delete_task(self, task_id: int) -> dict:
        """
        Removes a task from the collection.

        Args:
            task_id (int): ID of the task to remove

        Returns:
            dict: Result dictionary containing success status and message
        """
        success = self._task_list.delete_task(task_id)
        if success:
            return {
                "success": True,
                "message": f"Task with ID {task_id} deleted successfully!"
            }
        else:
            return {
                "success": False,
                "message": f"Task with ID {task_id} not found."
            }

    def toggle_task_status(self, task_id: int) -> dict:
        """
        Changes task status from "pending" to "complete" or vice versa.

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            dict: Result dictionary containing success status and task info
        """
        # Check if task exists first
        existing_task = self._task_list.get_task_by_id(task_id)
        if existing_task is None:
            return {
                "success": False,
                "task": None,
                "message": f"Task with ID {task_id} not found."
            }

        # Toggle the task status
        success = self._task_list.toggle_task_status(task_id)
        if success:
            updated_task = self._task_list.get_task_by_id(task_id)
            status_msg = "complete" if updated_task.status == "complete" else "pending"
            return {
                "success": True,
                "task": updated_task.to_dict(),
                "message": f"Task with ID {task_id} marked as {status_msg}!"
            }
        else:
            return {
                "success": False,
                "task": None,
                "message": f"Failed to toggle status for task with ID {task_id}."
            }

    def get_task_list_size(self) -> int:
        """
        Returns the number of tasks in the collection.

        Returns:
            int: Number of tasks in the collection
        """
        return self._task_list.size()

    def get_next_task_id(self) -> int:
        """
        Returns the next available ID for a new task.

        Returns:
            int: The next available task ID
        """
        return self._task_list.get_next_id()