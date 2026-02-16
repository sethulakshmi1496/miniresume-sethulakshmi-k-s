#!/usr/bin/env python
"""
This script serves as the main entry point to run the Django mini resume application.
It wraps the Django management command to start the server.
"""
import os
import sys

def main():
    """Run the Django development server."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miniresume.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    # Check if arguments are provided, otherwise default to runserver 0.0.0.0:8000
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
        sys.argv.append('0.0.0.0:8000')
        
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
