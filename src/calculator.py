from typing import Literal

WorkStatus = Literal["office", "homeoffice", "free"]

def calculate_daily_allowance(status: WorkStatus, distance_km: float = 0.0) -> float:
    """Berechnet die Tagespauschale in Euro für einen einzelnen Arbeitstag."""
    # Absicherung
    if distance_km < 0:
        raise ValueError("Die Entfernung darf nicht negativ sein.")

    # Büro-Tage unter 20km * 0,30 und über 20km mehr km * 0,38
    if status == "office":
        if distance_km <= 20:
            return round(distance_km * 0.30, 2)
        extra_km = distance_km - 20
        return round((20 * 0.30) + (extra_km * 0.38), 2)

    # Bei HomeOffice Pauschale nehmen
    if status == "homeoffice":
        return 6.00

    # Ansonsten 0,00 ausgeben!
    return 0.00

def calculate_yearly_summary(entries: list[dict]) -> dict:
    """
    Erwartet eine Liste von Einträgen, z. B.:
    [{"status": "office", "distance_km": 25}, {"status": "homeoffice", "distance_km": 25}]
    """
    office_days = 0
    homeoffice_days = 0
    commute_total = 0.0

    for entry in entries:
        status = entry["status"]
        km = entry.get("distance_km", 0.0)

        if status == "office":
            office_days += 1
            commute_total += calculate_daily_allowance("office", km)
        elif status == "homeoffice":
            homeoffice_days += 1

    # Gesetzliche Deckelung der Homeoffice-Pauschale auf max. 210 Tage
    counted_ho_days = min(homeoffice_days, 210)
    homeoffice_total = round(counted_ho_days * 6.00, 2)
    commute_total = round(commute_total, 2)

    return {
        "office_days": office_days,
        "homeoffice_days": homeoffice_days,
        "counted_homeoffice_days": counted_ho_days,
        "commute_allowance_eur": commute_total,
        "homeoffice_allowance_eur": homeoffice_total,
        "total_allowance_eur": round(commute_total + homeoffice_total, 2),
    }
