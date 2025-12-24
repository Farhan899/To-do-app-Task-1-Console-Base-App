"""
TaskManager service handling CRUD operations for tasks.
"""
from src.models.task import Task


class TaskManager:
    def __init__(self):
        """
        Initialize the TaskManager with an empty task list and ID counter.
        """
        self.tasks = []  # Collection of Task entities
        self.next_id = 1  # The next available ID to assign to a new task
    
    def add_task(self, title, description=""):
        """
        Creates a new Task with the given parameters and adds it to the tasks list.
        
        Args:
            title (str): Required title of the task (1-200 chars)
            description (str): Optional description (max 1000 chars)
            
        Returns:
            int: ID of the newly created task
            
        Raises:
            ValueError: If title validation fails
        """
        task = Task(self.next_id, title, description, completed=False)
        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1
        return task_id
    
    def get_all_tasks(self):
        """
        Returns the complete list of all tasks.
        
        Returns:
            list: List of all Task objects
        """
        return self.tasks
    
    def get_task_by_id(self, task_id):
        """
        Returns the Task with the specified ID, or None if not found.
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id, title=None, description=None):
        """
        Updates the title and/or description of the Task with the given ID.
        
        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            
        Returns:
            bool: True if update was successful, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        # Use existing values if new values are not provided
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description
        
        try:
            # Validate new values
            task.title = task._validate_title(new_title)
            task.description = task._validate_description(new_description)
            return True
        except ValueError:
            return False
    
    def delete_task(self, task_id):
        """
        Removes the Task with the given ID from the tasks list.
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if deletion was successful, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        self.tasks.remove(task)
        return True
    
    def toggle_task_status(self, task_id):
        """
        Toggles the completion status of the Task with the given ID.
        
        Args:
            task_id (int): ID of the task to toggle
            
        Returns:
            bool: True if toggle was successful, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.completed = not task.completed
        return True