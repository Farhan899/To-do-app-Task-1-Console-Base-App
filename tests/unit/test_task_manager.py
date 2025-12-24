"""
Unit tests for the TaskManager service.
"""
import unittest
from src.services.task_manager import TaskManager
from src.models.task import Task


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.task_manager = TaskManager()

    def test_add_task_valid(self):
        """Test adding a task with valid parameters."""
        task_id = self.task_manager.add_task("Test Title", "Test Description")
        self.assertEqual(task_id, 1)
        
        task = self.task_manager.get_task_by_id(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)

    def test_add_task_minimal(self):
        """Test adding a task with minimal parameters."""
        task_id = self.task_manager.add_task("Test Title")
        self.assertEqual(task_id, 1)
        
        task = self.task_manager.get_task_by_id(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_add_task_title_validation(self):
        """Test that adding a task with invalid title raises ValueError through the manager."""
        with self.assertRaises(ValueError):
            self.task_manager.add_task("")  # Empty title
        with self.assertRaises(ValueError):
            self.task_manager.add_task("   ")  # Whitespace only
        with self.assertRaises(ValueError):
            self.task_manager.add_task("A" * 201)  # Too long

    def test_get_all_tasks_initially_empty(self):
        """Test that initially there are no tasks."""
        tasks = self.task_manager.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_after_adding(self):
        """Test getting all tasks after adding some."""
        self.task_manager.add_task("Task 1")
        self.task_manager.add_task("Task 2")
        
        tasks = self.task_manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)

    def test_get_task_by_id_found(self):
        """Test getting a task by its ID when it exists."""
        self.task_manager.add_task("Test Task")
        task = self.task_manager.get_task_by_id(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Test Task")

    def test_get_task_by_id_not_found(self):
        """Test getting a task by its ID when it doesn't exist."""
        task = self.task_manager.get_task_by_id(999)
        self.assertIsNone(task)

    def test_update_task_success(self):
        """Test updating a task successfully."""
        task_id = self.task_manager.add_task("Old Title", "Old Description")
        
        success = self.task_manager.update_task(task_id, "New Title", "New Description")
        self.assertTrue(success)
        
        updated_task = self.task_manager.get_task_by_id(task_id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        success = self.task_manager.update_task(999, "New Title")
        self.assertFalse(success)

    def test_update_task_validation(self):
        """Test that validation is applied when updating a task."""
        task_id = self.task_manager.add_task("Test Title")
        
        # Try to update with invalid title
        success = self.task_manager.update_task(task_id, "A" * 201)  # Too long
        self.assertFalse(success)

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task_id = self.task_manager.add_task("Test Task")
        
        success = self.task_manager.delete_task(task_id)
        self.assertTrue(success)
        
        task = self.task_manager.get_task_by_id(task_id)
        self.assertIsNone(task)

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        success = self.task_manager.delete_task(999)
        self.assertFalse(success)

    def test_toggle_task_status_success(self):
        """Test toggling a task's status successfully."""
        task_id = self.task_manager.add_task("Test Task")
        task = self.task_manager.get_task_by_id(task_id)
        self.assertFalse(task.completed)  # Initially false
        
        success = self.task_manager.toggle_task_status(task_id)
        self.assertTrue(success)
        
        task = self.task_manager.get_task_by_id(task_id)
        self.assertTrue(task.completed)  # Now true
        
        success = self.task_manager.toggle_task_status(task_id)
        self.assertTrue(success)
        
        task = self.task_manager.get_task_by_id(task_id)
        self.assertFalse(task.completed)  # Back to false

    def test_toggle_task_status_not_found(self):
        """Test toggling a task that doesn't exist."""
        success = self.task_manager.toggle_task_status(999)
        self.assertFalse(success)
        
    def test_get_all_tasks_method(self):
        """Contract test for get_all_tasks method."""
        # Initially empty
        tasks = self.task_manager.get_all_tasks()
        self.assertIsInstance(tasks, list)
        self.assertEqual(len(tasks), 0)
        
        # After adding tasks
        self.task_manager.add_task("Task 1")
        self.task_manager.add_task("Task 2")
        tasks = self.task_manager.get_all_tasks()
        
        self.assertIsInstance(tasks, list)
        self.assertEqual(len(tasks), 2)
        self.assertTrue(all(isinstance(task, Task) for task in tasks))


if __name__ == '__main__':
    unittest.main()