"""Erzeugt daten/stunde7.json (Aufgaben Stunde 7 Energieverträge).
Alle Beträge sind Modellwerte. Rechenergebnisse werden hier berechnet, nicht getippt."""
import json, math, pathlib

def eur(x):  # Cent-genau runden
    return round(x + 1e-9, 2)

def auf(x):  # auf volle Euro aufrunden
    return math.ceil(round(x, 2) - 1e-9)

def n(x):
    return f"{x:,}".replace(",", ".")

def rund(jk, ab):
    return f"{f(jk)} : 12 = {f(jk/12)}" + (", glatt, nichts aufzurunden" if abs(jk/12-ab)<0.005 else f", aufgerundet {ab} €")

def f(betrag):  # deutsche Schreibweise
    s = f"{betrag:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s + " €"

A = []
def sc(id, stufe, afb, stamm, opts, richtig, erkl, fund, tabelle=None):
    A.append(dict(id=id, stufe=stufe, afb=afb, format="sc", punkte=1, stamm=stamm,
                  **({"tabelle": tabelle} if tabelle else {}),
                  optionen=[{"text": t, "richtig": i == richtig} for i, t in enumerate(opts)],
                  erklaerung=erkl, fundstelle=fund))
def kprim(id, stufe, afb, stamm, aussagen, erkl, fund):
    A.append(dict(id=id, stufe=stufe, afb=afb, format="kprim", punkte=2, stamm=stamm,
                  aussagen=[{"text": t, "richtig": r} for t, r in aussagen],
                  erklaerung=erkl, fundstelle=fund))

# ---------- Single Choice ----------
sc("S7-01", "grundlagen", "I",
   "Ein Teil des Strompreises ist ein fester Betrag pro Monat. Man zahlt ihn auch, wenn man fast keinen Strom verbraucht. Wie heißt dieser Teil?",
   ["Arbeitspreis", "Grundpreis", "Abschlag", "Nachzahlung"], 1,
   "Der Grundpreis ist ein fester Betrag pro Monat, zum Beispiel für den Zähler und die Abrechnung. Der Arbeitspreis hängt dagegen vom Verbrauch ab.",
   "AB 23, Infotext, Absatz 2")
sc("S7-02", "grundlagen", "I",
   "In welcher Einheit wird der Arbeitspreis meistens angegeben?",
   ["in Euro pro Monat", "in Euro pro Jahr", "in Watt pro Stunde", "in Cent pro kWh"], 3,
   "Der Arbeitspreis ist der Preis für jede verbrauchte Kilowattstunde. Er steht in Cent pro kWh. Euro pro Monat ist die Einheit des Grundpreises.",
   "AB 23, Infotext, Absatz 2")
sc("S7-03", "grundlagen", "I",
   "Frau Albers zahlt ihrem Stromversorger jeden Monat den gleichen Betrag im Voraus. Einmal im Jahr wird abgerechnet. Wie heißt die monatliche Zahlung?",
   ["Abschlag", "Grundpreis", "Guthaben", "Arbeitspreis"], 0,
   "Der Abschlag ist eine monatliche Vorauszahlung in gleicher Höhe. Am Jahresende wird mit dem wirklichen Verbrauch abgerechnet.",
   "AB 23, Infotext, Absatz 3")
sc("S7-04", "grundlagen", "II",
   "Der Abschlag von Familie Schulz wurde für 3.400 kWh im Jahr berechnet. Die Familie verbraucht aber 3.900 kWh. Die Preise bleiben gleich. Womit muss die Familie bei der Jahresabrechnung rechnen?",
   ["mit einem Guthaben", "mit einem kleineren Abschlag", "mit einer Nachzahlung", "mit einer Erstattung"], 2,
   "Die Familie hat mehr verbraucht als geschätzt. Die Abschläge reichen deshalb nicht. Den Rest muss sie nachzahlen. Danach steigt meist auch der Abschlag.",
   "AB 23, Infotext, Absatz 3")
