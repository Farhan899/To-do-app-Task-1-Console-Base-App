"""
Unit tests for the Task model.
"""
import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    def test_task_creation_valid(self):
        """Test creating a Task with valid parameters."""
        task = Task(1, "Test Title", "Test Description", False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)

    def test_task_creation_minimal(self):
        """Test creating a Task with minimal parameters."""
        task = Task(1, "Test Title")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_task_title_validation_empty(self):
        """Test that empty title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "")

    def test_task_title_validation_whitespace_only(self):
        """Test that whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "   ")

    def test_task_title_validation_length_min(self):
        """Test that title with 1 character is valid."""
        task = Task(1, "A")
        self.assertEqual(task.title, "A")

    def test_task_title_validation_length_max(self):
        """Test that title with 200 characters is valid."""
        long_title = "A" * 200
        task = Task(1, long_title)
        self.assertEqual(task.title, long_title)

    def test_task_title_validation_too_long(self):
        """Test that title with more than 200 characters raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "A" * 201)

    def test_task_description_validation_too_long(self):
        """Test that description with more than 1000 characters raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "Valid Title", "A" * 1001)

    def test_task_str_representation(self):
        """Test string representation of the task."""
        task = Task(1, "Test Title", "Test Description", False)
        self.assertEqual(str(task), "○ [1] Test Title")

        task.completed = True
        self.assertEqual(str(task), "✓ [1] Test Title")

    def test_task_repr_representation(self):
        """Test developer-friendly representation of the task."""
        task = Task(1, "Test Title", "Test Description", False)
        expected = "Task(id=1, title='Test Title', description='Test Description', completed=False)"
        self.assertEqual(repr(task), expected)


if __name__ == '__main__':
    unittest.main()