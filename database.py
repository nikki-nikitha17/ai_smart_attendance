"""
Database Module
Handles SQLite database operations for storing person data and attendance records
"""
import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional
import pandas as pd


class AttendanceDB:
    def __init__(self, db_path: str = "attendance.db"):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Persons table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS persons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                person_id TEXT NOT NULL UNIQUE,
                email TEXT,
                phone TEXT,
                department TEXT,
                registered_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Attendance table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                person_id TEXT NOT NULL,
                name TEXT NOT NULL,
                date DATE NOT NULL,
                time TIME NOT NULL,
                status TEXT DEFAULT 'Present',
                FOREIGN KEY (person_id) REFERENCES persons (person_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_person(self, name: str, person_id: str, email: str = "", 
                   phone: str = "", department: str = "") -> bool:
        """Add a new person to the database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO persons (name, person_id, email, phone, department)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, person_id, email, phone, department))
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False
        except Exception as e:
            print(f"Error adding person: {e}")
            return False
    
    def get_person(self, person_id: str) -> Optional[Dict]:
        """Get person details by person_id"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM persons WHERE person_id = ?
            ''', (person_id,))
            
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'person_id': row[2],
                    'email': row[3],
                    'phone': row[4],
                    'department': row[5],
                    'registered_date': row[6]
                }
            return None
        except Exception as e:
            print(f"Error getting person: {e}")
            return None
    
    def get_all_persons(self) -> List[Dict]:
        """Get all registered persons"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM persons ORDER BY name')
            rows = cursor.fetchall()
            conn.close()
            
            persons = []
            for row in rows:
                persons.append({
                    'id': row[0],
                    'name': row[1],
                    'person_id': row[2],
                    'email': row[3],
                    'phone': row[4],
                    'department': row[5],
                    'registered_date': row[6]
                })
            return persons
        except Exception as e:
            print(f"Error getting all persons: {e}")
            return []
    
    def mark_attendance(self, person_id: str, name: str, status: str = "Present") -> bool:
        """Mark attendance for a person"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")
            
            # Check if already marked today
            cursor.execute('''
                SELECT id FROM attendance 
                WHERE person_id = ? AND date = ?
            ''', (person_id, date))
            
            if cursor.fetchone():
                conn.close()
                return False  # Already marked today
            
            cursor.execute('''
                INSERT INTO attendance (person_id, name, date, time, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (person_id, name, date, time, status))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error marking attendance: {e}")
            return False
    
    def get_attendance(self, start_date: str = None, end_date: str = None, 
                      person_id: str = None) -> pd.DataFrame:
        """Get attendance records"""
        try:
            conn = self.get_connection()
            
            query = "SELECT * FROM attendance WHERE 1=1"
            params = []
            
            if person_id:
                query += " AND person_id = ?"
                params.append(person_id)
            
            if start_date:
                query += " AND date >= ?"
                params.append(start_date)
            
            if end_date:
                query += " AND date <= ?"
                params.append(end_date)
            
            query += " ORDER BY date DESC, time DESC"
            
            df = pd.read_sql_query(query, conn, params=params)
            conn.close()
            
            return df
        except Exception as e:
            print(f"Error getting attendance: {e}")
            return pd.DataFrame()
    
    def get_today_attendance(self) -> pd.DataFrame:
        """Get today's attendance records"""
        today = datetime.now().strftime("%Y-%m-%d")
        return self.get_attendance(start_date=today, end_date=today)
    
    def delete_person(self, person_id: str) -> bool:
        """Delete a person and their attendance records"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM attendance WHERE person_id = ?', (person_id,))
            cursor.execute('DELETE FROM persons WHERE person_id = ?', (person_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting person: {e}")
            return False