sc("S7-05", "grundlagen", "I",
   "Wer ist in einem Ort der Grundversorger für Strom?",
   ["der Anbieter, der dort die meisten Haushalte beliefert",
    "der Anbieter mit dem niedrigsten Arbeitspreis im Ort",
    "der Anbieter, der im Vergleichsportal ganz oben steht",
    "der Anbieter, bei dem man zuletzt einmal Kunde gewesen ist"], 0,
   "Grundversorger ist der Anbieter, der im Gebiet die meisten Haushalte beliefert, oft die Stadtwerke. Er ist meistens nicht der günstigste.",
   "AB 24, Infotext, Absatz 1")
sc("S7-06", "grundlagen", "II",
   "Aylin (19) zieht in ihre erste Wohnung und schaltet das Licht ein. Einen Stromvertrag hat sie nicht abgeschlossen. Was gilt für Aylin?",
   ["Sie bekommt erst Strom, wenn sie einen Vertrag abschließt.",
    "Sie verbraucht Strom kostenlos, bis sie einen Vertrag hat.",
    "Sie übernimmt automatisch den alten Vertrag ihres Vormieters.",
    "Sie hat automatisch einen Vertrag mit dem Grundversorger."], 3,
   "Sobald man Strom verbraucht, kommt automatisch ein Vertrag mit dem Grundversorger zustande. Aylin muss den Strom also bezahlen, und zwar zum oft teuren Preis der Grundversorgung.",
   "AB 24, Infotext, Absatz 1")
sc("S7-07", "klausur", "II",
   "Herr Wagner ist in der Grundversorgung. Er hat einen günstigeren Tarif gefunden und will selbst kündigen. Mit welcher Frist kann er die Grundversorgung kündigen?",
   ["1 Woche", "2 Wochen", "1 Monat", "3 Monate"], 1,
   "Die Grundversorgung kann man jederzeit mit einer Frist von zwei Wochen kündigen. Ein Monat ist die längste erlaubte Kündigungsfrist bei einem Sondervertrag.",
   "AB 24, Infotext, Absatz 1")
sc("S7-08", "grundlagen", "II",
   "Wie kündigt Herr Wagner seine Grundversorgung richtig?",
   ["mit einem Anruf beim Kundenservice",
    "mündlich im Kundenbüro des Versorgers",
    "mit einer E-Mail an den Grundversorger",
    "indem er keinen Abschlag mehr zahlt"], 2,
   "Die Kündigung muss in Textform erfolgen, also zum Beispiel per Brief oder E-Mail. Ein Anruf oder ein Gespräch reicht nicht.",
   "AB 24, Infotext, Absatz 1")
sc("S7-09", "klausur", "I",
   "Kemal schließt einen Sondervertrag für Strom ab. Wie lang darf die erste Laufzeit des Vertrags höchstens sein?",
   ["6 Monate", "12 Monate", "24 Monate", "36 Monate"], 2,
   "Bei einem Sondervertrag darf die Mindestlaufzeit höchstens zwei Jahre betragen, also 24 Monate.",
   "AB 24, Infotext, Absatz 2")
sc("S7-10", "klausur", "II",
   "Frau Demir hat einen Sondervertrag mit 24 Monaten Mindestlaufzeit. Davon sind erst 8 Monate vorbei. Am 10. Februar bekommt sie die Nachricht: „Ab dem 1. April steigt Ihr Arbeitspreis.“ Was kann Frau Demir tun?",
   ["Sie kann ohne Kündigungsfrist zum 1. April kündigen.",
    "Sie muss bis zum Ende der Mindestlaufzeit warten.",
    "Sie kann nur kündigen, wenn der Anbieter zustimmt.",
    "Sie muss zahlen, darf aber den Abschlag selbst kürzen."], 0,
   "Bei einer Preiserhöhung gibt es ein Sonderkündigungsrecht: Man darf ohne Kündigungsfrist zu dem Tag kündigen, an dem der neue Preis gelten soll. Das gilt auch, wenn die Mindestlaufzeit noch läuft. Die Nachricht kam mehr als einen Monat vorher, also rechtzeitig.",
   "AB 24, Infotext, Absatz 3")
