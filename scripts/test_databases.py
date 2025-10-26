#!/usr/bin/env python3
"""
Test script to verify all database JSON files load correctly.
Checks for file existence, valid JSON, and reports entry counts.
"""

import json
from pathlib import Path


def test_database_file(filepath):
    """
    Test loading a single database JSON file.
    Returns (success, entry_count, error_message)
    """
    try:
        if not filepath.exists():
            return False, 0, f"File not found: {filepath}"
        
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if not isinstance(data, dict):
            return False, 0, f"Invalid format: expected JSON object, got {type(data).__name__}"
        
        entry_count = len(data)
        return True, entry_count, None
        
    except json.JSONDecodeError as e:
        return False, 0, f"JSON parsing error: {e}"
    except Exception as e:
        return False, 0, f"Error loading file: {e}"


def main():
    """Test all database files."""
    
    # Define database files to test
    db_dir = Path("databases")
    database_files = [
        "hand_rankings.json",
        "preflop_ranges.json",
        "postflop_equity.json",
        "pot_odds.json"
    ]
    
    print("Testing database files...\n")
    
    all_success = True
    results = []
    
    # Test each database file
    for filename in database_files:
        filepath = db_dir / filename
        success, count, error = test_database_file(filepath)
        
        if success:
            print(f"✓ {filename}: {count} entries loaded")
            results.append((filename, count))
        else:
            print(f"✗ {filename}: {error}")
            all_success = False
    
    # Print final summary
    print()
    if all_success:
        print("✓ All database files loaded successfully.")
        print(f"\nTotal entries across all databases: {sum(count for _, count in results)}")
    else:
        print("✗ Some database files failed to load. Please check errors above.")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
