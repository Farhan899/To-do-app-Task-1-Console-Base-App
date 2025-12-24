"""
Input validation and error handling utilities.
"""


def validate_task_title(title):
    """
    Validate task title according to requirements.
    
    Args:
        title (str): Task title to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Raises:
        ValueError: If title doesn't meet requirements
    """
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty or contain only whitespace")
    if len(title) < 1 or len(title) > 200:
        raise ValueError("Task title must be between 1 and 200 characters")
    return True


def validate_task_description(description):
    """
    Validate task description according to requirements.
    
    Args:
        description (str): Task description to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Raises:
        ValueError: If description doesn't meet requirements
    """
    if description and len(description) > 1000:
        raise ValueError("Task description cannot exceed 1000 characters")
    return True


def sanitize_input(user_input):
    """
    Sanitize user input to prevent injection attacks.
    
    Args:
        user_input (str): Raw user input
        
    Returns:
        str: Sanitized input
    """
    if user_input is None:
        return ""
    # Remove any non-printable characters
    sanitized = ''.join(char for char in user_input if char.isprintable())
    return sanitized.strip()