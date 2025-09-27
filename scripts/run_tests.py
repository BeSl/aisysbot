#!/usr/bin/env python3
"""
Script to run tests for the Telegram Bot Assistant.
"""

import sys
import os
import subprocess

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))


def run_tests():
    """Run all tests for the application."""
    try:
        print("Running tests for Telegram Bot Assistant")
        
        # Change to project root directory
        project_root = os.path.join(os.path.dirname(__file__), '..')
        os.chdir(project_root)
        
        # Run pytest
        result = subprocess.run([
            sys.executable, '-m', 'pytest', 
            'tests/', 
            '-v', 
            '--tb=short'
        ], capture_output=True, text=True)
        
        # Print output
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        
        # Check result
        if result.returncode == 0:
            print("All tests passed successfully!")
        else:
            print("Some tests failed!")
            sys.exit(result.returncode)
            
    except Exception as e:
        print(f"Error running tests: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    run_tests()