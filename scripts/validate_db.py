#!/usr/bin/env python3
"""
Simple database validation.
"""

import duckdb
import sys
from pathlib import Path

# Force UTF-8 output with better error handling
if sys.platform.startswith('win'):
    import codecs
    import io
    # Use a more robust UTF-8 wrapper
    sys.stdout = io.TextIOWrapper(
        sys.stdout.buffer,
        encoding='utf-8',
        errors='replace',
        newline='',
        line_buffering=True
    )

def main():
    db_path = "output/listenbrainz_data.db"

    if not Path(db_path).exists():
        print(f"ERROR: Database not found: {db_path}")
        print("Run ETL first: python scripts/run_script.py")
        return

    conn = duckdb.connect(db_path)

    # Basic stats
    total_records = conn.execute('SELECT COUNT(*) FROM listens').fetchone()[0]
    unique_users = conn.execute('SELECT COUNT(DISTINCT user_name) FROM listens').fetchone()[0]
    march_1st_users = conn.execute("SELECT COUNT(DISTINCT user_name) FROM listens WHERE listened_at_date = '2019-03-01'").fetchone()[0]

    print(f"Database Stats:")
    print(f"Total records: {total_records:,}")
    print(f"Unique users: {unique_users}")
    print(f"Users on March 1st, 2019: {march_1st_users}")

    # Top users
    print(f"\nTop Users:")
    top_users = conn.execute('''
        SELECT user_name, COUNT(*) as listens
        FROM listens
        GROUP BY user_name
        ORDER BY listens DESC
    ''').fetchall()

    for user, count in top_users:
        try:
            print(f"  {user}: {count:,}")
        except (UnicodeEncodeError, OSError):
            # Handle Unicode issues in usernames
            safe_user = str(user).encode('ascii', errors='replace').decode('ascii')
            print(f"  {safe_user}: {count:,}")

    conn.close()

if __name__ == "__main__":
    main()
