# data/ - Dataset Directory

This directory contains the input dataset files for the ListenBrainz Data Analysis project.

## 📁 Directory Purpose

The `data/` directory serves as the input data storage location for the ETL pipeline. It's designed to contain ListenBrainz music listening data in JSON format.

## 📄 Expected Files

### `dataset.txt` (Required)
**Format:** Newline-delimited JSON (NDJSON/JSONL)  
**Content:** ListenBrainz music listening records  
**Size:** Variable (typically 100MB - 2GB for substantial datasets)  
**Encoding:** UTF-8

**File Structure:**
```
data/
└── dataset.txt    # Main dataset file (to be downloaded)
```

## 📊 Dataset Format

### JSON Record Structure
Each line in `dataset.txt` contains a complete JSON object representing one music listen:

```json
{
    "user_name": "music_lover_123",
    "listened_at": 1551398400,
    "recording_msid": "d23f4567-e89b-12d3-a456-426614174000",
    "track_metadata": {
        "artist_name": "The Beatles",
        "track_name": "Hey Jude", 
        "release_name": "Hey Jude",
        "additional_info": {
            "artist_msid": "b10bbbfc-cf9e-42e0-be17-e2c3e1d2600d",
            "release_msid": "f54ba0fc-df6e-4x89-a456-426614174abc",
            "spotify_id": "4BJqT0PrAfrxzMOxytFOIz",
            "isrc": "GBUM71505078",
            "recording_mbid": "123e4567-e89b-12d3-a456-426614174000"
        }
    }
}
```

### Field Descriptions

#### Root Level Fields:
- **`user_name`** (string): Unique identifier for the user
- **`listened_at`** (integer): Unix timestamp when the song was listened to  
- **`recording_msid`** (string): ListenBrainz recording identifier

#### Track Metadata Fields:
- **`artist_name`** (string): Name of the artist/band
- **`track_name`** (string): Title of the song/track
- **`release_name`** (string): Name of the album/release

#### Additional Info Fields:
- **`artist_msid`** (string): ListenBrainz artist identifier
- **`release_msid`** (string): ListenBrainz release identifier  
- **`spotify_id`** (string): Spotify track identifier
- **`isrc`** (string): International Standard Recording Code
- **`recording_mbid`** (string): MusicBrainz recording identifier (optional)

## 🔽 Dataset Acquisition

### Download Instructions

1. **Access the provided Google Drive link** from the assignment
2. **Download the dataset file** 
3. **Place the file** in this directory as `dataset.txt`
4. **Verify placement:**
   ```bash
   ls -la data/dataset.txt
   # Should show the file exists
   ```

### Alternative Dataset Sources

If you need additional or alternative datasets:

- **ListenBrainz Official Dumps:** https://listenbrainz.org/data/
- **Sample Data Generation:** Create test datasets for development

## 📈 Dataset Characteristics

### Typical Dataset Properties:
- **Time Range:** Usually covers specific date ranges (e.g., March 2019)
- **Users:** Hundreds to thousands of unique users
- **Records:** Hundreds of thousands to millions of listening events
- **File Size:** 50MB - 2GB+ depending on scope
- **Geographic Distribution:** Global user base
- **Music Variety:** All genres and languages

### Data Quality Notes:
- Some records may have **missing fields** (handled gracefully by ETL)
- **Timestamps** are in Unix epoch format
- **Artist/track names** may contain special characters or Unicode
- **Duplicate records** possible (handled by idempotent ETL)
- **Invalid JSON lines** may exist (automatically skipped)

## 🔍 Dataset Validation

### Quick Validation
Use the validation script to check your dataset:

```bash
python scripts/validate_dataset.py
```

**Expected Output:**
```
📊 Dataset: 850,000 lines
First line: {"user_name": "music_lover_2019", "listened_at": 1551398400, ...
Last line: {"user_name": "jazz_fan_42", "listened_at": 1551484800, ...
```

### Manual Validation
Check dataset manually:

```bash
# Count total lines
wc -l data/dataset.txt

# View first few records
head -5 data/dataset.txt

# View last few records  
tail -5 data/dataset.txt

# Check file size
ls -lh data/dataset.txt

# Validate JSON format (first 10 lines)
head -10 data/dataset.txt | python -m json.tool
```

## 🚨 Common Issues and Solutions

