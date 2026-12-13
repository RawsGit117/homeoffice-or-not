from src.database import init_db, upsert_work_day, get_entries_by_year

def test_upsert_and_fetch_work_day(tmp_path):
    test_db = tmp_path / "test.db"
    init_db(test_db)

    # 1. Bürotag eintragen
    upsert_work_day("2026-03-10", "office", 25.0, "Fahrt nach Weissach", db_path=test_db)
    # 2. Gleiches Datum auf Homeoffice ändern (ohne km-Angabe!)
    upsert_work_day("2026-03-10", "homeoffice", note="Doch remote", db_path=test_db)

    entries = get_entries_by_year(2026, db_path=test_db)
    # Überprüfen, ob nur ein Eintrag statt zwei
    assert len(entries) == 1
    # Daten des letzten Eintrages überprüfen
    assert entries[0]["status"] == "homeoffice"
    assert entries[0]["distance_km"] == 0.0
    assert entries[0]["note"] == "Doch remote"
