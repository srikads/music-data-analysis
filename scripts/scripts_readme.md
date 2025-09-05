# scripts/ - Execution Scripts

This directory contains executable Python scripts for running the ListenBrainz Data Analysis pipeline components.

## 📁 Directory Structure

```
scripts/
├── run_script.py        # Main ETL pipeline execution
├── analysis.py          # Task #2 SQL analysis queries
├── validate_dataset.py  # Dataset validation utility
└── validate_db.py       # Database validation utility
```

## 📄 Script Descriptions

### `run_script.py` - Main ETL Pipeline
**Purpose:** Primary script to execute the complete ETL pipeline

**Functionality:**
- Validates dataset existence
- Creates output directory structure
- Executes ETL pipeline with timing and progress tracking
- Provides comprehensive success/failure reporting

**Usage:**
```bash
python scripts/run_script.py
```

**Output Example:**
```
🎵 ListenBrainz ETL Pipeline
✅ Completed in 45.23s
Processed: 847,293 records
Skipped: 1,234 duplicates
```

**Error Handling:**
- Missing dataset file detection
- Output directory creation
- Comprehensive exception catching
- Exit codes for automation (0=success, 1=failure)

---

### `analysis.py` - SQL Analysis Execution
**Purpose:** Executes all Task #2 analysis queries against the database

**Analysis Tasks:**
- **Task 2a:** Basic questions (top users, March 1st analysis, first songs)
- **Task 2b:** User behavior deep dive (top 3 days per user)
- **Task 2c:** Active users analysis (7-day rolling window)

**Usage:**
```bash
python scripts/analysis.py
```

**Prerequisites:**
- Database must exist at `output/listenbrainz_data.db`
- Run `run_script.py` first if database doesn't exist

**SQL Queries Executed:**

#### Task 2a Queries:
1. **Top 10 Users:**
   ```sql
   SELECT user_name, COUNT(*) as songs_listened
   FROM listens 
   GROUP BY user_name 
   ORDER BY songs_listened DESC
   LIMIT 10
   ```

2. **March 1st Users:**
   ```sql
   SELECT COUNT(DISTINCT user_name) as users_count
   FROM listens 
   WHERE listened_at_date = '2019-03-01'
   ```

3. **First Song per User:**
   ```sql
   WITH first_listens AS (
       SELECT 
           user_name,
           artist_name,
           track_name,
           listened_at_date,
           ROW_NUMBER() OVER (PARTITION BY user_name ORDER BY listened_at) as rn
       FROM listens
   )
   SELECT 
       user_name,
       track_name,
       artist_name,
       listened_at_date
   FROM first_listens 
   WHERE rn = 1
   ORDER BY user_name
   ```

#### Task 2b Query:
```sql
WITH daily_listens AS (
    SELECT 
        user_name,
        listened_at_date,
        COUNT(*) as number_of_listens
    FROM listens
    GROUP BY user_name, listened_at_date
),
ranked_days AS (
    SELECT 
        user_name,
        number_of_listens,
        listened_at_date as date,
        ROW_NUMBER() OVER (PARTITION BY user_name ORDER BY number_of_listens DESC) as rn
    FROM daily_listens
)
SELECT 
    user_name,
    number_of_listens,
    date
FROM ranked_days 
WHERE rn <= 3
ORDER BY user_name, number_of_listens DESC
```

#### Task 2c Query:
```sql
WITH date_range AS (
    SELECT DISTINCT listened_at_date as date
    FROM listens
    ORDER BY listened_at_date
),
daily_active_users AS (
    SELECT 
        dr.date,
        COUNT(DISTINCT l.user_name) as number_active_users
    FROM date_range dr
    LEFT JOIN listens l ON l.listened_at_date BETWEEN 
        DATE_SUB('day', 6, dr.date) AND dr.date
    GROUP BY dr.date
),
total_users AS (
    SELECT COUNT(DISTINCT user_name) as total_count FROM listens
)
SELECT 
    date,
    number_active_users,
    ROUND((number_active_users * 100.0 / total_count), 1) as percentage_active_users
FROM daily_active_users
CROSS JOIN total_users
ORDER BY date
```

---

### `validate_dataset.py` - Dataset Validation
**Purpose:** Quick validation and preview of the input dataset

**Functionality:**
- Checks dataset file existence
- Reports total line count
- Shows first and last line previews (truncated to 80 characters)

**Usage:**
```bash
python scripts/validate_dataset.py
```

