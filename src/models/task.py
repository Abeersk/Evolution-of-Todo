"""
Task model for the Command-line Todo Application.

This module defines the Task class which represents a single todo item
and the TaskList class which manages a collection of tasks.
"""
import re


class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id (int): Auto-incrementing unique identifier for the task
        title (str): The title/description of what needs to be done
        description (str): Detailed description of the task (optional)
        status (str): Current status of the task ("pending" or "complete")
    """

    def __init__(self, task_id: int, title: str, description: str = "", status: str = "pending"):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task (must be positive)
            title (str): Title of the task (1-200 characters)
            description (str): Description of the task (0-1000 characters, optional)
            status (str): Status of the task ("pending" or "complete")

        Raises:
            ValueError: If any attribute doesn't meet validation requirements
        """
        self.id = self._validate_id(task_id)
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.status = self._validate_status(status)

    @staticmethod
    def _validate_id(task_id: int) -> int:
        """Validate that the task ID is a positive integer."""
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {task_id}")
        return task_id

    @staticmethod
    def _validate_title(title: str) -> str:
        """Validate that the title is a non-empty string with 1-200 characters."""
        if not isinstance(title, str):
            raise ValueError(f"Task title must be a string, got {type(title).__name__}")
        if not title or len(title) < 1 or len(title) > 200:
            raise ValueError(f"Task title must be between 1 and 200 characters, got {len(title)} characters")
        return title

    @staticmethod
    def _validate_description(description: str) -> str:
        """Validate that the description is a string with 0-1000 characters."""
        if not isinstance(description, str):
            raise ValueError(f"Task description must be a string, got {type(description).__name__}")
        if len(description) > 1000:
            raise ValueError(f"Task description must be between 0 and 1000 characters, got {len(description)} characters")
        return description

    @staticmethod
    def _validate_status(status: str) -> str:
        """Validate that the status is either 'pending' or 'complete'."""
        if not isinstance(status, str):
            raise ValueError(f"Task status must be a string, got {type(status).__name__}")
        if status not in ["pending", "complete"]:
            raise ValueError(f"Task status must be 'pending' or 'complete', got '{status}'")
        return status

    def toggle_status(self):
        """Toggle the task status between 'pending' and 'complete'."""
        if self.status == "pending":
            self.status = "complete"
        else:
            self.status = "pending"

    def update_details(self, title: str = None, description: str = None):
        """
        Update task details.

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            self.title = self._validate_title(title)
        if description is not None:
            self.description = self._validate_description(description)

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status
        }

    def __str__(self) -> str:
        """String representation of the task."""
        status_icon = "❌" if self.status == "pending" else "✅"
        return f"[{status_icon}] {self.id}. {self.title}"

    def __repr__(self) -> str:
        """Developer-friendly representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"

    def __eq__(self, other) -> bool:
        """Check equality with another Task object."""
        if not isinstance(other, Task):
            return False
        return self.id == other.id


class TaskList:
    """
    In-memory collection that stores all Task entities.

    This class manages a collection of Task objects with various operations
    to add, retrieve, update, and delete tasks.
    """

    def __init__(self):
        """Initialize an empty task list."""
        self._tasks = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates a new task with auto-incremented ID and "pending" status.

        Args:
            title (str): Title of the new task
            description (str): Description of the new task (optional)

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If the title doesn't meet validation requirements
        """
        new_task = Task(self._next_id, title, description, "pending")
        self._tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_all_tasks(self) -> list:
        """
        Returns all tasks in the collection.

        Returns:
            list: List of all Task objects in the collection
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Returns a specific task or None if not found.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task with the specified ID, or None if not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates task details.

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if the task was found and updated, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.update_details(title, description)
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task from the collection.

        Args:
            task_id (int): ID of the task to remove

        Returns:
            bool: True if the task was found and removed, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Changes task status from "pending" to "complete" or vice versa.

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            bool: True if the task was found and status was toggled, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.toggle_status()
        return True

    def get_next_id(self) -> int:
        """
        Returns the next available ID for a new task.

        Returns:
            int: The next available task ID
        """
        return self._next_id

    def size(self) -> int:
        """
        Returns the number of tasks in the collection.

        Returns:
            int: Number of tasks in the collection
        """
        return len(self._tasks)