# LF3 üben: Lernsituation 2 „Steigende Energiepreise“

Übungsseite für die Klausurvorbereitung in Lernfeld 3 (BFW2). Statische Seite für GitHub Pages: keine Anmeldung, kein Tracking, keine externen Dienste. Der Lernstand bleibt im Browser des Geräts.

## Aufbau
- `index.html`, `css/`, `js/app.js`: Seite, Aufgabenanzeige, Selbstkontrolle
- `js/trainer.js`: Rechentrainer mit Zufallszahlen (rechnet in Cent)
- `daten/stundeN.json`: Aufgaben je Stunde, erzeugt mit `werkzeuge/daten_stundeN.py` (Rechenergebnisse werden dort berechnet, nicht getippt)
- `pruefung/`: Prüfpaket und Prompt für die Prüfung durch Gemini vor jeder Veröffentlichung
- `werkzeuge/test_seite.mjs`: Browsertest, löst jede Aufgabe richtig und falsch

## Ablauf für neue Aufgaben
1. Aufgaben in `werkzeuge/daten_stundeN.py` ergänzen, `python3 werkzeuge/daten_stundeN.py` ausführen.
2. `python3 werkzeuge/pruefpaket.py N` erzeugt `pruefung/Pruefpaket_StundeN.md`.
3. Prüfpaket mit `pruefung/Prompt_Gemini_Uebungsaufgaben.md` von Gemini prüfen lassen, Ergebnis einarbeiten.
4. Erst nach Freigabe durch die Lehrkraft in `main` übernehmen. GitHub Pages veröffentlicht `main`.

Lokal ansehen: `python3 -m http.server` im Ordner starten und `http://localhost:8000` öffnen.

Alle Namen sind erfunden, alle Preise sind Modellwerte.
