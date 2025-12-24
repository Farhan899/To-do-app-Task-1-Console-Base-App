# Data Model: To-do CRUD Operations

## Task Entity

### Fields
- **id** (int): Unique identifier for each task, auto-incremented
- **title** (str): Required title of the task, must not be empty
- **description** (str): Optional description of the task, can be empty
- **completed** (bool): Status indicating if the task is completed, defaults to False

### Constraints
- The title field must not be empty or contain only whitespace
- The id field must be unique across all tasks
- The completed field can only be True or False

### Validations
- Title validation: Length must be between 1 and 200 characters
- Description validation: Length must not exceed 1000 characters

### State Transitions
- A task can transition from incomplete (completed=False) to complete (completed=True) using the toggle operation
- A task can transition from complete (completed=True) back to incomplete (completed=False) using the toggle operation

## TaskManager Entity (Service Layer)

### Fields
- **tasks** (list): Collection of Task entities currently in the system
- **next_id** (int): The next available ID to assign to a new task, starts at 1 and increments

### Operations
- **add_task(title, description)**: Creates a new Task with the given parameters and adds it to the tasks list
- **delete_task(task_id)**: Removes the Task with the given ID from the tasks list
- **update_task(task_id, title, description)**: Updates the title and/or description of the Task with the given ID
- **get_all_tasks()**: Returns the complete list of all tasks
- **toggle_task_status(task_id)**: Toggles the completion status of the Task with the given ID
- **get_task_by_id(task_id)**: Returns the Task with the specified ID, or None if not found