### Issue: Dataset Not Found
```
❌ Dataset not found: data/dataset.txt
```

**Solutions:**
1. Download dataset from provided Google Drive link
2. Ensure file is named exactly `dataset.txt`
3. Place file directly in `data/` directory
4. Check file permissions: `chmod 644 data/dataset.txt`

### Issue: Invalid JSON Format
```
WARNING: Skipping invalid JSON on line 12345
```

**Solutions:**
- This is normal - some lines may be malformed
- ETL pipeline automatically skips invalid lines
- Most datasets have 99%+ valid records

### Issue: Large File Size
```
MemoryError: Unable to allocate array
```

**Solutions:**
1. Reduce ETL batch size in `scripts/run_script.py`
2. Process dataset in smaller chunks:
   ```bash
   split -l 100000 data/dataset.txt data/chunk_
   ```
3. Use machine with more RAM

### Issue: Encoding Problems
```
UnicodeDecodeError: 'utf-8' codec can't decode
```

**Solutions:**
1. Verify file encoding: `file data/dataset.txt`
2. Convert encoding if needed:
   ```bash
   iconv -f ISO-8859-1 -t UTF-8 data/dataset.txt > data/dataset_utf8.txt
   mv data/dataset_utf8.txt data/dataset.txt
   ```

## 🔒 Security and Privacy

### Data Handling Best Practices:
- **Keep datasets local** - don't upload to public repositories
- **Use `.gitignore`** to prevent accidental commits
- **Clean up** datasets after analysis if sensitive
- **Respect user privacy** in any published analysis

### Current Security Measures:
- Dataset is excluded from version control via `.gitignore`
- No personal information is exposed in code or documentation
- All examples use anonymized data

## 📋 Dataset Examples

### Small Sample Record
```json
{"user_name": "user123", "listened_at": 1551398400, "recording_msid": "abc123", "track_metadata": {"artist_name": "Artist", "track_name": "Song"}}
```

### Complete Record with All Fields
```json
{
    "user_name": "music_enthusiast_2019",
    "listened_at": 1551441600,
    "recording_msid": "d23f4567-e89b-12d3-a456-426614174000",
    "track_metadata": {
        "artist_name": "Pink Floyd",
        "track_name": "Comfortably Numb",
        "release_name": "The Wall",
        "additional_info": {
            "artist_msid": "b10bbbfc-cf9e-42e0-be17-e2c3e1d2600d",
            "release_msid": "f54ba0fc-df6e-489a-9456-426614174abc", 
            "spotify_id": "4uLU6hMCjMI75M1A2tKUQC",
            "isrc": "USRC17607839",
            "tags": ["rock", "progressive rock"],
            "recording_mbid": "123e4567-e89b-12d3-a456-426614174000"
        }
    }
}
```

## 🛠️ Development and Testing

### Creating Test Datasets
For development, create smaller test datasets:

```bash
# Create small test dataset (first 1000 lines)
head -1000 data/dataset.txt > data/test_dataset.txt

# Create tiny dataset for unit tests (first 100 lines)
head -100 data/dataset.txt > data/mini_dataset.txt
```

### Dataset Statistics Script
Create custom statistics:

```python
#!/usr/bin/env python3
import json
from collections import Counter

def analyze_dataset():
    users = set()
    artists = Counter()
    timerange = []
    
    with open('data/dataset.txt', 'r') as f:
        for line_num, line in enumerate(f, 1):
            try:
                record = json.loads(line.strip())
                users.add(record.get('user_name', ''))
                
                metadata = record.get('track_metadata', {})
                artist = metadata.get('artist_name', 'Unknown')
                artists[artist] += 1
                
                timestamp = record.get('listened_at', 0)
                timerange.append(timestamp)
                
                if line_num % 10000 == 0:
                    print(f"Processed {line_num} lines...")
                    
            except json.JSONDecodeError:
                continue
    
    print(f"\n📊 Dataset Analysis:")
    print(f"Total records: {line_num:,}")
    print(f"Unique users: {len(users):,}")
    print(f"Unique artists: {len(artists):,}")
    print(f"Time range: {min(timerange)} to {max(timerange)}")
    print(f"Top artists: {artists.most_common(10)}")

if __name__ == "__main__":
    analyze_dataset()
```

This data directory serves as the foundation for all analysis, ensuring clean, validated input for the ETL pipeline.