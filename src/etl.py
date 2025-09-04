"""
ETL pipeline for ListenBrainz music listening data.
"""

import json
import logging
from datetime import datetime
import duckdb
import pandas as pd

logger = logging.getLogger(__name__)


def parse_timestamp(timestamp: int) -> str:
    """Convert Unix timestamp to date string."""
    try:
        return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d')
    except (ValueError, OSError):
        return "1970-01-01"


def transform_record(record: dict) -> dict:
    """Transform raw JSON record to database format."""
    # Extract main fields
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


def load_data_to_database(dataset_path: str, db_path: str, batch_size: int = 10000):
    """
    Idempotent ETL function that loads ListenBrainz data into database.
    """
    logger.info(f"Starting ETL: {dataset_path} -> {db_path}")
    
    # Create database and schema
    conn = duckdb.connect(db_path)
    
    conn.execute("""
        CREATE TABLE IF NOT EXISTS listens (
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
        )
    """)
    
    # Create indexes
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_user_name ON listens(user_name)",
        "CREATE INDEX IF NOT EXISTS idx_listened_at_date ON listens(listened_at_date)",
        "CREATE INDEX IF NOT EXISTS idx_artist_name ON listens(artist_name)"
    ]
    
    for index_sql in indexes:
        conn.execute(index_sql)
    
    # Get existing records (idempotent)
    existing_records = set()
    try:
        existing_data = conn.execute("SELECT user_name, listened_at FROM listens").fetchall()
        existing_records = {(user, timestamp) for user, timestamp in existing_data}
        logger.info(f"Found {len(existing_records)} existing records")
    except:
        logger.info("No existing records found")
    
    # Process file in batches
    batch = []
    processed_count = 0
    skipped_count = 0
    
    with open(dataset_path, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, 1):
            try:
                record = json.loads(line.strip())
                transformed = transform_record(record)
                
                # Skip if required fields missing
                if not transformed['user_name'] or not transformed['listened_at']:
                    continue
                
                # Check for duplicates
                record_key = (transformed['user_name'], transformed['listened_at'])
                if record_key in existing_records:
                    skipped_count += 1
                    continue
                
                batch.append(transformed)
                existing_records.add(record_key)
                
                # Insert batch when full
                if len(batch) >= batch_size:
                    df = pd.DataFrame(batch)
                    conn.execute("INSERT INTO listens SELECT * FROM df")
                    processed_count += len(batch)
                    batch = []
                    
                    if line_num % 50000 == 0:
                        logger.info(f"Processed {line_num} lines...")
                        
            except json.JSONDecodeError:
                logger.warning(f"Skipping invalid JSON on line {line_num}")
                continue
            except Exception as e:
                logger.error(f"Error processing line {line_num}: {e}")
                continue
    
    # Insert remaining batch
    if batch:
        df = pd.DataFrame(batch)
        conn.execute("INSERT INTO listens SELECT * FROM df")
        processed_count += len(batch)
    
    conn.close()
    logger.info(f"ETL completed: {processed_count} records inserted, {skipped_count} skipped")
    
    return processed_count, skipped_count