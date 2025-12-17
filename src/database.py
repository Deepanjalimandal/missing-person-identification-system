
import sqlite3
import os
import numpy as np
import pickle

class FaceDatabase:
    """
    Handles storage of face encodings using SQLite
    """

    def __init__(self, db_path):
        self.db_path = db_path
        self._connect()
        self._create_table()

    def _connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()

    def _create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS faces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                person_name TEXT,
                image_name TEXT,
                encoding BLOB
            )
        """)
        self.conn.commit()

    def insert_face(self, person_name, image_name, encoding):
        encoding_blob = pickle.dumps(encoding)
        self.cursor.execute(
            "INSERT INTO faces (person_name, image_name, encoding) VALUES (?, ?, ?)",
            (person_name, image_name, encoding_blob)
        )
        self.conn.commit()

    def fetch_all_faces(self):
        self.cursor.execute("SELECT person_name, image_name, encoding FROM faces")
        rows = self.cursor.fetchall()
        return [(r[0], r[1], pickle.loads(r[2])) for r in rows]

    def close(self):
        self.conn.close()
