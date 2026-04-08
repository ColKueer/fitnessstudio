import sqlite3

# Verbindung zur Datenbank herstellen (Datei wird erstellt, falls nicht vorhanden)
conn = sqlite3.connect("kueer_colin_fitnessstudio.db")
cursor = conn.cursor()

# Tabellen erstellen
cursor.execute("""
CREATE TABLE IF NOT EXISTS Mitglied (
    MitgliedsID INTEGER PRIMARY KEY,
    Vorname TEXT,
    Nachname TEXT,
    Email TEXT,
    Beitrittsdatum TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Leiter (
    LeiterID INTEGER PRIMARY KEY,
    Vorname TEXT,
    Nachname TEXT,
    Spezialgebiet TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Kurs (
    KursID INTEGER PRIMARY KEY,
    maxTeilnehmer INTEGER,
    Bezeichnung TEXT,
    Wochentag INTEGER,
    Uhrzeit TEXT,
    LeiterID INTEGER,
    FOREIGN KEY (LeiterID) REFERENCES Leiter(LeiterID)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Anmeldung (
    AnmeldeID INTEGER PRIMARY KEY,
    MitgliedsID INTEGER,
    KursID INTEGER,
    Datum TEXT,
    FOREIGN KEY (MitgliedsID) REFERENCES Mitglied(MitgliedsID),
    FOREIGN KEY (KursID) REFERENCES Kurs(KursID)
)
""")

# Beispiel-Daten einfügen

# Mitglieder
mitglieder = [
    (1, "Max", "Mustermann", "max@example.com", "2024-01-15"),
    (2, "Anna", "Schmidt", "anna@example.com", "2024-02-10"),
    (3, "Tom", "Meyer", "tom@example.com", "2024-03-05"),
]

cursor.executemany("INSERT INTO Mitglied VALUES (?, ?, ?, ?, ?)", mitglieder)

# Leiter
leiter = [
    (1, "Julia", "Klein", "Yoga"),
    (2, "Markus", "Becker", "Krafttraining"),
    (3, "Sophie", "Lang", "Pilates"),
]

cursor.executemany("INSERT INTO Leiter VALUES (?, ?, ?, ?)", leiter)

# Kurse
kurse = [
    (1, 15, "Yoga Anfänger", 1, "18:00", 1),
    (2, 10, "Krafttraining Basics", 3, "17:00", 2),
    (3, 12, "Pilates Fortgeschritten", 5, "19:00", 3),
]

cursor.executemany("INSERT INTO Kurs VALUES (?, ?, ?, ?, ?, ?)", kurse)

# Anmeldungen
anmeldungen = [
    (1, 1, 1, "2024-04-01"),
    (2, 2, 1, "2024-04-02"),
    (3, 3, 2, "2024-04-03"),
    (4, 1, 3, "2024-04-04"),
]

cursor.executemany("INSERT INTO Anmeldung VALUES (?, ?, ?, ?)", anmeldungen)

# Änderungen speichern und Verbindung schließen
conn.commit()
conn.close()

print("Datenbank wurde erfolgreich erstellt und befüllt.")