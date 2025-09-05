#!/usr/bin/env python3
"""
Simple dataset validation.
"""

import sys
from pathlib import Path

# Force UTF-8 output with better error handling
if sys.platform.startswith('win'):
    import codecs
    import io
    # Use a more robust UTF-8 wrapper
    sys.stdout = io.TextIOWrapper(
        sys.stdout.buffer,
        encoding='utf-8',
        errors='replace',
        newline='',
        line_buffering=True
    )

def main():
    dataset_path = "data/dataset.txt"

    if not Path(dataset_path).exists():
        print(f"ERROR: Dataset not found: {dataset_path}")
        return

    with open(dataset_path, 'r') as f:
        lines = f.readlines()

    print(f"Dataset: {len(lines):,} lines")
    print(f"First line: {lines[0][:80]}...")
    print(f"Last line: {lines[-1][:80]}...")

if __name__ == "__main__":
    main()
