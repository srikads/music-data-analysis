# src/ - Source Code Package

This directory contains the core Python package for the ListenBrainz Data Analysis project.

## 📁 Directory Structure

```
src/
├── __init__.py    # Package initialization and exports
└── etl.py         # ETL pipeline implementation
```

## 📄 File Descriptions

### `__init__.py`
**Purpose:** Python package initialization file

**Contents:**
- Package metadata (version, author)
- Main function exports for external use
- Package documentation string

**Exports:**
- `load_data_to_database` - Main ETL function

**Usage:**
```python
from src import load_data_to_database
# or
from src.etl import load_data_to_database
```

### `etl.py`
**Purpose:** Core ETL (Extract, Transform, Load) implementation

**Key Functions:**

#### `parse_timestamp(timestamp: int) -> str`
- Converts Unix timestamps to date strings
- Handles invalid timestamps gracefully
- Returns ISO format dates (YYYY-MM-DD)

#### `transform_record(record: dict) -> dict`
- Transforms raw JSON records to database schema
- Extracts nested metadata fields
- Normalizes data structure for consistent database insertion

#### `load_data_to_database(dataset_path: str, db_path: str, batch_size: int = 10000)`
- **Main ETL function** - idempotent data loading
- Creates optimized DuckDB database schema
- Processes JSON records in configurable batches
- Handles duplicates by skipping existing records
- Implements comprehensive error handling

**Database Schema Created:**
```sql
CREATE TABLE listens (
    id INTEGER PRIMARY KEY,
    user_name VARCHAR NOT NULL,
    artist_name VARCHAR,
    track_name VARCHAR,
    release_name VARCHAR,
    listened_at BIGINT NOT NULL,
    listened_at_date DATE NOT NULL,
    recording_msid VARCHAR,
    artist_msid VARCHAR,
    release_msid VARCHAR,
    spotify_id VARCHAR,
    isrc VARCHAR
);
```

**Indexes Created:**
- `idx_user_name` - For user-based queries
- `idx_listened_at_date` - For date-based analysis  
- `idx_artist_name` - For artist-based queries

## 🔧 Key Features

### Idempotent Design
- Detects existing records before insertion
- Skips duplicates based on (user_name, listened_at) combination
- Safe to run multiple times on same dataset

### Error Handling
- **JSON Parsing Errors:** Skips malformed lines with warning
- **Missing Fields:** Continues processing with default values
- **Database Errors:** Comprehensive exception handling with rollback
- **Memory Management:** Batch processing to handle large datasets

### Performance Optimizations
- **Batch Processing:** Configurable batch sizes (default: 10,000 records)
- **Pandas Integration:** Efficient DataFrame-based insertions
- **Strategic Indexing:** Optimized indexes for common query patterns
- **Memory Efficient:** Processes data in chunks to minimize RAM usage

## 📊 Data Transformation

### Input Format (JSON)
```json
{
    "user_name": "music_fan_123",
    "listened_at": 1551398400,
    "recording_msid": "abc-123-def",
    "track_metadata": {
        "artist_name": "Artist Name",
        "track_name": "Song Title",
        "release_name": "Album Name",
        "additional_info": {
            "artist_msid": "artist-123",
            "release_msid": "release-456",
            "spotify_id": "spotify-789",
            "isrc": "ISRC-CODE"
        }
    }
}
```

### Output Format (Database Record)
```python
{
    'user_name': 'music_fan_123',
    'artist_name': 'Artist Name',
    'track_name': 'Song Title',
    'release_name': 'Album Name',
    'listened_at': 1551398400,
    'listened_at_date': '2019-03-01',  # Derived from timestamp
    'recording_msid': 'abc-123-def',
    'artist_msid': 'artist-123',
    'release_msid': 'release-456',
    'spotify_id': 'spotify-789',
    'isrc': 'ISRC-CODE'
}
```

## 🚀 Usage Examples

### Basic Usage
```python
from src.etl import load_data_to_database

# Standard ETL execution
processed, skipped = load_data_to_database(
    dataset_path="data/dataset.txt",
    db_path="output/listenbrainz_data.db"
)

print(f"Processed: {processed}, Skipped: {skipped}")
```

### Advanced Usage
```python
# Custom batch size for memory management
processed, skipped = load_data_to_database(
    dataset_path="data/large_dataset.txt",
    db_path="output/custom.db",
    batch_size=5000  # Smaller batches for limited memory
)

# Multiple dataset processing
for dataset_file in ['data/dataset_1.txt', 'data/dataset_2.txt']:
    processed, skipped = load_data_to_database(
        dataset_path=dataset_file,
        db_path="output/combined.db"  # Same DB, will merge data
    )
```

### Direct Function Usage
```python
from src.etl import transform_record, parse_timestamp

# Transform individual records
raw_record = {...}  # JSON record
transformed = transform_record(raw_record)

# Parse timestamps
timestamp = 1551398400
date_str = parse_timestamp(timestamp)  # Returns "2019-03-01"
```

## 🔍 Logging and Monitoring

The ETL pipeline includes comprehensive logging:

```python
import logging
logging.basicConfig(level=logging.INFO)

# Will output progress information:
# INFO: Starting ETL: data/dataset.txt -> output/listenbrainz_data.db
# INFO: Found 0 existing records
# INFO: Processed 50000 lines...
# INFO: ETL completed: 847293 records inserted, 1234 skipped
```

## 🛠️ Development Notes

### Adding New Fields
To add new fields to the database schema:

1. **Update `transform_record()` function:**
```python
def transform_record(record: dict) -> dict:
    # ... existing code ...
    new_field = record.get('new_field', 'default_value')
    
    return {
        # ... existing fields ...
        'new_field': new_field
    }
```

2. **Update database schema in `load_data_to_database()`:**
```sql
CREATE TABLE IF NOT EXISTS listens (
    -- ... existing columns ...
    new_field VARCHAR
)
```

### Custom Transformations
Add custom data transformations:

```python
def custom_transform(value):
    """Custom transformation logic"""
    return processed_value

def transform_record(record: dict) -> dict:
    # Apply custom transformation
    processed_value = custom_transform(record.get('field'))
    
    return {
        'field': processed_value,
        # ... other fields ...
    }
```

This source package provides a robust, scalable foundation for processing ListenBrainz music data with enterprise-grade error handling and performance optimization.