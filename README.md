# ListenBrainz Music Data Analysis

A comprehensive Python ETL pipeline for ingesting and analyzing ListenBrainz music listening data using DuckDB.

## 📋 Overview

This project processes ListenBrainz music listening data exported from Spotify, loads it into a DuckDB database, and performs various analytical queries to understand user behavior and listening patterns.

**Key Features:**
- Idempotent ETL pipeline with duplicate handling
- Optimized DuckDB database schema with indexes
- Comprehensive data analysis with SQL queries
- Cross-platform Python implementation
- Robust error handling and logging

## 🚀 Quick Start

### TL;DR for macOS Users

```bash
# Install prerequisites
brew install python

# Set up project
git clone [repository-url] && cd music-data-analysis
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Place dataset.txt in data/ directory
mkdir -p data && cp /path/to/your/dataset.txt data/

# Run analysis
python3 scripts/run_script.py && python3 scripts/analysis.py
```

### Prerequisites

- **Python 3.8+** (recommended: Python 3.9 or higher)
- **pip** package manager
- **Homebrew** (for macOS users)

### Installation

#### On macOS

1. **Install Python 3.8+** (if not already installed):
   ```bash
   # Check if Python is already installed
   python3 --version
   
   # Using Homebrew (recommended)
   brew install python
   
   # Or download from python.org
   # https://www.python.org/downloads/macos/
   ```

2. **Install Homebrew** (if not already installed):
   ```bash
   # Install Homebrew package manager
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

3. **Clone/Download the project** and navigate to directory:
   ```bash
   # Clone the repository (if using git)
   git clone [repository-url]
   cd music-data-analysis
   
   # Or if downloaded as ZIP, extract and navigate
   cd path/to/music-data-analysis
   ```

4. **Create and activate virtual environment** (strongly recommended):
   ```bash
   # Create virtual environment
   python3 -m venv .venv
   
   # Activate virtual environment
   source .venv/bin/activate
   
   # Verify activation (should show (.venv) in terminal prompt)
   which python
   ```

5. **Install dependencies**:
   ```bash
   # Upgrade pip to latest version
   pip install --upgrade pip
   
   # Install project dependencies
   pip install -r requirements.txt
   
   # Verify installation
   pip list
   ```

6. **Download and place the dataset**:
   ```bash
   # Create data directory if it doesn't exist
   mkdir -p data
   
   # Place your dataset.txt file in the data directory
   # The file should be named exactly: data/dataset.txt
   ls -la data/dataset.txt  # Verify file exists
   ```

#### On Windows

1. **Install Python** from [python.org](https://www.python.org/downloads/)
2. **Open Command Prompt or PowerShell** and navigate to project directory
3. **Create and activate virtual environment**:
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```
4. **Install dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```

#### On Linux (Ubuntu/Debian)

1. **Install Python and pip**:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv
   ```
2. **Follow the same steps as macOS** above

## 📁 Project Structure

```
music-data-analysis/
├── src/
│   ├── __init__.py          # Package initialization
│   └── etl.py               # ETL pipeline implementation
├── scripts/
│   ├── run_script.py        # Main ETL execution script
│   ├── analysis.py          # Task #2 SQL analysis queries
│   ├── validate_dataset.py  # Dataset validation utility
│   └── validate_db.py       # Database validation utility
├── data/
│   └── dataset.txt          # ListenBrainz dataset (place here)
├── output/                  # Generated database files
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 📊 Dataset Setup

1. **Download the dataset** from the provided Google Drive link
2. **Place the dataset file** in the `data/` directory as `dataset.txt`
3. **Verify dataset** (optional):
   ```bash
   python scripts/validate_dataset.py
   ```

## 🔧 Usage

### Quick Start for macOS

```bash
# Ensure virtual environment is activated
source .venv/bin/activate

# Verify dataset is in place
ls -la data/dataset.txt

# Run complete analysis pipeline
python3 scripts/run_script.py    # Step 1: ETL Pipeline
python3 scripts/analysis.py      # Step 2: Run Analysis

# Optional validation
python3 scripts/validate_dataset.py
python3 scripts/validate_db.py
```

### Step 1: Run ETL Pipeline (Task #1)

Execute the data ingestion pipeline:

```bash
# Run the complete ETL process (macOS/Linux)
python3 scripts/run_script.py

# Alternative for some systems
python scripts/run_script.py
```

This will:
- Read the JSON dataset file
- Create an optimized DuckDB database
- Load data with duplicate detection
- Create indexes for query performance
- Generate database in `output/listenbrainz_data.db`

**Expected Output:**
```
ListenBrainz ETL Pipeline
SUCCESS: Completed in 14.61s
Processed: 325,908 records
Skipped: 7,126 duplicates
```

**Database Summary:**
```
Database Stats:
Total records: 325,908
Unique users: 202
Users on March 1st, 2019: 76
```

### Step 2: Validate Database (Optional)

Verify the database was created successfully:

```bash
python scripts/validate_db.py
```

### Step 3: Run Analysis Queries (Task #2)

Execute all analytical queries:

```bash
python scripts/analysis.py
```

This will run:
- **Task 2a**: Basic questions (top users, March 1st analysis, first songs)
- **Task 2b**: Top 3 listening days per user
- **Task 2c**: Daily active users with 7-day rolling window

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

### Task 2b: User Behavior Deep Dive

**Top 3 listening days per user (Sample):**
```
     user_name  number_of_listens        date
