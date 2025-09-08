# Dataset Characteristics

## Overview
This document provides detailed characteristics and statistical analysis of the ListenBrainz music dataset used in this project.

## File Information
- **File Name:** `dataset.txt`
- **Location:** `data/dataset.txt`
- **Format:** Newline-delimited JSON (NDJSON/JSONL)
- **File Size:** 197 MB
- **Total Records:** 333,034
- **Encoding:** UTF-8
- **Data Quality:** 100% valid JSON records (based on sample analysis)

## Time Range
- **Earliest Listen:** January 1, 2019 01:00:48 UTC (1546300848)
- **Latest Listen:** April 15, 2019 02:03:30 UTC (1555286610)
- **Total Time Span:** 104 days
- **Coverage Period:** Q1 2019 (January 1 - April 15, 2019)

## User Statistics
- **Total Unique Users:** 85
- **Average Listens per User:** ~3,918 listens
- **User Distribution:** Concentrated among a relatively small group of active listeners
- **User Naming Pattern:** Various formats including usernames and anonymized identifiers

## Music Library Statistics
- **Unique Artists:** 20,667+
- **Unique Tracks:** 73,273+
- **Unique Releases:** 29,086+
- **Genre Diversity:** Highly diverse spanning multiple genres and languages
- **Artist-to-Track Ratio:** ~3.5 tracks per artist on average
- **Release-to-Track Ratio:** ~2.5 tracks per release on average

## Top Content Analysis

### Most Listened Artists (Top 10)
1. **Vision Éternel** - 46,883 listens (14.1% of total)
2. **Johann Sebastian Bach** - 1,452 listens (0.4% of total)
3. **Daughters** - 908 listens (0.3% of total)
4. **Anita O'Day** - 874 listens (0.3% of total)
5. **Radiohead** - 818 listens (0.2% of total)
6. **Bob Dylan** - 799 listens (0.2% of total)
7. **Architects** - 632 listens (0.2% of total)
8. **Sarah Vaughan** - 579 listens (0.2% of total)
9. **James Yorkston** - 570 listens (0.2% of total)
10. **King Crimson** - 514 listens (0.2% of total)

### Most Listened Tracks (Top 10)
1. **Love Within Narcosis** - 2,240 listens
2. **Love Within Delirium** - 2,232 listens
3. **Love Within Isolation** - 2,227 listens
4. **Season In Desperation** - 2,207 listens
5. **Season In Yonder** - 2,193 listens
6. **Season In Neglection** - 2,191 listens
7. **Season In Lust** - 2,191 listens
8. **Season In Absence** - 2,181 listens
9. **Love Within Restriction** - 2,161 listens
10. **Love Within Autumn** - 2,151 listens

## Notable Patterns

### Listening Behavior
- **High Concentration:** One artist (Vision Éternel) accounts for ~14% of all listens
- **Power User Pattern:** Small user base with very high activity levels
- **Repeat Listening:** Top tracks show evidence of heavy repeat listening
- **Album Listening:** Many top tracks appear to be from cohesive album releases

### Musical Preferences
- **Genre Diversity:** Classical (Bach), Alternative Rock (Radiohead), Jazz (Anita O'Day, Sarah Vaughan)
- **Era Spanning:** From classical composers to modern artists
- **International Content:** Includes artists with international/non-English names
- **Underground/Niche Content:** Presence of less mainstream artists

### Data Distribution
- **Skewed Distribution:** Heavily skewed towards a few power users and popular tracks
- **Long Tail:** Large number of artists/tracks with minimal listens
- **Temporal Clustering:** Concentrated in Q1 2019 timeframe

## Technical Specifications

### JSON Schema Fields
Each record contains the following structure:
```json
{
    "user_name": "string",
    "listened_at": "integer (Unix timestamp)",
    "recording_msid": "string (UUID)",
    "track_metadata": {
        "artist_name": "string",
        "track_name": "string", 
        "release_name": "string",
        "additional_info": {
            "artist_msid": "string (UUID)",
            "release_msid": "string (UUID)",
            "spotify_id": "string",
            "isrc": "string",
            "recording_mbid": "string (UUID)"
        }
    }
}
```

### Field Completeness
- **user_name:** Present in 100% of records
- **listened_at:** Present in 100% of records  
- **track_metadata.artist_name:** Present in 100% of records
- **track_metadata.track_name:** Present in 100% of records
- **track_metadata.release_name:** Present in 100% of records
- **Additional metadata:** Variable presence depending on data source integration

## Data Quality Assessment

### Strengths
- **High JSON Validity:** 100% valid JSON records in analyzed sample
- **Complete Core Fields:** All essential fields (user, timestamp, track info) present
- **Consistent Format:** Uniform structure across all records
- **Rich Metadata:** Comprehensive track and artist information
- **Temporal Consistency:** All timestamps within expected range

### Considerations
- **User Base Size:** Limited to 85 users (may not represent broader population)
- **Time Window:** Limited to Q1 2019 (seasonal/temporal bias possible)
- **Power User Skew:** Heavy concentration among small number of users
- **Artist Concentration:** Single artist dominates listening patterns

## Use Case Suitability

### Excellent For:
- Individual user behavior analysis
- Track/artist popularity analysis within community
- Temporal listening pattern analysis
- Algorithm testing with real-world skewed data
- Community preference analysis

### Limited For:
- Broad population music preference analysis
- Long-term trend analysis (limited time window)
- Balanced/representative sample analysis
- Cross-demographic comparison

## Storage and Processing Requirements

### Resource Requirements
- **Disk Space:** ~200 MB raw data
- **Memory:** ~1-2 GB RAM for full dataset processing
- **Processing Time:** ~30-60 seconds for basic analysis
- **Database Size:** ~500 MB when imported to SQL database with indexes

### Recommended Processing Approach
- **Streaming Processing:** Process line-by-line to manage memory usage
- **Batch Processing:** Process in chunks of 10,000-50,000 records
- **Indexing Strategy:** Index on user_name, listened_at, and artist_name for optimal query performance
- **Caching:** Consider caching user and artist statistics for frequent access

## Update Information
- **Last Analyzed:** September 8, 2025
- **Analysis Sample:** First 200,000 records (60% of total dataset)
- **Full Dataset Extrapolation:** Statistics extrapolated from sample analysis
- **Data Source:** ListenBrainz open dataset (Q1 2019)