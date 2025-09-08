# ListenBrainz Music Data Analysis

A comprehensive Python ETL pipeline for ingesting and analyzing ListenBrainz music listening data using DuckDB.

## 📋 Overview

This project processes ListenBrainz music listening data exported from Spotify, loads it into a DuckDB database, and performs various analytical queries to understand user behavior and listening patterns.

**Key Features:**
- ETL pipeline with duplicate handling
- Optimized DuckDB database schema with indexes
- Comprehensive data analysis with SQL queries
- Cross-platform Python implementation
- Robust error handling and logging

## 🚀 Quick Start

```bash
# Set up project (see INSTALLATION.md for detailed setup)
git clone [repository-url] && cd music-data-analysis
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Place dataset.txt in data/ directory
mkdir -p data && cp /path/to/your/dataset.txt data/

# Run analysis
python3 scripts/run_script.py && python3 scripts/data_analysis.py
```

## 📁 Project Structure

```
music-data-analysis/
├── src/
│   ├── __init__.py          # Package initialization
│   └── etl.py               # ETL pipeline implementation
├── scripts/
│   ├── run_script.py        # Main ETL execution script
│   ├── data_analysis.py     # Task #2 SQL analysis queries
│   ├── validate_dataset.py  # Dataset validation utility
│   └── validate_db.py       # Database validation utility
├── data/
│   └── dataset.txt          # ListenBrainz dataset (place here)
├── dataset/
│   └── data_readme.md       # Dataset documentation
├── output/                  # Generated database files
├── requirements.txt         # Python dependencies
├── INSTALLATION.md          # Detailed installation guide
├── DATASET_CHARACTERISTICS.md # Dataset analysis and statistics
├── ASSUMPTIONS.md           # Project assumptions and limitations
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 📊 Dataset Setup

1. **Download the dataset** from the provided Google Drive link
2. **Place the dataset file** in the `data/` directory as `dataset.txt`
3. **Verify dataset**:
   ```bash
   python scripts/validate_dataset.py
   ```

## 🔧 Usage

### Step 1: Run ETL Pipeline (Task #1)

Execute the data ingestion pipeline:

```bash
python3 scripts/run_script.py
```

**Code Implementation** (`scripts/run_script.py:48-56`):
```python
try:
    start_time = time.time()
    processed, skipped = load_data_to_database(dataset_path, db_path)
    duration = time.time() - start_time
    
    print(f"SUCCESS: Completed in {duration:.2f}s")
    print(f"Processed: {processed:,} records")
    if skipped > 0:
        print(f"Skipped: {skipped:,} duplicates")
```

**Core ETL Transformation** (`src/etl.py:30-63`):
```python
def transform_record(record: dict) -> dict:
    """Transform raw JSON record to database format."""
    user_name = record.get('user_name', '')
    listened_at = record.get('listened_at', 0)
    recording_msid = record.get('recording_msid', '')
    
    # Extract track metadata
    track_metadata = record.get('track_metadata', {})
    artist_name = track_metadata.get('artist_name', '')
    track_name = track_metadata.get('track_name', '')
    release_name = track_metadata.get('release_name', '')
    
    # Extract additional info
    additional_info = track_metadata.get('additional_info', {})
    artist_msid = additional_info.get('artist_msid', '')
    release_msid = additional_info.get('release_msid', '')
    spotify_id = additional_info.get('spotify_id', '')
    isrc = additional_info.get('isrc', '')
    
    return {
        'user_name': user_name,
        'artist_name': artist_name,
        'track_name': track_name,
        'release_name': release_name,
        'listened_at': listened_at,
        'listened_at_date': parse_timestamp(listened_at),
        'recording_msid': recording_msid,
        'artist_msid': artist_msid,
        'release_msid': release_msid,
        'spotify_id': spotify_id,
        'isrc': isrc
    }