sc("S7-11", "klausur", "II",
   "Nico sieht im Vergleichsportal: „Nur 610 € im ersten Jahr. Neukundenbonus 120 € schon eingerechnet.“ Was kostet der Tarif im zweiten Jahr, wenn Preise und Verbrauch gleich bleiben?",
   ["490 €", "610 €", "730 €", "850 €"], 2,
   "Der Bonus wird meist nur einmal gezahlt. Im zweiten Jahr fehlt er: 610 € + 120 € = 730 €.",
   "AB 24, Infotext, Absatz 4")
sc("S7-12", "grundlagen", "I",
   "Ein Stromtarif verlangt Vorkasse. Welches Risiko hat Vorkasse?",
   ["Verbraucht man mehr als geplant, wird jede weitere kWh teuer.",
    "Im zweiten Jahr wird es teurer, weil der Bonus wegfällt.",
    "Geht der Anbieter pleite, ist das bezahlte Geld meist weg.",
    "Die Kündigungsfrist für den Vertrag beträgt drei Monate."], 2,
   "Bei Vorkasse zahlt man den Strom für das ganze Jahr im Voraus. Geht der Anbieter pleite, ist das Geld meist weg. Die erste Antwort beschreibt den Haken eines Pakettarifs, die zweite den Haken eines Bonus.",
   "AB 24, Infotext, Absatz 4")
sc("S7-13", "klausur", "II",
   "Lea hat einen Pakettarif: 900 € für 2.500 kWh im Jahr. Jede weitere kWh kostet 42 ct. Lea verbraucht 2.800 kWh. Wie viel zahlt sie für das Jahr?",
   [f(900), f(900 + 300 * 0.42), f(2800 * 0.42), f(900 + 2800 * 0.42)], 1,
   f"Lea verbraucht 300 kWh mehr als im Paket. Rechnung: 900,00 € + 300 kWh × 0,42 € = 900,00 € + 126,00 € = {f(900 + 300 * 0.42)}.",
   "AB 24, Infotext, Absatz 4 (Pakettarif)")
sc("S7-14", "klausur", "II",
   "Tarek hat einen Pakettarif: 900 € für 2.500 kWh im Jahr. Jede weitere kWh kostet 42 ct. Tarek verbraucht nur 2.200 kWh. Wie viel zahlt er für das Jahr?",
   [f(900 - 300 * 0.42), f(2200 / 2500 * 900), f(900), f(2200 * 0.42)], 2,
   "Bei einem Pakettarif zahlt man den Paketpreis auch dann ganz, wenn man weniger verbraucht. Für die 300 kWh, die Tarek nicht braucht, gibt es kein Geld zurück. Er zahlt 900,00 €.",
   "AB 24, Infotext, Absatz 4 (Pakettarif)")
sc("S7-15", "klausur", "II",
   "Vier Haushalte haben eine Mahnung bekommen und noch nicht bezahlt. Bei welchem Haushalt darf der Versorger nach Warnung und Ankündigung den Strom sperren lassen?",
   ["Abschlag 120 €, ein Abschlag offen (120 €)",
    "Abschlag 45 €, zwei Abschläge offen (90 €)",
    "Abschlag 30 €, drei Abschläge offen (90 €)",
    "Abschlag 60 €, zwei Abschläge offen (120 €)"], 3,
   "Für eine Sperre müssen mindestens zwei Monatsabschläge und mindestens 100 € offen sein. Nur beim vierten Haushalt ist beides erfüllt. Beim ersten fehlt der zweite Abschlag, beim zweiten und dritten sind es weniger als 100 €.",
   "AB 23, Infotext, Absatz 4")
sc("S7-16", "klausur", "III",
   "Frau Albers soll nach der Jahresabrechnung 330 € nachzahlen. So viel Geld hat sie im Moment nicht. Was sollte sie tun?",
   ["den Brief liegen lassen, bis eine Mahnung kommt",
    "die Abrechnung prüfen und nach Raten fragen",
    "ab sofort keinen Abschlag mehr an den Versorger zahlen"], 1,
   "Wer nicht zahlt, bekommt Mahnungen, und später droht eine Sperre. Besser ist es, zuerst die Abrechnung zu prüfen (Zählernummer, Zählerstände, Zeitraum) und sich dann sofort beim Versorger zu melden und nach einer Ratenzahlung zu fragen. Droht in der Grundversorgung eine Sperre, muss der Versorger auf Wunsch zinsfreie Raten anbieten.",
   "AB 23, Infotext, Absatz 4; AB 25, Fall 5")

