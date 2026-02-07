#!/usr/bin/env python
"""
Database inspection script - Check tables and schema without sqlite3 CLI
"""
import os
import sqlite3
from config import Config

def check_database():
    # Get the database path from Flask config
    db_uri = Config.SQLALCHEMY_DATABASE_URI
    # Extract the file path from sqlite:/// URI
    db_path = db_uri.replace("sqlite:///", "")
    
    print(f"Database URI: {db_uri}")
    print(f"Database path: {db_path}")
    print(f"Database exists: {os.path.exists(db_path)}")
    print(f"Full absolute path: {os.path.abspath(db_path)}\n")
    
    if not os.path.exists(db_path):
        print("❌ Database file does not exist!")
        return
    
    try:
        # Connect to database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        if not tables:
            print("❌ No tables found in database!")
        else:
            print(f"✅ Found {len(tables)} table(s):\n")
            
            for table_name in tables:
                table = table_name[0]
                print(f"📊 Table: {table}")
                
                # Get table schema
                cursor.execute(f"PRAGMA table_info({table});")
                columns = cursor.fetchall()
                
                if columns:
                    print("  Columns:")
                    for col in columns:
                        col_id, col_name, col_type, not_null, default, pk = col
                        pk_marker = "🔑" if pk else "  "
                        print(f"    {pk_marker} {col_name} ({col_type})")
                
                # Get row count
                cursor.execute(f"SELECT COUNT(*) FROM {table};")
                row_count = cursor.fetchone()[0]
                print(f"  Rows: {row_count}\n")
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    check_database()
