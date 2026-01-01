#!/usr/bin/env python3
"""
Command-line Todo Application

An interactive CLI application that allows users to manage their tasks.
Features include adding, viewing, updating, deleting, and marking tasks as complete.
All data is stored in-memory only.
"""

def main():
    """
    Main entry point for the Todo application.
    Initializes the application and starts the CLI menu loop.
    """
    print("Welcome to the Command-line Todo Application!")
    print("Loading application...")

    # Import here to avoid circular dependencies
    # Try relative import first (when run as module), then absolute import
    try:
        from .cli.menu import show_main_menu
    except ImportError:
        from cli.menu import show_main_menu

    # Start the main menu loop
    show_main_menu()


if __name__ == "__main__":
    main()