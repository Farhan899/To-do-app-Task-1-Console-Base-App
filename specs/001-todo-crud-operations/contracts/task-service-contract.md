# API Contracts: To-do CRUD Operations

Since this is a console application without a traditional API, the "contracts" here represent the expected interface between the CLI layer and the service layer.

## Service Layer Interface

### TaskManager Service

```
add_task(title: str, description: str) -> int
```
- **Description**: Creates a new task with a title and optional description
- **Parameters**: 
  - title: Required string with length between 1-200 characters
  - description: Optional string with max length of 1000 characters
- **Returns**: Integer ID of the newly created task
- **Errors**: ValueError if title validation fails

```
get_all_tasks() -> List[Task]
```
- **Description**: Retrieves all tasks in the system
- **Returns**: List of Task objects with all properties

```
get_task_by_id(task_id: int) -> Optional[Task]
```
- **Description**: Retrieves a specific task by its ID
- **Parameters**: 
  - task_id: Integer ID of the task to retrieve
- **Returns**: Task object if found, None otherwise

```
update_task(task_id: int, title: str, description: str) -> bool
```
- **Description**: Updates an existing task's title and description
- **Parameters**: 
  - task_id: Integer ID of the task to update
  - title: New title string
  - description: New description string
- **Returns**: Boolean indicating success (True) or failure (False)

```
delete_task(task_id: int) -> bool
```
- **Description**: Removes a task by its ID
- **Parameters**: 
  - task_id: Integer ID of the task to delete
- **Returns**: Boolean indicating success (True) or failure (False)

```
toggle_task_status(task_id: int) -> bool
```
- **Description**: Toggles the completion status of a task
- **Parameters**: 
  - task_id: Integer ID of the task to update
- **Returns**: Boolean indicating success (True) or failure (False)