# ---------- Multiple Choice (Kprim) ----------
kprim("S7-17", "grundlagen", "I",
   "Grundversorgung oder Sondervertrag: Prüfe, ob die Aussagen richtig oder falsch sind.",
   [("Die Grundversorgung ist oft teurer als andere Tarife.", True),
    ("Der Grundversorger darf den Vertrag einfach kündigen.", False),
    ("Einen Sondervertrag kann man auch beim Grundversorger abschließen.", True),
    ("Ein Sondervertrag darf eine Kündigungsfrist von drei Monaten haben.", False)],
   "Richtig: Die Grundversorgung ist oft deutlich teurer. Einen Sondervertrag gibt es auch beim Grundversorger selbst. Falsch: Der Grundversorger darf nicht einfach kündigen. Die Kündigungsfrist beim Sondervertrag ist höchstens ein Monat.",
   "AB 24, Infotext, Absatz 1 und 2")
kprim("S7-18", "grundlagen", "I",
   "Emma will den Stromanbieter wechseln. Prüfe, ob die Aussagen richtig oder falsch sind.",
   [("Beim Wechsel fließt der Strom ohne Unterbrechung weiter.", True),
    ("Den alten Vertrag kündigt in der Regel der neue Anbieter.", True),
    ("Ein Neukundenbonus wird meist in jedem Vertragsjahr gezahlt.", False),
    ("Bei einer Preisgarantie sind oft Steuern und Abgaben ausgenommen.", True)],
   "Richtig: Der Strom fließt weiter, und meist kündigt der neue Anbieter den alten Vertrag. Bei Preisgarantien sind Steuern und Abgaben oft ausgenommen. Falsch: Der Bonus wird meist nur einmal gezahlt.",
   "AB 24, Infotext, Absatz 2 bis 4")
kprim("S7-19", "grundlagen", "II",
   "Herr Wagner möchte bei der Stromrechnung keine bösen Überraschungen erleben. Prüfe, ob seine Ideen zu den Tipps der Verbraucherzentrale passen.",
   [("Ich lese den Zählerstand regelmäßig ab und schreibe ihn auf.", True),
    ("Im Vergleichsportal lasse ich den Bonus in den Preis einrechnen.", False),
    ("Ich wähle am liebsten Tarife mit Vorkasse, weil man dort vorher zahlt.", False),
    ("Bei der Abrechnung prüfe ich nur den Betrag, nicht die Zählerstände.", False)],
   "Nur die erste Idee passt. Die Verbraucherzentrale rät, den Bonus nicht einzurechnen, Vorkasse auszuschließen und bei der Abrechnung Zählernummer, Zählerstände und Zeitraum zu prüfen.",
   "AB 23, Infotext, Absatz 4; AB 24, Infotext, Absatz 4")
kprim("S7-20", "klausur", "II",
   "Finn hat am 01.03.2025 einen Sondervertrag mit 12 Monaten Mindestlaufzeit abgeschlossen. Er hat nicht gekündigt. Heute ist Dezember 2026. Prüfe, ob die Aussagen richtig oder falsch sind.",
   [("Der Vertrag hat sich um weitere 12 Monate verlängert.", False),
    ("Finn kann jetzt jederzeit mit einer Frist von einem Monat kündigen.", True),
    ("Finn ist nach dem Ende der Mindestlaufzeit in der Grundversorgung.", False),
    ("Eine Preiserhöhung muss Finn mindestens einen Monat vorher mitgeteilt werden.", True)],
   "Der Vertrag wurde nach März 2022 abgeschlossen. Er verlängert sich deshalb nicht um ein oder zwei Jahre, sondern läuft unbefristet weiter. Finn bleibt beim Sondervertrag und kann jederzeit mit einem Monat Frist kündigen. Preiserhöhungen beim Sondervertrag müssen mindestens einen Monat vorher mitgeteilt werden.",
   "AB 24, Infotext, Absatz 2 und 3")