```

This ETL process:
- Reads JSON dataset line by line with batch processing
- Transforms records using the above `transform_record()` function
- Creates DuckDB database with optimized schema and indexes
- Handles duplicates and errors gracefully
- Provides detailed progress tracking and statistics

**Expected Output:**
```
ListenBrainz ETL Pipeline
SUCCESS: Completed in 14.61s
Processed: 325,908 records
Skipped: 7,126 duplicates
```

### Step 2: Run Analysis Queries (Task #2)

Execute all analytical queries:

```bash
python scripts/data_analysis.py
```

#### Task 2a: Basic Questions

**Code Implementation** (`scripts/data_analysis.py:77-120`):

1. **Top 10 Users Query:**
```python
top_users = conn.execute("""
    SELECT user_name, COUNT(*) as songs_listened
    FROM listens
    GROUP BY user_name
    ORDER BY songs_listened DESC
    LIMIT 10
""").fetchdf()
```

2. **March 1st Users Query:**
```python
march_1st_count = conn.execute("""
    SELECT COUNT(DISTINCT user_name) as users_count
    FROM listens
    WHERE listened_at_date = '2019-03-01'
""").fetchone()[0]
```

3. **First Song per User Query:**
```python
first_songs = conn.execute("""
    WITH first_listens AS (
        SELECT
            user_name, artist_name, track_name, listened_at_date,
            ROW_NUMBER() OVER (PARTITION BY user_name ORDER BY listened_at) as rn
        FROM listens
    )
    SELECT user_name, track_name, artist_name, listened_at_date
    FROM first_listens WHERE rn = 1
    ORDER BY user_name
""").fetchdf()
```

#### Task 2b: Top 3 Days per User

**Code Implementation** (`scripts/data_analysis.py:127-152`):
```python
top_days = conn.execute("""
    WITH daily_listens AS (
        SELECT user_name, listened_at_date, COUNT(*) as number_of_listens
        FROM listens GROUP BY user_name, listened_at_date
    ),
    ranked_days AS (
        SELECT user_name, number_of_listens, listened_at_date as date,
               ROW_NUMBER() OVER (PARTITION BY user_name ORDER BY number_of_listens DESC) as rn
        FROM daily_listens
    )
    SELECT user_name, number_of_listens, date
    FROM ranked_days WHERE rn <= 3
    ORDER BY user_name, number_of_listens DESC
""").fetchdf()
```

#### Task 2c: Daily Active Users (7-day Rolling Window)

**Code Implementation** (`scripts/data_analysis.py:159-184`):
```python
active_users = conn.execute("""
    WITH date_range AS (
        SELECT DISTINCT listened_at_date as date FROM listens ORDER BY listened_at_date
    ),
    daily_active_users AS (
        SELECT dr.date, COUNT(DISTINCT l.user_name) as number_active_users
        FROM date_range dr
        LEFT JOIN listens l ON l.listened_at_date BETWEEN 
            (dr.date - INTERVAL 6 DAY) AND dr.date
        GROUP BY dr.date
    ),
    total_users AS (
        SELECT COUNT(DISTINCT user_name) as total_count FROM listens
    )
    SELECT date, number_active_users,
           ROUND((number_active_users * 100.0 / total_count), 1) as percentage_active_users
    FROM daily_active_users CROSS JOIN total_users ORDER BY date
""").fetchdf()
```

## 📈 Analysis Results

### Task 2a: Basic Questions

**1. Top 10 Users by Songs Listened:**
```
     user_name  songs_listened
           hds           46781
       Groschi           14959
 Silent Singer           12836
6d6f7274686f6e           11541
         phdnk           11433
      reverbel            8398
    Claps Hydra            8318
      cimualte            7356
InvincibleAsia            6684
         inhji            6349
```

**2. Users Active on March 1st, 2019:**
```
Users on March 1st: 76 out of 202 total users
```

**3. First Song per User (Sample):**
```
            user_name                                track_name                    artist_name listened_at_date
       6d6f7274686f6e                        The Leper Affinity                          Opeth       2019-01-01
        Adsky_traktor              Сердце с долгом разлучается              Константин Беляев       2019-01-01
            AllSparks                                     Fever                      Balthazar       2019-01-02
         AlwinHummels                          Geef me je angst                   Andre Hazes       2019-02-24
                Arcor                           Exsultate Justi                  John Williams       2019-01-01
