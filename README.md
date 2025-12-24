# To-Do List Application

A simple, robust console-based to-do application in Python that allows a single user to manage tasks through a text-based menu interface. The application emphasizes clarity, correctness, and maintainability over cleverness.

## Features

- Add tasks with a title and optional description
- View all tasks with their completion status
- Update task details (title/description)
- Delete tasks
- Mark tasks as complete/incomplete

## Running the Application

### Prerequisites

- Python 3.x

### Installation and Execution

1. Clone or download this repository
2. Navigate to the project directory
3. Run the application:

```bash
python src/main.py
```

## Usage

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

## Project Structure

```
src/
├── models/
│   └── task.py          # Task data structure and related classes
├── services/
│   └── task_manager.py  # CRUD operations for tasks
├── cli/
│   └── menu.py          # Console interface and menu navigation
└── main.py              # Main application entry point

tests/
├── unit/
│   ├── test_task.py     # Task model tests
│   └── test_task_manager.py  # Task manager functionality tests
└── integration/
    └── test_cli.py      # CLI interaction tests
```

## Testing

To run the tests:

```bash
python -m pytest tests/
```

Unit tests are located in the `tests/unit/` directory and cover the model and service logic.
Integration tests are located in the `tests/integration/` directory and verify the CLI interactions.

## Design Principles

This application follows the following principles:

- **Correctness Over Cleverness**: Code is simple and readable.
- **Explicit Is Better Than Implicit**: All task states and program flow are clearly visible.
- **Fail Gracefully**: All user inputs are validated to prevent crashes.
- **Single Responsibility**: Each function has a single, well-defined purpose.
- **User Clarity Is Sacred**: The user always knows what the program is doing.
- **Extensibility Without Speculation**: Code structure allows for future features.