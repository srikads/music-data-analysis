#!/usr/bin/env python3
"""
Simple ETL pipeline execution.
"""

import sys
import logging
import time
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.etl import load_data_to_database


def main():
    """Run ETL pipeline."""
    # Simple logging
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    
    dataset_path = "data/dataset.txt"
    db_path = "output/listenbrainz_data.db"
    
    # Check dataset exists
    if not Path(dataset_path).exists():
        print(f"❌ Dataset not found: {dataset_path}")
        return 1
    
    # Create output directory
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    
    print("🎵 ListenBrainz ETL Pipeline")
    
    try:
        start_time = time.time()
        processed, skipped = load_data_to_database(dataset_path, db_path)
        duration = time.time() - start_time
        
        print(f"✅ Completed in {duration:.2f}s")
        print(f"Processed: {processed:,} records")
        if skipped > 0:
            print(f"Skipped: {skipped:,} duplicates")
        
    except Exception as e:
        print(f"❌ Failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())