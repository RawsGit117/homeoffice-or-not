# Homeoffice or not?
**Ein schlanker Pendler- und Homeoffice-Tracker zur Berechnung der Steuerpauschalen (Entfernungspauschale & Homeoffice-Pauschale) mit CSV-Export.**

![App Vorschau](assets/preview.png)

## Funktionen
* Tägliche Erfassung von Büro-, Homeoffice- und freien Tagen
* Automatische Berechnung der Pendler- und Homeoffice-Pauschale (max. 210 Tage)
* Dynamische Jahresübersicht und CSV-Export für die Steuererklärung
* Lokale Datenspeicherung via SQLite

## Option 1: Lokal starten (Python)
1. Abhängigkeiten installieren:
   ```bash
   pip install -r requirements.txt
   ```
2. App starten:
   ```bash
   streamlit run app.py
   ```
3. Tests & Code-Qualität prüfen:
   ```bash
   pytest
   pylint src/
   ```

## Option 2: Mit Docker starten
1. Docker-Image bauen:
   ```bash
   docker build -t homeoffice-or-not .
   ```
2. Container starten (bindet den lokalen `data/`-Ordner ein, damit die Datenbank erhalten bleibt):
   ```bash
   docker run -p 8501:8501 -v "\${PWD}/data:/app/data" homeoffice-or-not
   ```
   Die App ist anschließend im Browser unter `http://localhost:8501` erreichbar.
