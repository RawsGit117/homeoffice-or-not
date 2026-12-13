import sqlite3
from pathlib import Path

DB_PATH = Path("data/workdays.db")

def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # Macht Ergebnisse zu dict-ähnlichen Zeilen
    return conn

def init_db(db_path: Path = DB_PATH) -> None:
    """Erstellt die Tabelle, falls sie noch nicht existiert."""
    with get_connection(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS work_days (
                work_date TEXT PRIMARY KEY,
                status TEXT NOT NULL CHECK (status IN ('office', 'homeoffice', 'free')),
                distance_km REAL NOT NULL DEFAULT 0.0,
                note TEXT DEFAULT ''
            )
        """)

def upsert_work_day(work_date: str, status: str, distance_km: float = 0.0, note: str = "",
                    db_path: Path = DB_PATH) -> None:
    """Speichert einen Tag oder aktualisiert ihn, falls das Datum schon existiert."""
    with get_connection(db_path) as conn:
        conn.execute("""
            INSERT INTO work_days (work_date, status, distance_km, note) VALUES (?, ?, ?, ?)
            ON CONFLICT(work_date) DO UPDATE SET
                status = excluded.status,
                distance_km = excluded.distance_km,
                note = excluded.note
        """, (work_date, status, distance_km, note))

def get_entries_by_year(year: int, db_path: Path = DB_PATH) -> list[dict]:
    """Holt alle Einträge eines Jahres (z. B. 2026) als Liste von Dictionaries."""
    with get_connection(db_path) as conn:
        rows = conn.execute("""
            SELECT * FROM work_days WHERE work_date LIKE ? ORDER BY work_date ASC
            """,(f"{year}-%",),
        ).fetchall()
    return [dict(row) for row in rows]

# def delete_work_day(work_date: str, db_path: Path = DB_PATH) -> None:
#     """Löscht einen einzelnen Eintrag anhand des Datums."""
#     with get_connection(db_path) as conn:
#         conn.execute(
#             "DELETE FROM work_days WHERE work_date = ?",
#             (work_date,)
#         )
