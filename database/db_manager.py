"""
Database Manager for Taxi Booking System
Handles all database operations using SQLite
"""

import sqlite3
import os
from datetime import datetime
from config.settings import DATABASE_PATH, DEFAULT_ADMIN, DEFAULT_DRIVERS, DEFAULT_VEHICLES


class DatabaseManager:
    """Singleton Database Manager"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
            cls._instance.initialized = False
        return cls._instance
    
    def __init__(self):
        if not self.initialized:
            self.db_path = DATABASE_PATH
            self.initialized = True
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Return rows as dictionaries
        return conn
    
    def initialize_database(self):
        """Initialize database with schema"""
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        
        with open(schema_path, 'r') as f:
            schema_sql = f.read()
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Execute schema
            cursor.executescript(schema_sql)
            
            # Insert default admin
            self._insert_default_admin(cursor)
            
            # Insert default drivers and vehicles
            self._insert_default_drivers(cursor)
            
            conn.commit()
            print("✅ Database initialized successfully!")
            
        except Exception as e:
            conn.rollback()
            print(f"❌ Error initializing database: {e}")
            raise
        finally:
            conn.close()
    
    def _insert_default_admin(self, cursor):
        """Insert default admin if not exists"""
        cursor.execute("SELECT * FROM admin WHERE username = ?", (DEFAULT_ADMIN['username'],))
        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO admin (username, password, name, phone)
                VALUES (?, ?, ?, ?)
            """, (
                DEFAULT_ADMIN['username'],
                DEFAULT_ADMIN['password'],
                DEFAULT_ADMIN['name'],
                DEFAULT_ADMIN['phone']
            ))
            print(f"✅ Default admin created: {DEFAULT_ADMIN['username']}")
    
    def _insert_default_drivers(self, cursor):
        """Insert default drivers and vehicles"""
        for idx, driver in enumerate(DEFAULT_DRIVERS):
            cursor.execute("SELECT * FROM driver WHERE username = ?", (driver['username'],))
            if not cursor.fetchone():
                cursor.execute("""
                    INSERT INTO driver (username, password, name, address, phone, email, license_num, status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    driver['username'],
                    driver['password'],
                    driver['name'],
                    driver['address'],
                    driver['phone'],
                    driver['email'],
                    driver['license_num'],
                    driver['status']
                ))
                driver_id = cursor.lastrowid
                
                # Insert corresponding vehicle
                if idx < len(DEFAULT_VEHICLES):
                    vehicle = DEFAULT_VEHICLES[idx]
                    cursor.execute("""
                        INSERT INTO vehicle (driver_id, vehicle_type, vehicle_num, capacity, model)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        driver_id,
                        vehicle['vehicle_type'],
                        vehicle['vehicle_num'],
                        vehicle['capacity'],
                        vehicle['model']
                    ))
                
                print(f"✅ Default driver created: {driver['username']}")
    
    def execute_query(self, query, params=None, fetch_one=False, fetch_all=False):
        """Execute a query and return results"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if fetch_one:
                result = cursor.fetchone()
                return dict(result) if result else None
            elif fetch_all:
                results = cursor.fetchall()
                return [dict(row) for row in results]
            else:
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def execute_many(self, query, params_list):
        """Execute multiple queries"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.executemany(query, params_list)
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def table_exists(self, table_name):
        """Check if a table exists"""
        query = "SELECT name FROM sqlite_master WHERE type='table' AND name=?"
        result = self.execute_query(query, (table_name,), fetch_one=True)
        return result is not None
    
    def reset_database(self):
        """Reset database (WARNING: Deletes all data)"""
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        self.initialize_database()


# Convenience function
def get_db():
    """Get database manager instance"""
    return DatabaseManager()