FROM python:3.11-slim

WORKDIR /app

# Abhängigkeiten kopieren
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Restlichen Projektcode kopieren
COPY . .

# Ordner für SQLite-Datenbank sicherstellen
RUN mkdir -p data

# Streamlit Standard-Port freigeben
EXPOSE 8501

# App starten
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
