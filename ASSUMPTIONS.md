# Project Assumptions

This document outlines the key assumptions made in the ListenBrainz Music Data Analysis project. Understanding these assumptions is crucial for proper interpretation of results and potential modifications.

## Data Format Assumptions

### JSON Structure Assumptions
- **Consistent Schema**: All records follow the expected ListenBrainz JSON schema with nested `track_metadata` and `additional_info` objects
- **Required Fields**: Every record contains `user_name`, `listened_at`, and `recording_msid` fields
- **Field Types**: 
  - `listened_at` is always an integer Unix timestamp
  - `user_name` is a non-empty string
  - Metadata fields are strings or null values

**Code Evidence** (`src/etl.py:125-130`):
```python
# Skip if required fields missing or invalid
if (not transformed['user_name'] or
    transformed['listened_at'] is None or
    not isinstance(transformed['listened_at'], (int, float)) or
    transformed['listened_at'] < 0):
    continue
```

### Data Quality Assumptions
- **UTF-8 Encoding**: All text data is properly UTF-8 encoded
- **Valid JSON**: Each line contains well-formed JSON (invalid lines are skipped)
- **Reasonable Timestamps**: All `listened_at` values are positive Unix timestamps representing realistic dates
- **Default Value Handling**: Missing optional fields can be safely defaulted to empty strings or null

**Code Evidence** (`src/etl.py:14-27`):
```python
def parse_timestamp(timestamp) -> str:
    try:
        return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d')
    except (ValueError, OSError, TypeError):
        return "1970-01-01"  # Default fallback date
```

## Database and Storage Assumptions

### Duplicate Detection Logic
- **Uniqueness Key**: Records are considered duplicates if they have the same `(user_name, listened_at)` combination
- **Idempotent Assumption**: Users cannot listen to multiple different songs at the exact same Unix timestamp
- **Storage Efficiency**: Duplicate detection is more important than preserving potential edge cases

**Code Evidence** (`src/etl.py:132-136`):
```python
# Check for duplicates
record_key = (transformed['user_name'], transformed['listened_at'])
if record_key in existing_records:
    skipped_count += 1
    continue
```

### Database Schema Assumptions
- **SQLite Compatibility**: The database engine supports standard SQL features including window functions, CTEs, and date arithmetic
- **Storage Capacity**: Local storage can handle the full dataset (typically 200MB-2GB)
- **Memory Usage**: Available RAM can handle batch processing (default 10,000 records per batch)

## Analysis Query Assumptions

### Temporal Analysis Assumptions
- **Timezone Agnostic**: All timestamps are treated in the same timezone (no timezone conversion performed)
- **Date Boundary Logic**: Daily analysis uses calendar dates derived from Unix timestamps without timezone considerations
- **Rolling Window Logic**: 7-day rolling window includes the current day plus 6 previous days

**Code Evidence** (`scripts/data_analysis.py:170-172`):
```python
LEFT JOIN listens l ON l.listened_at_date BETWEEN 
    (dr.date - INTERVAL 6 DAY) AND dr.date
```

### User Behavior Assumptions
- **Active User Definition**: A user is "active" on a given day if they have at least one listen within the 7-day window ending on that day
- **First Song Logic**: The "first song" for each user is determined by the earliest `listened_at` timestamp
- **User Identity Stability**: User names are stable identifiers (no account merging/splitting considered)

### Statistical Assumptions
- **Population Representation**: The dataset represents a meaningful sample of music listening behavior
- **Temporal Consistency**: Listening patterns within the dataset timeframe are representative of broader behavior
- **No Data Bias**: Missing data is assumed to be random rather than systematic

## Technical Infrastructure Assumptions

### Performance Assumptions
- **Single-Machine Processing**: All processing occurs on a single machine (no distributed computing)
- **Memory Constraints**: Dataset can be processed in configurable batches to fit available memory
- **I/O Performance**: Local file system provides adequate read/write performance for the dataset size

### Environment Assumptions
- **Python Version**: Python 3.8+ with standard library availability
- **Package Dependencies**: Required packages (duckdb, pandas, python-dotenv) are available and compatible
- **File System Access**: Read/write access to local directories for data, output, and temporary files
- **Console Output**: Terminal supports basic text output (with fallback handling for Unicode issues)

**Code Evidence** (`scripts/data_analysis.py:23-34`):
```python
def safe_print(text):
    """Safely print text, handling Unicode issues on Windows."""
    try:
        print(text)
    except UnicodeEncodeError:
        # Fallback: replace problematic characters
        safe_text = text.encode('utf-8', errors='replace').decode('utf-8')
        print(safe_text)
```

## Business Logic Assumptions

### Analysis Scope Assumptions
- **Listening Completeness**: All recorded listens represent completed song plays (no partial listens)
- **User Privacy**: User names are already anonymized or pseudonymized appropriately
- **Data Retention**: Historical listening data is accurate and complete within the covered time period

### Reporting Assumptions
- **Top N Analysis**: Top 10 users and top 3 days provide meaningful insights into user behavior
- **Percentage Calculations**: Active user percentages are meaningful when calculated against total unique users
- **Ranking Stability**: Rankings based on listen counts provide stable and interpretable results

## Error Handling Assumptions

### Graceful Degradation
- **Partial Failures**: Invalid records can be skipped without affecting overall analysis validity
- **Missing Fields**: Analysis can proceed with incomplete data using reasonable defaults
- **Encoding Issues**: Text encoding problems can be handled with fallback mechanisms

### Data Validation
- **Reasonable Bounds**: Timestamp validation assumes dates between 1970 and reasonable future dates
- **String Length**: User names, artist names, and track names have reasonable length limits
- **Null Handling**: Database queries handle null values appropriately without special processing

## Limitations and Trade-offs

### Known Limitations
- **Timezone Handling**: No timezone conversion or DST handling (all times treated as UTC-equivalent)
- **Cultural Context**: No handling of different date formats or cultural listening patterns
- **Scale Limitations**: Designed for datasets up to ~2GB (may need modification for larger datasets)
- **Real-time Processing**: Not designed for streaming or real-time data processing

### Conscious Trade-offs
- **Accuracy vs. Performance**: Duplicate detection prioritizes performance over handling edge cases
- **Memory vs. Speed**: Batch processing trades some speed for memory efficiency
- **Completeness vs. Robustness**: Invalid data is skipped rather than attempting complex repair

## Validation and Testing Assumptions

### Data Validation
- **Sample Representativeness**: Analysis of subset samples (like first 200k records) represents overall dataset characteristics
- **Statistical Significance**: Dataset size provides sufficient statistical power for meaningful analysis
- **Temporal Coverage**: The covered time period (Q1 2019) provides representative listening patterns

## When to Review These Assumptions

These assumptions should be reviewed when:
- Applying this pipeline to different datasets
- Modifying analysis requirements
- Scaling to larger data volumes
- Integrating with different systems or databases
- Working with datasets from different time periods or geographic regions
- Changing the definition of "active users" or other business metrics

## Impact on Results

Understanding these assumptions helps interpret results correctly:
- User activity percentages are calculated against the specific user base in this dataset
- Temporal analysis reflects patterns within the Q1 2019 timeframe
- Duplicate detection may affect total listen counts
- Missing data handling may impact completeness metrics