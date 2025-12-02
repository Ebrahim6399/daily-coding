"""Day 1: Count lines in files"""
import os

def count_lines(filename):
    """Count lines in a file"""
    with open(filename, 'r') as f:
        return len(f.readlines())

if __name__ == "__main__":
    # Count lines in this script
    lines = count_lines(__file__)
    print(f"This script has {lines} lines")
