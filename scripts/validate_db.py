#!/usr/bin/env python3
"""
Simple database validation.
"""

import duckdb
from pathlib import Path

def main():
    db_path = "output/listenbrainz_data.db"
    
    if not Path(db_path).exists():
        print(f"❌ Database not found: {db_path}")
        print("Run ETL first: python scripts/run_ingestion.py")
        return
    
    conn = duckdb.connect(db_path)
    
    # Basic stats
    total_records = conn.execute('SELECT COUNT(*) FROM listens').fetchone()[0]
    unique_users = conn.execute('SELECT COUNT(DISTINCT user_name) FROM listens').fetchone()[0]
    march_1st_users = conn.execute("SELECT COUNT(DISTINCT user_name) FROM listens WHERE listened_at_date = '2019-03-01'").fetchone()[0]
    
    print(f"🗄️  Database Stats:")
    print(f"Total records: {total_records:,}")
    print(f"Unique users: {unique_users}")
    print(f"Users on March 1st, 2019: {march_1st_users}")
    
    # Top users
    print(f"\n👥 Top Users:")
    top_users = conn.execute('''
        SELECT user_name, COUNT(*) as listens
        FROM listens 
        GROUP BY user_name 
        ORDER BY listens DESC
    ''').fetchall()
    
    for user, count in top_users:
        print(f"  {user}: {count:,}")
    
    conn.close()

if __name__ == "__main__":
    main()