#!/usr/bin/env python3
"""
Run SQL analysis queries as specified in Task #2.
"""

import duckdb
from pathlib import Path


def run_analysis():
    """Execute all Task #2 analysis queries."""
    db_path = "output/listenbrainz_data.db"
    
    if not Path(db_path).exists():
        print(f"Error: Database not found at {db_path}")
        print("Please run the ingestion script first: python scripts/run_ingestion.py")
        return 1
    
    conn = duckdb.connect(db_path)
    
    print("🎵 ListenBrainz Data Analysis - Task #2")
    print("=" * 60)
    
    # Task 2a: Basic Questions
    print("\nTask 2a: Basic Analysis")
    print("-" * 30)
    
    # Question 1: Top 10 users
    print("\n1. Top 10 users by number of songs listened to:")
    top_users = conn.execute("""
        SELECT user_name, COUNT(*) as songs_listened
        FROM listens 
        GROUP BY user_name 
        ORDER BY songs_listened DESC
        LIMIT 10
    """).fetchdf()
    print(top_users.to_string(index=False))
    
    # Question 2: March 1st users
    print("\n2. Users who listened on March 1st, 2019:")
    march_1st_count = conn.execute("""
        SELECT COUNT(DISTINCT user_name) as users_count
        FROM listens 
        WHERE listened_at_date = '2019-03-01'
    """).fetchone()[0]
    
    total_users = conn.execute("SELECT COUNT(DISTINCT user_name) FROM listens").fetchone()[0]
    print(f"Users on March 1st: {march_1st_count} out of {total_users} total users")
    
    # Question 3: First song per user
    print("\n3. First song for each user:")
    first_songs = conn.execute("""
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
    """).fetchdf()
    print(first_songs.to_string(index=False))
    
    # Task 2b: Top 3 days per user
    print("\n" + "=" * 60)
    print("Task 2b: Top 3 Days Per User")
    print("-" * 30)
    
    top_days = conn.execute("""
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
    """).fetchdf()
    print(top_days.to_string(index=False))
    
    # Task 2c: Active users (7-day rolling window)
    print("\n" + "=" * 60)
    print("Task 2c: Active Users Analysis (7-Day Rolling Window)")
    print("-" * 30)
    
    active_users = conn.execute("""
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
    """).fetchdf()
    
    print(f"Showing first 10 and last 10 days (Total: {len(active_users)} days)")
    print("\nFirst 10 days:")
    print(active_users.head(10).to_string(index=False))
    print(f"\n... ({len(active_users) - 20} more days) ...")
    print("\nLast 10 days:")
    print(active_users.tail(10).to_string(index=False))
    
    conn.close()
    print(f"\n✅ Analysis completed!")


if __name__ == "__main__":
    run_analysis()