6d6f7274686f6e                592  2019-01-13
6d6f7274686f6e                424  2019-01-12
6d6f7274686f6e                378  2019-01-14
  Adsky_traktor                 38  2019-01-06
  Adsky_traktor                 36  2019-01-05
  Adsky_traktor                 34  2019-01-04
      AllSparks                 49  2019-01-03
      AllSparks                 47  2019-01-04
      AllSparks                 42  2019-01-05
```

### Task 2c: Active Users Analysis

**Daily active users with 7-day rolling window (Sample):**
```
Showing first 10 and last 10 days (Total: 119 days)

First 10 days:
        date  number_active_users  percentage_active_users
  2019-01-01                   79                     39.1
  2019-01-02                  112                     55.4
  2019-01-03                  125                     61.9
  2019-01-04                  133                     65.8
  2019-01-05                  140                     69.3
  2019-01-06                  144                     71.3
  2019-01-07                  148                     73.3
  2019-01-08                  150                     74.3
  2019-01-09                  153                     75.7
  2019-01-10                  155                     76.7

Last 10 days:
        date  number_active_users  percentage_active_users
  2019-04-19                   83                     41.1
  2019-04-20                   82                     40.6
  2019-04-21                   81                     40.1
  2019-04-22                   79                     39.1
  2019-04-23                   78                     38.6
  2019-04-24                   77                     38.1
  2019-04-25                   76                     37.6
  2019-04-26                   75                     37.1
  2019-04-27                   73                     36.1
  2019-04-28                   72                     35.6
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

## 🔄 Idempotent Design

The ETL pipeline is designed to be idempotent:
- **Duplicate Detection**: Skips records with existing (user_name, listened_at) combinations
- **Error Handling**: Continues processing despite invalid JSON or missing fields
- **Resumable**: Can be run multiple times safely

## 🛠️ Development

### Running Individual Components

```bash
# Validate dataset only
python scripts/validate_dataset.py

# Run ETL only
python scripts/run_script.py

# Run analysis only
python scripts/analysis.py

# Validate database only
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

## 📝 Dependencies

- **duckdb>=0.9.3**: High-performance analytical database
- **pandas>=2.2.0**: Data manipulation and analysis
- **python-dotenv==1.0.0**: Environment variable management

## ⚠️ Troubleshooting

### Common Issues on macOS

1. **Homebrew Not Installed**:
   ```bash
   # Install Homebrew if you don't have it
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   
   # Add Homebrew to PATH (for Apple Silicon Macs)
   echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zshrc
   source ~/.zshrc
   ```

2. **Python Command Not Found**:
   ```bash
   # Check if Python is installed
   python3 --version
   
   # Install Python via Homebrew
   brew install python
   
   # Create alias if needed (add to ~/.zshrc)
   echo 'alias python=python3' >> ~/.zshrc
   echo 'alias pip=pip3' >> ~/.zshrc
   ```

3. **Virtual Environment Issues**:
   ```bash
   # Check if virtual environment is active
   echo $VIRTUAL_ENV
   
   # Deactivate current environment
   deactivate
   
   # Remove and recreate virtual environment
   rm -rf .venv
   python3 -m venv .venv
   source .venv/bin/activate
   
   # Upgrade pip and install dependencies
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Permission Issues**:
   ```bash
   # Fix file permissions
   chmod +x scripts/*.py
   
   # If still having issues, check directory permissions
   ls -la data/
   chmod 644 data/dataset.txt
   
   # Avoid using sudo with pip (use virtual environment instead)
   ```

5. **Dataset Not Found**:
   ```bash
   # Verify file exists and check size
   ls -la data/dataset.txt
   wc -l data/dataset.txt
   
   # Check file format (should be JSON lines)
   head -3 data/dataset.txt
   ```

6. **Memory Issues with Large Datasets**:
   ```bash
   # Monitor memory usage
   top -pid $(pgrep python)
   
   # Check available memory
   vm_stat
   
   # If needed, reduce batch size in ETL
   # Edit scripts/run_script.py: load_data_to_database(batch_size=5000)
   ```

7. **M1/M2 Mac Specific Issues**:
   ```bash
   # For Apple Silicon Macs, ensure you're using ARM64 Python
   python3 -c "import platform; print(platform.machine())"
   
   # Should show 'arm64' for M1/M2 Macs
   # If showing 'x86_64', reinstall Python via Homebrew
   ```

### General Troubleshooting

- **Database locked errors**: Ensure no other processes are using the database
- **Import errors**: Verify all dependencies are installed: `pip list`
- **Path issues**: Run scripts from the project root directory

## 📊 Performance Notes

- **Batch Processing**: Processes data in 10,000 record batches for memory efficiency
- **Indexing**: Optimized indexes for common query patterns
- **Memory Usage**: Approximately 100-200MB RAM for typical datasets
- **Processing Speed**: ~15,000-20,000 records per second on modern hardware

## 🤝 Contributing

This project follows Python best practices:
- Clean separation of concerns (ETL vs Analysis)
- Comprehensive error handling
- Detailed logging
- Modular, reusable code

## 📄 License

This project is created for the Scalable Capital Data Engineering technical assignment.

---

**Need Help?** Check the troubleshooting section above or review the error messages for specific guidance.