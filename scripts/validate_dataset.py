#!/usr/bin/env python3
"""
Simple dataset validation.
"""

from pathlib import Path

def main():
    dataset_path = "data/dataset.txt"
    
    if not Path(dataset_path).exists():
        print(f"❌ Dataset not found: {dataset_path}")
        return
    
    with open(dataset_path, 'r') as f:
        lines = f.readlines()
        
    print(f"📊 Dataset: {len(lines):,} lines")
    print(f"First line: {lines[0][:80]}...")
    print(f"Last line: {lines[-1][:80]}...")

if __name__ == "__main__":
    main()