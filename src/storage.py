import sqlite3
from contextlib import closing
from typing import Optional


class URLStorage:
    def __init__(self, db_path: str = "urls.db") -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS urls (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    original_url TEXT NOT NULL,
                    clicks INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            # Garante a coluna em bancos antigos (urls.db já existente)
            columns = [row[1] for row in conn.execute("PRAGMA table_info(urls)").fetchall()]
            if "clicks" not in columns:
                conn.execute("ALTER TABLE urls ADD COLUMN clicks INTEGER NOT NULL DEFAULT 0")
            conn.commit()

    def save_url(self, original_url: str) -> int:
        if not original_url or not original_url.strip():
            raise ValueError("A URL original não pode ser vazia.")

        with closing(self._connect()) as conn, conn:
            cursor = conn.execute(
                "INSERT INTO urls (original_url) VALUES (?)",
                (original_url.strip(),),
            )
            return int(cursor.lastrowid)

    def get_url(self, url_id: int) -> Optional[str]:
        with closing(self._connect()) as conn, conn:
            cursor = conn.execute(
                "SELECT original_url FROM urls WHERE id = ?",
                (url_id,),
            )
            row = cursor.fetchone()
            return row[0] if row else None

    def increment_clicks(self, url_id: int) -> None:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.execute(
                "UPDATE urls SET clicks = clicks + 1 WHERE id = ?",
                (url_id,),
            )
            conn.commit()

    def list_urls(self) -> list[tuple[int, str, int]]:
        with closing(sqlite3.connect(self.db_path)) as conn:
            cursor = conn.execute(
                "SELECT id, original_url, clicks FROM urls ORDER BY id DESC"
            )
            return [(row[0], row[1], row[2]) for row in cursor.fetchall()]

    def delete_url(self, url_id: int) -> bool:
        with closing(sqlite3.connect(self.db_path)) as conn:
            cursor = conn.execute("DELETE FROM urls WHERE id = ?", (url_id,))
            conn.commit()
            return cursor.rowcount > 0