kprim("S7-21", "klausur", "II",
   "Vier Kunden bekommen eine Nachricht über eine Preiserhöhung. Prüfe jeweils, ob die Nachricht rechtzeitig kam.",
   [("Grundversorgung: Brief am 1. März, neuer Preis ab 1. April. Die Nachricht kam rechtzeitig.", False),
    ("Sondervertrag: Nachricht am 20. Februar, neuer Preis ab 1. April. Die Nachricht kam rechtzeitig.", True),
    ("Grundversorgung: Brief am 10. Januar, neuer Preis ab 1. April. Die Nachricht kam rechtzeitig.", True),
    ("Sondervertrag: Nachricht am 15. März, neuer Preis ab 1. April. Die Nachricht kam rechtzeitig.", False)],
   "In der Grundversorgung muss der Brief mindestens sechs Wochen vorher kommen, beim Sondervertrag mindestens einen Monat vorher. Vom 1. März bis 1. April sind es nur gut vier Wochen, vom 15. März bis 1. April nur gut zwei Wochen. Das ist jeweils zu spät.",
   "AB 24, Infotext, Absatz 3")
kprim("S7-22", "klausur", "II",
   "Herr Wagner ist in der Grundversorgung. Sein Abschlag beträgt 70 €. Er hat zwei Abschläge nicht bezahlt, also 140 €. Prüfe, ob die Aussagen richtig oder falsch sind.",
   [("Bevor es zu einer Sperre kommt, bekommt Herr Wagner eine Mahnung.", True),
    ("Eine Sperre muss vier Wochen vorher angedroht werden.", True),
    ("Der Beginn der Sperre muss acht Werktage vorher per Brief angekündigt werden.", True),
    ("Droht eine Sperre, muss der Grundversorger auf Wunsch zinsfreie Raten anbieten.", True)],
   "Alle vier Aussagen sind richtig. Zwei Abschläge und mindestens 100 € sind offen. Eine Sperre ist erst nach Mahnung, Warnung vier Wochen vorher und Brief acht Werktage vorher erlaubt. In der Grundversorgung muss der Versorger auf Wunsch zinsfreie Raten anbieten.",
   "AB 23, Infotext, Absatz 4")

# ---------- Zuordnen ----------
A.append(dict(id="S7-23", stufe="grundlagen", afb="I", format="zuordnen", punkte=2,
   stamm="Ordne zu: Gilt die Regel für die Grundversorgung oder für einen Sondervertrag?",
   gruppen=["Grundversorgung", "Sondervertrag"],
   elemente=[{"text": "Kündigung jederzeit mit zwei Wochen Frist", "gruppe": 0},
             {"text": "Mindestlaufzeit von bis zu zwei Jahren möglich", "gruppe": 1},
             {"text": "Preiserhöhung per Brief mindestens sechs Wochen vorher", "gruppe": 0},
             {"text": "Preiserhöhung mindestens einen Monat vorher mitteilen", "gruppe": 1},
             {"text": "kommt beim Einzug ohne eigenen Vertrag automatisch zustande", "gruppe": 0},
             {"text": "läuft nach der Mindestlaufzeit unbefristet weiter", "gruppe": 1}],
   erklaerung="Grundversorgung: entsteht automatisch, zwei Wochen Kündigungsfrist, Preiserhöhung sechs Wochen vorher per Brief. Sondervertrag: Mindestlaufzeit höchstens zwei Jahre, danach unbefristet (Verträge seit März 2022), Preiserhöhung mindestens einen Monat vorher.",
   fundstelle="AB 24, Infotext, Absatz 1 bis 3"))

# ---------- Rechnen ----------
def rechnen(id, stufe, afb, stamm, felder, erkl, fund, tabelle=None):
    A.append(dict(id=id, stufe=stufe, afb=afb, format="rechnen", punkte=len(felder), stamm=stamm,
                  **({"tabelle": tabelle} if tabelle else {}),
                  felder=felder, erklaerung=erkl, fundstelle=fund))
