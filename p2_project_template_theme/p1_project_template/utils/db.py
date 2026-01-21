import os
import sqlite3

class DatabaseManager:
    def __init__(self, db_path):
        self.ensure_database_dir(db_path)
        self.db_path = db_path
        self.conn = None
        self.cursor = None

    def ensure_database_dir(self, db_path):
        """Ensure the database directory exists."""
        db_dir = os.path.dirname(db_path)
        os.makedirs(db_dir, exist_ok=True)
        
    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()

    def execute_query(self, query, params=None, fetchall=False, fetchone=False):
        result = None
        try:
            self.connect()
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            if fetchall:
                result = self.cursor.fetchall()
            elif fetchone:
                result = self.cursor.fetchone()
            else:
                self.conn.commit()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            self.close()
        return result

    def executemany_query(self, query, params_list):
        try:
            self.connect()
            self.cursor.executemany(query, params_list)
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            self.close()



