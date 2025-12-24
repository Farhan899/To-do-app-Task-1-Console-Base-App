# Quickstart: To-do CRUD Operations

## Running the Application

1. Navigate to the project directory
2. Execute the main application file:

```bash
python src/main.py
```

## Using the Application

Once the application starts, you will see a menu with the following options:

1. **Add Task**: Create a new to-do item with a title and optional description
2. **View Tasks**: Display all tasks with their completion status
3. **Update Task**: Modify the title and/or description of an existing task
4. **Delete Task**: Remove an existing task by its identifier
5. **Mark Complete**: Toggle the completion status of a task
6. **Exit**: Quit the application

### Example Workflow

1. Select "Add Task" and enter a title like "Buy groceries" with an optional description
2. Select "View Tasks" to see your to-do list with completion status
3. Select "Mark Complete" and enter the task ID to mark it as completed
4. Select "Update Task" to modify the title or description of an existing task
5. Select "Delete Task" to remove a task from your list

## Testing the Application

To run the tests:

```bash
python -m pytest tests/
```

Unit tests are located in the `tests/unit/` directory and cover the model and service logic.
Integration tests are located in the `tests/integration/` directory and verify the CLI interactions.