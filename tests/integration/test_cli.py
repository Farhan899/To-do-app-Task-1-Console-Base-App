"""
Integration tests for CLI interactions.
"""
import unittest
from unittest.mock import patch
from io import StringIO
import sys
from src.cli.menu import Menu


class TestCLIViewTasks(unittest.TestCase):
    def test_display_tasks_empty_list(self):
        """Integration test for viewing tasks when there are no tasks."""
        menu = Menu()
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            menu.handle_view_tasks()
            output = captured_output.getvalue()
            
            # Check that the appropriate message was displayed
            self.assertIn("No tasks found", output)
        finally:
            # Restore stdout
            sys.stdout = sys.__stdout__

    def test_display_tasks_with_tasks(self):
        """Integration test for viewing tasks when there are tasks."""
        menu = Menu()
        
        # Add a task
        menu.task_manager.add_task("Test Task", "Test Description")
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            menu.handle_view_tasks()
            output = captured_output.getvalue()
            
            # Check that the task was displayed
            self.assertIn("Test Task", output)
            self.assertIn("Test Description", output)
        finally:
            # Restore stdout
            sys.stdout = sys.__stdout__

    def test_cli_flow_add_and_view_task(self):
        """Integration test for adding a task and then viewing it."""
        menu = Menu()
        
        # Add a task
        with patch('builtins.input', side_effect=['Test Task Title', 'Test Description']):
            # Capture printed output during task addition
            captured_output = StringIO()
            sys.stdout = captured_output
            
            try:
                menu.handle_add_task()
                output = captured_output.getvalue()
                
                # Verify task was added
                self.assertIn("Task added successfully", output)
            finally:
                sys.stdout = sys.__stdout__
        
        # Now view tasks
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            menu.handle_view_tasks()
            output = captured_output.getvalue()
            
            # Check that our task appears in the list
            self.assertIn("Test Task Title", output)
        finally:
            # Restore stdout
            sys.stdout = sys.__stdout__


if __name__ == '__main__':
    unittest.main()