def feld(label, wert, einheit="€", nachkomma=2):
    return {"label": label, "loesung": wert, "einheit": einheit, "nachkomma": nachkomma}
def wahl(label, optionen, richtig):
    return {"label": label, "typ": "auswahl", "optionen": optionen, "loesung": richtig}

# R1 WG
gp, ap, kwh = 12.50, 0.32, 2600
gpj, vk = eur(gp * 12), eur(kwh * ap); jk = eur(gpj + vk); ab = auf(jk / 12)
rechnen("S7-24", "grundlagen", "II",
   "Nico und Lea wohnen in einer WG und verbrauchen 2.600 kWh Strom im Jahr. Ihr Tarif: Grundpreis 12,50 € pro Monat, Arbeitspreis 32 ct je kWh (Modellwerte). Berechne. Runde den Abschlag auf volle Euro auf.",
   [feld("Grundpreis pro Jahr", gpj), feld("Verbrauchskosten", vk), feld("Jahreskosten", jk),
    feld("Abschlag pro Monat", ab, nachkomma=0)],
   f"Grundpreis: 12 × 12,50 € = {f(gpj)}. Verbrauch: 2.600 kWh × 0,32 € = {f(vk)}. Jahreskosten: {f(gpj)} + {f(vk)} = {f(jk)}. Abschlag: {rund(jk, ab)}.",
   "AB 23, Infotext Absatz 2 und 3; AB 23, Aufgabe 2")

# R2 Schulz Nachzahlung
alt, neu, gp, ap, abs_alt = 23815, 27655, 13.00, 0.34, 115
v = neu - alt; k = eur(gp * 12 + v * ap); gez = abs_alt * 12; d = eur(k - gez); na = auf(k / 12)
rechnen("S7-25", "klausur", "II",
   "Jahresabrechnung von Familie Schulz (Modellwerte). Die Familie hat jeden Monat 115 € Abschlag gezahlt. Berechne Schritt für Schritt. Runde den neuen Abschlag auf volle Euro auf.",
   [feld("Verbrauch im Jahr", v, "kWh", 0), feld("Wirkliche Jahreskosten", k), feld("Gezahlte Abschläge im Jahr", gez),
    wahl("Ergebnis der Abrechnung", ["Nachzahlung", "Guthaben"], 0 if d > 0 else 1), feld("Betrag", abs(d)),
    feld("Neuer Abschlag pro Monat", na, nachkomma=0)],
   f"Verbrauch: {n(neu)} kWh − {n(alt)} kWh = {n(v)} kWh. Kosten: 12 × 13,00 € + {n(v)} kWh × 0,34 € = 156,00 € + {f(eur(v*ap))} = {f(k)}. Gezahlt: 12 × 115,00 € = {f(gez)}. Die Kosten sind höher als die Abschläge, also Nachzahlung: {f(k)} − {f(gez)} = {f(d)}. Neuer Abschlag: {rund(k, na)}.",
   "AB 23, Infotext Absatz 3; AB 23, Aufgabe 3",
   tabelle=[["Angabe", "Wert"], ["Zählerstand am 01.01.2026", "23.815 kWh"], ["Zählerstand am 31.12.2026", "27.655 kWh"],
            ["Tarif", "Grundpreis 13,00 € pro Monat, Arbeitspreis 34 ct je kWh"]])

