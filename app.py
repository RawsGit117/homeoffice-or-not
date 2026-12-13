from datetime import date
import pandas as pd
import streamlit as st

from src.calculator import calculate_yearly_summary
from src.database import get_entries_by_year, init_db, upsert_work_day

# --- 0. Config ---
# Browser-Tab anpassen:
st.set_page_config(page_title="Homeoffice or not?", page_icon="🏠", layout="centered")
# Dadurch wird die Tabelle bei jedem Klick neu geladen:
init_db() #Ohne Pfad, um Standard-Wert zu übernehmen

st.title("Homeoffice or not?")
st.caption("Pendler- & Homeoffice-Tracker für die Steuererklärung")

# --- 1. Eingabe-Bereich ---
with st.form("entry_form"):
    # 1. Zeile:
    col1, col2 = st.columns(2)
    selected_date = col1.date_input("Datum", value=date.today())
    status_label = col2.selectbox(
        "Status",
        options=["Büro", "Homeoffice", "Frei / Urlaub / Krank"],
    )

    # 2. Zeile:
    distance_km = st.number_input(
        "Einfache Strecke ins Büro (km) – nur bei Büro relevant",
        min_value=0.0,
        value=25.0,
        step=0.5,
    )
    # 3. Zeile:
    note = st.text_input("Notiz (optional)", placeholder="z. B. Präsenztermin Weissach")
    submitted = st.form_submit_button("Tag speichern")

# Button:
if submitted:
    status_map = {
        "Büro": "office",
        "Homeoffice": "homeoffice",
        "Frei / Urlaub / Krank": "free",
    }
    db_status = status_map[status_label]
    effective_km = distance_km if db_status == "office" else 0.0

    upsert_work_day(
        work_date=selected_date.isoformat(),
        status=db_status,
        distance_km=effective_km,
        note=note,
    )
    st.success(f"Gespeichert: {selected_date.strftime('%d.%m.%Y')} ({status_label})")

# --- 2. Jahresübersicht & Steuer-Kennzahlen ---
st.divider()
max_year = max(date.today().year, selected_date.year)
year_options = list(range(max_year, 2019, -1))
selected_year = st.selectbox("Steuerjahr", options=year_options, index=year_options.index(selected_date.year))
entries = get_entries_by_year(selected_year)
summary = calculate_yearly_summary(entries)

m1, m2, m3 = st.columns(3)
m1.metric("Büro-Tage", f"{summary['office_days']} Tage", f"{summary['commute_allowance_eur']:.2f} €")
m2.metric(
    "Homeoffice-Tage",
    f"{summary['homeoffice_days']} Tage",
    f"{summary['homeoffice_allowance_eur']:.2f} € (max. 210)",
)
m3.metric("Geschätzte Pauschale", f"{summary['total_allowance_eur']:.2f} €")

# --- 3. Tabelle & CSV-Export ---
if entries:
    df = pd.DataFrame(entries)
    st.dataframe(df, hide_index=True)

    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Als CSV für Steuererklärung herunterladen",
        data=csv_data,
        file_name=f"homeoffice_or_not_{selected_year}.csv",
        mime="text/csv",
    )
else:
    st.info(f"Noch keine Einträge für {selected_year} vorhanden.")
