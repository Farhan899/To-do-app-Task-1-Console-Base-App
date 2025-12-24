"""
Console interface and menu navigation for the to-do application.
"""
from src.services.task_manager import TaskManager


class Menu:
    def __init__(self):
        """
        Initialize the menu with a task manager.
        """
        self.task_manager = TaskManager()
    
    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n=== To-Do List Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("===============================")
    
    def get_user_choice(self):
        """
        Get the user's menu choice with validation.
        
        Returns:
            str: User's choice (1-6)
        """
        while True:
            try:
                choice = input("Enter your choice (1-6): ").strip()
                if choice in ["1", "2", "3", "4", "5", "6"]:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            except KeyboardInterrupt:
                print("\nOperation cancelled by user.")
                return "6"  # Exit option
    
    def handle_add_task(self):
        """
        Handle adding a new task with proper validation.
        """
        try:
            title = input("Enter task title: ").strip()

            # Add validation for title length (1-200 chars)
            if not title:
                print("Task title cannot be empty.")
                return
            if len(title) < 1 or len(title) > 200:
                print("Task title must be between 1 and 200 characters.")
                return

            description = input("Enter task description (optional, press Enter to skip): ")
            # Add validation for description length (max 1000 chars)
            if description and len(description) > 1000:
                print("Task description cannot exceed 1000 characters.")
                return
            if not description:
                description = ""

            task_id = self.task_manager.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error adding task: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def handle_view_tasks(self):
        """
        Handle viewing all tasks.
        """
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return
        
        print("\nYour Tasks:")
        for task in tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            print(f"[{task.id}] {status} - {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
        print()
    
    def handle_update_task(self):
        """
        Handle updating a task.
        """
        try:
            task_id_str = input("Enter the ID of the task to update: ").strip()
            if not task_id_str:
                print("Task ID cannot be empty.")
                return
            
            try:
                task_id = int(task_id_str)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return
            
            # Check if task exists
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Task with ID {task_id} not found.")
                return
            
            # Get new values or keep existing ones
            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            if not new_title:
                new_title = task.title
            
            new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
            if new_description == "":
                # If user entered nothing, keep current description
                new_description = task.description
            elif new_description == task.description:
                # If user entered the same as current, it might be empty
                pass
            
            success = self.task_manager.update_task(task_id, new_title, new_description)
            if success:
                print("Task updated successfully.")
            else:
                print("Failed to update task.")
        except ValueError as e:
            print(f"Error updating task: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def handle_delete_task(self):
        """
        Handle deleting a task with confirmation prompt.
        """
        try:
            task_id_str = input("Enter the ID of the task to delete: ").strip()
            if not task_id_str:
                print("Task ID cannot be empty.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return

            # Check if task exists before asking for confirmation
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Task with ID {task_id} not found.")
                return

            # Ask for confirmation before deleting
            print(f"You are about to delete task: [{task.id}] {task.title}")
            confirmation = input("Are you sure you want to delete this task? (yes/no): ").strip().lower()

            if confirmation not in ['yes', 'y']:
                print("Task deletion cancelled.")
                return

            success = self.task_manager.delete_task(task_id)
            if success:
                print("Task deleted successfully.")
            else:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def handle_toggle_task(self):
        """
        Handle toggling task completion status.
        """
        try:
            task_id_str = input("Enter the ID of the task to mark complete/incomplete: ").strip()
            if not task_id_str:
                print("Task ID cannot be empty.")
                return
            
            try:
                task_id = int(task_id_str)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return
            
            success = self.task_manager.toggle_task_status(task_id)
            if success:
                task = self.task_manager.get_task_by_id(task_id)
                status = "completed" if task.completed else "incomplete"
                print(f"Task marked as {status}.")
            else:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the To-Do List Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.handle_add_task()
            elif choice == "2":
                self.handle_view_tasks()
            elif choice == "3":
                self.handle_update_task()
            elif choice == "4":
                self.handle_delete_task()
            elif choice == "5":
                self.handle_toggle_task()
            elif choice == "6":
                print("Thank you for using the To-Do List Application. Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")