# R3 Wagner Guthaben
gp, ap, kwh, abs_alt = 11.00, 0.35, 1300, 52
k = eur(gp * 12 + kwh * ap); gez = abs_alt * 12; d = eur(k - gez); na = auf(k / 12)
rechnen("S7-26", "klausur", "II",
   "Herr Wagner (Rentner) lebt allein. Er hat im Jahr 1.300 kWh verbraucht und jeden Monat 52 € Abschlag gezahlt. Tarif: Grundpreis 11,00 € pro Monat, Arbeitspreis 35 ct je kWh (Modellwerte). Berechne. Runde den neuen Abschlag auf volle Euro auf.",
   [feld("Wirkliche Jahreskosten", k), feld("Gezahlte Abschläge im Jahr", gez),
    wahl("Ergebnis der Abrechnung", ["Nachzahlung", "Guthaben"], 0 if d > 0 else 1), feld("Betrag", abs(d)),
    feld("Neuer Abschlag pro Monat", na, nachkomma=0)],
   f"Kosten: 12 × 11,00 € + 1.300 kWh × 0,35 € = 132,00 € + 455,00 € = {f(k)}. Gezahlt: 12 × 52,00 € = {f(gez)}. Er hat mehr gezahlt, als der Strom gekostet hat, also Guthaben: {f(gez)} − {f(k)} = {f(-d)}. Neuer Abschlag: {rund(k, na)}.",
   "AB 23, Infotext Absatz 3")

# R4 Tarifvergleich Aylin
kwh = 1600
T = [("A", "Stadtwerke Grundversorgung", 15.00, 0.38, 0, None),
     ("B", "Weserstrom Fix 24", 10.00, 0.30, 0, None),
     ("C", "Funkenstrom Bonus", 7.50, 0.35, 80, None),
     ("D", "Sparpaket 1500", None, 0.48, 0, (650, 1500))]
felder = []; zeilen = []; erk = []
erg = {}
for code, name, gp, ap, bonus, paket in T:
    if paket:
        y2 = eur(paket[0] + max(0, kwh - paket[1]) * ap)
        erk.append(f"{code}: 650,00 € + 100 kWh × 0,48 € = {f(y2)} in beiden Jahren")
    else:
        y2 = eur(gp * 12 + kwh * ap)
        erk.append(f"{code}: 12 × {f(gp)} + 1.600 kWh × {str(f'{ap:.2f}').replace('.', ',')} € = {f(y2)}" + (f"; 1. Jahr minus Bonus: {f(y2)} − {f(bonus)} = {f(y2-bonus)}" if bonus else " in beiden Jahren"))
    y1 = eur(y2 - bonus); erg[code] = (y1, y2)
    felder += [feld(f"Tarif {code}: Kosten 1. Jahr", y1), feld(f"Tarif {code}: Kosten 2. Jahr", y2)]
rechnen("S7-27", "klausur", "II",
   "Aylin (19) verbraucht 1.600 kWh im Jahr und vergleicht vier Tarife (Modellwerte). Berechne die Kosten im ersten und im zweiten Jahr. Im zweiten Jahr gelten die gleichen Preise, aber es gibt keinen Bonus.",
   felder, ". ".join(erk) + ".", "AB 24, Infotext Absatz 4; AB 24, Aufgabe 2",
   tabelle=[["Tarif", "Bedingungen"],
            ["A Stadtwerke Grundversorgung", "Grundpreis 15,00 € pro Monat, Arbeitspreis 38 ct je kWh"],
            ["B Weserstrom Fix 24", "Grundpreis 10,00 € pro Monat, Arbeitspreis 30 ct je kWh, Preisgarantie 24 Monate"],
            ["C Funkenstrom Bonus", "Grundpreis 7,50 € pro Monat, Arbeitspreis 35 ct je kWh, Neukundenbonus 80 € einmalig im 1. Jahr"],
            ["D Sparpaket 1500", "650 € für 1.500 kWh im Jahr, jede weitere kWh 48 ct, Vorkasse"]])
M = {"A": (1180, 1180, "Grundversorgung"), "B": (940, 940, "Preisgarantie 24 Monate"),
     "C": (890, 1010, "Bonus nur im 1. Jahr, keine Preisgarantie"), "D": (960, 960, "Vorkasse")}
