#!/usr/bin/env python3
"""
Main application entry point for the to-do list application.
"""
from src.cli.menu import Menu


def main():
    """
    Main function to run the to-do application.
    """
    try:
        # Initialize and run the menu system
        # This connects the UI (CLI) to the service layer (TaskManager)
        menu = Menu()
        menu.run()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()