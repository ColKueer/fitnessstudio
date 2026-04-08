import anvil.files
from anvil.files import data_files
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import sqlite3

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#
@anvil.server.callable
def get_kurse():
  with sqlite3.connect(data_files["kueer_colin_fitnessstudio.db"]) as conn:
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    result = cur.execute("""
    SELECT 
    Bezeichnung AS kurs,
    Wochentag AS wochentag,
    Uhrzeit AS uhrzeit,
    l.Vorname || ' ' || l.Nachname AS trainer,
    COUNT(a.AnmeldeID) || ' / ' || k.maxTeilnehmer AS teilnehmer
    FROM Kurs k
    JOIN Leiter l ON k.LeiterID = l.LeiterID
    JOIN Anmeldung a ON k.KursID = a.KursID
    group BY k.KursID
    """).fetchall()
  return [dict(row) for row in result]

@anvil.server.callable
def get_nichtAngemeldeteMitglieder():
  with sqlite3.connect(data_files["kueer_colin_fitnessstudio.db"]) as conn:
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    result = cur.execute("""
    SELECT 
    Vorname || ' ' || Nachname AS mitglied
    FROM Mitglied
    """).fetchall()
  return [dict(row) for row in result]