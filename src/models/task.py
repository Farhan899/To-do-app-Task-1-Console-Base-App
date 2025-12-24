"""
Task entity representing a single to-do item.
"""
class Task:
    def __init__(self, task_id, title, description="", completed=False):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required, 1-200 characters)
            description (str): Optional description (max 1000 characters)
            completed (bool): Completion status (defaults to False)
        """
        self.id = task_id
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.completed = completed
        
    def _validate_title(self, title):
        """Validate task title."""
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")
        if len(title) < 1 or len(title) > 200:
            raise ValueError("Task title must be between 1 and 200 characters")
        return title.strip()
    
    def _validate_description(self, description):
        """Validate task description."""
        if description and len(description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")
        return description or ""
    
    def __str__(self):
        """String representation of the task."""
        status = "✓" if self.completed else "○"
        return f"{status} [{self.id}] {self.title}"
    
    def __repr__(self):
        """Developer-friendly representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"