summe = {c: v[0] + v[1] for c, v in M.items()}
assert min(summe, key=summe.get) == "B" and min(M, key=lambda c: M[c][0]) == "C"
sc("S7-28", "klausur", "III",
   "Marek hat für vier Stromtarife die Kosten berechnet (Modellwerte). Er will zwei Jahre beim gleichen Anbieter bleiben. Welcher Tarif ist für ihn am besten geeignet?",
   ["Tarif A", "Tarif B", "Tarif C", "Tarif D"], 1,
   f"Über zwei Jahre kostet B {f(summe['B'])}, C {f(summe['C'])}, D {f(summe['D'])} und A {f(summe['A'])}. C ist nur im ersten Jahr am günstigsten, weil der Bonus danach wegfällt. B ist über zwei Jahre am günstigsten und hat dazu eine Preisgarantie. D hat das Vorkasse-Risiko.",
   "AB 24, Infotext Absatz 2 und 4; AB 24, Aufgabe 3",
   tabelle=[["Tarif", "Kosten 1. Jahr", "Kosten 2. Jahr", "Besonderheit"]] +
           [[c, f(M[c][0]), f(M[c][1]), M[c][2]] for c in "ABCD"])

# R5 Preiserhöhung
mehr = eur(2200 * (0.34 - 0.29))
rechnen("S7-29", "grundlagen", "II",
   "Frau Demir verbraucht 2.200 kWh im Jahr. Ihr Arbeitspreis steigt von 29 ct auf 34 ct je kWh. Der Grundpreis bleibt gleich (Modellwerte). Wie viel muss sie im Jahr mehr bezahlen?",
   [feld("Mehrkosten pro Jahr", mehr)],
   f"Der Preis steigt um 5 ct je kWh. 2.200 kWh × 0,05 € = {f(mehr)} mehr im Jahr.",
   "AB 25, Fall 2 (Rechenweg)")

daten = {
  "stunde": 7, "titel": "Energieverträge",
  "untertitel": "Stromkosten, Abschlag, Tarife vergleichen, Rechte kennen",
  "kurzErklaert": [
    "Der Strompreis besteht meist aus zwei Teilen. Den Grundpreis zahlt man jeden Monat in gleicher Höhe, auch wenn man kaum Strom verbraucht. Der Arbeitspreis ist der Preis für jede verbrauchte Kilowattstunde (kWh) und steht in Cent pro kWh. Die Jahreskosten sind deshalb 12 mal der Grundpreis plus Verbrauch mal Arbeitspreis. Den Verbrauch erhält man, wenn man den alten vom neuen Zählerstand abzieht [1].",
    "Bezahlt wird jeden Monat mit einem Abschlag, also einer gleich hohen Vorauszahlung. Einmal im Jahr kommt die Jahresabrechnung. Waren die Abschläge zu niedrig, muss man nachzahlen; waren sie zu hoch, gibt es ein Guthaben. Wer nicht zahlt, bekommt eine Mahnung. Eine Sperre ist erst erlaubt, wenn mindestens zwei Abschläge und mindestens 100 € offen sind, und nur nach Warnung vier Wochen und Brief acht Werktage vorher [1][2].",
    "Wer keinen Vertrag abschließt, landet automatisch in der Grundversorgung beim Anbieter, der die meisten Haushalte im Ort beliefert. Sie ist mit zwei Wochen Frist kündbar, aber oft teuer. Alle anderen Verträge heißen Sonderverträge: Die Mindestlaufzeit ist höchstens zwei Jahre, die Kündigungsfrist höchstens ein Monat. Kündigt man nicht, läuft der Vertrag danach unbefristet weiter. Bei einer Preiserhöhung darf man ohne Frist zum Tag der Erhöhung kündigen. Beim Tarifvergleich sollte man die Kosten ohne Bonus rechnen und Vorkasse sowie Pakettarife meiden [3]."
  ],
  "quellen": [
    "[1] Verbraucherzentrale: Strom- und Gasrechnung verstehen und prüfen (verbraucherzentrale.de)",
    "[2] Energiewirtschaftsgesetz, Regeln zur Versorgungsunterbrechung (gesetze-im-internet.de/enwg_2005)",
    "[3] Verbraucherzentrale: Strom- und Gasanbieter wechseln (verbraucherzentrale.de)"
  ],
  "hinweis": "Alle Namen sind erfunden. Alle Preise sind Modellwerte.",
  "aufgaben": A
}
ziel = pathlib.Path(__file__).resolve().parent.parent / "daten" / "stunde7.json"
ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(A), "Aufgaben ->", ziel)
