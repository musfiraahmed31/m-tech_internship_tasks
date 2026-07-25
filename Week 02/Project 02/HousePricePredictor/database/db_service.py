import sqlite3
import os
import threading
from datetime import datetime

class DBService:
    def __init__(self, db_path="database/history.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self.lock = threading.Lock()
        
        # Open persistent connection
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        
        self.init_db()
        
    def init_db(self):
        import json
        with self.lock:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS prediction_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date_time TEXT,
                    features_json TEXT,
                    predicted_price REAL
                )
            ''')
            self.conn.commit()
            
    def save_prediction(self, features, predicted_price):
        import json
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self.lock:
            self.cursor.execute('''
                INSERT INTO prediction_history 
                (date_time, features_json, predicted_price)
                VALUES (?, ?, ?)
            ''', (
                now, 
                json.dumps(features), 
                predicted_price
            ))
            self.conn.commit()

    def get_all_predictions(self):
        import json
        with self.lock:
            self.cursor.execute("SELECT * FROM prediction_history ORDER BY id DESC")
            rows = self.cursor.fetchall()
            
            results = []
            for row in rows:
                row_dict = dict(row)
                # Parse JSON string back into the dict so callers can use it transparently
                if 'features_json' in row_dict and row_dict['features_json']:
                    try:
                        features = json.loads(row_dict['features_json'])
                        # Flatten the features into the row dict for UI grid compatibility
                        for k, v in features.items():
                            row_dict[k] = v
                    except:
                        pass
                results.append(row_dict)
            return results
            
    def delete_prediction(self, prediction_id):
        with self.lock:
            self.cursor.execute("DELETE FROM prediction_history WHERE id = ?", (prediction_id,))
            self.conn.commit()
            
    def delete_all_predictions(self):
        return self.clear_history()

    def clear_history(self):
        try:
            with self.lock:
                self.cursor.execute("DELETE FROM prediction_history")
                self.conn.commit()
                return True
        except Exception as e:
            print(f"Failed to clear history: {e}")
            return False

    def backup_database(self, dest_path):
        import shutil
        if os.path.exists(self.db_path):
            try:
                with self.lock:
                    self.conn.commit() # ensure everything is written
                    shutil.copy2(self.db_path, dest_path)
                return True
            except Exception as e:
                print(f"Failed to backup: {e}")
                return False
        return False
        
    def restore_database(self, src_path):
        import shutil
        if os.path.exists(src_path):
            try:
                with self.lock:
                    # Close existing connection to allow overwrite
                    self.conn.close()
                    shutil.copy2(src_path, self.db_path)
                    # Re-initialize connection
                    self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
                    self.conn.row_factory = sqlite3.Row
                    self.cursor = self.conn.cursor()
                return True
            except Exception as e:
                print(f"Failed to restore: {e}")
                return False
        return False
        
    def optimize_database(self):
        try:
            with self.lock:
                self.cursor.execute("VACUUM")
                self.conn.commit()
            return True
        except Exception as e:
            print(f"Failed to optimize: {e}")
            return False

    def __del__(self):
        try:
            self.conn.close()
        except:
            pass
