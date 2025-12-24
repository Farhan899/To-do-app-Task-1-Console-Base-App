"""
Additional unit tests covering error cases for the to-do application.
"""
import unittest
from src.services.task_manager import TaskManager


class TestTaskManagerErrorCases(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.task_manager = TaskManager()

    def test_add_task_with_invalid_title_empty(self):
        """Test adding a task with an empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.task_manager.add_task("")

    def test_add_task_with_invalid_title_whitespace_only(self):
        """Test adding a task with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            self.task_manager.add_task("   ")

    def test_add_task_with_invalid_title_too_long(self):
        """Test adding a task with title exceeding 200 chars raises ValueError."""
        with self.assertRaises(ValueError):
            self.task_manager.add_task("A" * 201)

    def test_add_task_with_description_too_long(self):
        """Test adding a task with description exceeding 1000 chars raises ValueError."""
        with self.assertRaises(ValueError):
            self.task_manager.add_task("Valid Title", "A" * 1001)

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist returns False."""
        result = self.task_manager.update_task(999, "New Title")
        self.assertFalse(result)

    def test_update_task_with_invalid_data(self):
        """Test updating a task with invalid data returns False."""
        task_id = self.task_manager.add_task("Test Title")
        result = self.task_manager.update_task(task_id, "A" * 201)  # Too long title
        self.assertFalse(result)

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist returns False."""
        result = self.task_manager.delete_task(999)
        self.assertFalse(result)

    def test_toggle_nonexistent_task(self):
        """Test toggling a task that doesn't exist returns False."""
        result = self.task_manager.toggle_task_status(999)
        self.assertFalse(result)

    def test_get_nonexistent_task(self):
        """Test getting a task that doesn't exist returns None."""
        task = self.task_manager.get_task_by_id(999)
        self.assertIsNone(task)


if __name__ == '__main__':
    unittest.main()