**Output Example:**
```
📊 Dataset: 850,000 lines
First line: {"user_name": "music_lover_2019", "listened_at": 1551398400, "recording_msid...
Last line: {"user_name": "jazz_fan_42", "listened_at": 1551484800, "track_metadata": {...
```

**Use Cases:**
- Pre-ETL dataset verification
- Quick dataset statistics
- File integrity checks
- Development and debugging

---

### `validate_db.py` - Database Validation
**Purpose:** Comprehensive database validation and statistics

**Functionality:**
- Database existence verification
- Basic statistics (total records, unique users)
- Specific analysis (March 1st users count)
- Top users listing with listen counts

**Usage:**
```bash
python scripts/validate_db.py
```

**Output Example:**
```
🗄️  Database Stats:
Total records: 847,293
Unique users: 1,157
Users on March 1st, 2019: 892

👥 Top Users:
  music_lover_2019: 12,847
  indie_fan_42: 11,923
  jazz_enthusiast: 9,456
  rock_collector: 8,234
  classical_buff: 7,891
```

**Use Cases:**
- Post-ETL database verification
- Data quality checks
- Quick statistics for reporting
- Development validation

## 🚀 Execution Workflows

### Standard Workflow
```bash
# 1. Validate dataset (optional)
python scripts/validate_dataset.py

# 2. Run ETL pipeline
python scripts/run_script.py

# 3. Validate database (optional)
python scripts/validate_db.py

# 4. Run analysis
python scripts/analysis.py
```

### Development Workflow
```bash
# Quick iteration during development
python scripts/validate_dataset.py  # Check data
python scripts/run_script.py        # Process subset
python scripts/validate_db.py       # Verify results
python scripts/analysis.py          # Test queries
```

### Production Workflow
```bash
# Automated pipeline
python scripts/run_script.py && python scripts/analysis.py > results.txt
```

## 🔧 Configuration

### File Paths
All scripts use these standard paths:
- **Dataset:** `data/dataset.txt`
- **Database:** `output/listenbrainz_data.db`
- **Output:** `output/` directory

### Customization
To modify paths, edit the script files:

```python
# In run_script.py
dataset_path = "custom/path/dataset.txt"
db_path = "custom/output/database.db"

# In analysis.py
db_path = "custom/output/database.db"
```

## 🐛 Error Handling

### Common Error Scenarios

1. **Missing Dataset:**
   ```
   ❌ Dataset not found: data/dataset.txt
   ```
   **Solution:** Place dataset file in correct location

2. **Missing Database:**
   ```
   Error: Database not found at output/listenbrainz_data.db
   Please run the ingestion script first: python scripts/run_script.py
   ```
   **Solution:** Run ETL pipeline first

3. **Permission Errors:**
   ```
   PermissionError: [Errno 13] Permission denied
   ```
   **Solution:** Check file permissions or run with appropriate privileges

4. **Memory Errors:**
   ```
   MemoryError: Unable to allocate array
   ```
   **Solution:** Reduce batch size in `run_script.py`

### Exit Codes
- `0` - Success
- `1` - Error/Failure

Useful for automation and CI/CD pipelines:
```bash
python scripts/run_script.py
if [ $? -eq 0 ]; then
    echo "ETL succeeded, running analysis..."
    python scripts/analysis.py
else
    echo "ETL failed"
    exit 1
fi
```

## 🔍 Logging and Monitoring

### Log Levels
Scripts use Python's logging module:
- **INFO:** Progress updates and completion status
- **WARNING:** Skipped records or recoverable issues
- **ERROR:** Critical failures

### Custom Logging
Enable debug logging:
```bash
# Set environment variable
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python -c "
import logging
logging.basicConfig(level=logging.DEBUG)
exec(open('scripts/run_script.py').read())
"
```

## 🛠️ Development and Extension

### Adding New Scripts
Create new scripts following this pattern:

```python
#!/usr/bin/env python3
"""
Brief description of script purpose.
"""

import sys
import logging
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

def main():
    """Main script functionality."""
    logging.basicConfig(level=logging.INFO)
    
    try:
        # Script logic here
        print("✅ Script completed successfully")
        return 0
    except Exception as e:
        print(f"❌ Script failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
```

### Integration with CI/CD
Scripts are designed for automation:

```yaml
# GitHub Actions example
- name: Run ETL Pipeline
  run: |
    python scripts/run_script.py
    python scripts/validate_db.py
    python scripts/analysis.py > analysis_results.txt
```

This scripts directory provides a complete toolkit for managing the ListenBrainz data pipeline from initial validation through final analysis.