```

### Key Insights

- **Most Active User:** `hds` with 46,781 songs listened (over 14% of total listens)
- **Peak Activity:** 76 users (37.6% of all users) were active on March 1st, 2019
- **User Engagement:** Daily active users range from 35.6% to 76.7% using 7-day rolling window
- **Data Quality:** 325,908 valid records processed with 7,126 duplicates detected and skipped
- **International Users:** Dataset includes users with diverse musical tastes (Cyrillic, Japanese, English content)

## 🗄️ Database Schema

The `listens` table structure:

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

**Indexes:**
- `idx_user_name` on `user_name`
- `idx_listened_at_date` on `listened_at_date`
- `idx_artist_name` on `artist_name`

## 🛠️ Development

### Running Individual Components

```bash
# Run ETL only
python scripts/run_script.py

# Run analysis only
python scripts/data_analysis.py

# Validate dataset
python scripts/validate_dataset.py

# Validate database
python scripts/validate_db.py
```

### Using as Python Package

```python
from src.etl import load_data_to_database

# Run ETL programmatically
processed, skipped = load_data_to_database(
    dataset_path="data/dataset.txt",
    db_path="output/my_database.db",
    batch_size=10000
)
```

## 📁 Directory Details

### src/ - Source Code Package

Contains the core ETL implementation:

- **`etl.py`** - Main ETL pipeline with functions:
  - `load_data_to_database()` - Main ETL function with idempotent data loading
  - `transform_record()` - Transforms raw JSON records to database schema
  - `parse_timestamp()` - Converts Unix timestamps to date strings

Key features:
- Batch processing (configurable batch sizes, default: 10,000 records)
- Comprehensive error handling for JSON parsing and database operations
- Strategic indexing for optimal query performance

### scripts/ - Execution Scripts

Contains executable Python scripts:

- **`run_script.py`** - Main ETL pipeline execution with timing and progress tracking
- **`data_analysis.py`** - Executes all Task #2 SQL analysis queries
- **`validate_dataset.py`** - Quick dataset validation and preview
- **`validate_db.py`** - Database validation and statistics

### data/ - Dataset Directory

Input data storage location:
- Place `dataset.txt` (NDJSON format) here for processing
- Contains ListenBrainz music listening records
- File should be UTF-8 encoded with one JSON record per line

## 📝 Dependencies

- **duckdb>=0.9.3**: High-performance analytical database
- **pandas>=2.2.0**: Data manipulation and analysis
- **python-dotenv==1.0.0**: Environment variable management

## ⚠️ Troubleshooting

### Common Issues

1. **Dataset Not Found**:
   ```
   ❌ Dataset not found: data/dataset.txt
   ```
   **Solution:** Place dataset file in `data/` directory

2. **Missing Database**:
   ```
   Error: Database not found at output/listenbrainz_data.db
   ```
   **Solution:** Run `python scripts/run_script.py` first

3. **Memory Issues**:
   ```
   MemoryError: Unable to allocate array
   ```
   **Solution:** Reduce batch size in `scripts/run_script.py`

4. **Permission Issues**:
   ```bash
   chmod +x scripts/*.py
   chmod 644 data/dataset.txt
   ```

### General Troubleshooting

- **Database locked errors**: Ensure no other processes are using the database
- **Import errors**: Verify all dependencies are installed: `pip list`
- **Path issues**: Run scripts from the project root directory

For detailed installation instructions, see [INSTALLATION.md](INSTALLATION.md).
For comprehensive dataset information, see [DATASET_CHARACTERISTICS.md](DATASET_CHARACTERISTICS.md).
For project assumptions and limitations, see [ASSUMPTIONS.md](ASSUMPTIONS.md).

---

**Need Help?** Check the troubleshooting section above or review the error messages for specific guidance."# music-data-analysis" 
