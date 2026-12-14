"""Erzeugt daten/stunde9.json (Aufgaben Stunde 9 Haushaltsrechnung). Alle Namen erfunden, alle Beträge Modellwerte.
Abstand zum LF1-Projekt: keine Brandt-Daten, kein Rundfunkbeitrag, keine Absenkung um genau 2 °C, kein Gaming-PC, kein Kühlschrank 400/120 kWh."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from gemeinsam import Set, feld, wahl, eur, auf, f, n, p
S = Set(); sc, kprim, rechnen = S.sc, S.kprim, S.rechnen

sc("S9-01", "grundlagen", "I",
   "Diese Ausgaben fallen jeden Monat in gleicher Höhe an und sind meist durch einen Vertrag festgelegt. Wie heißen sie?",
   ["variable Kosten", "Fixkosten", "Transfereinkommen", "Defizit"], 1,
   "Das sind Fixkosten, zum Beispiel Miete, Versicherungen oder eine Kreditrate. Variable Kosten schwanken von Monat zu Monat.",
   "AB 29, Infotext, Absatz 2")
sc("S9-02", "grundlagen", "I",
   "Wie nennt man Geld vom Staat, für das man keine direkte Gegenleistung erbringt, zum Beispiel das Kindergeld?",
   ["Erwerbseinkommen", "Überschuss", "Fixkosten", "Transfereinkommen"], 3,
   "Geld vom Staat ohne direkte Gegenleistung ist Transfereinkommen. Lohn und Gehalt sind Erwerbseinkommen, weil man dafür arbeitet.",
   "AB 29, Infotext, Absatz 1")
sc("S9-03", "grundlagen", "I",
   "Ein Haushalt gibt in einem Monat mehr Geld aus, als er einnimmt. Wie nennt man das?",
   ["Überschuss", "Rücklage", "Defizit", "Puffer"], 2,
   "Ein negativer Saldo heißt Defizit. Es muss aus dem Ersparten bezahlt werden, sonst rutscht man ins Minus. Ein positiver Saldo heißt Überschuss oder Puffer.",
   "AB 29, Infotext, Absatz 2")
S.zuordnen("S9-04", "grundlagen", "I", "Ordne die Ausgaben einer Familie zu: Fixkosten oder variable Kosten?",
   ["Fixkosten", "variable Kosten"],
   [("Kaltmiete", 0), ("Lebensmittel", 1), ("Rate für einen Kredit", 0), ("Kleidung und Schuhe", 1),
    ("Stromabschlag", 0), ("Kino und Freizeit", 1)],
   "Fixkosten sind jeden Monat gleich und durch einen Vertrag festgelegt: Miete, Kreditrate, Stromabschlag. Variable Kosten schwanken und hängen vom eigenen Verhalten ab: Lebensmittel, Kleidung, Freizeit.",
   "AB 29, Infotext, Absatz 2 und 3")

# Monatsbeträge
kv, ks, hr = 480, 156, 66
rechnen("S9-05", "grundlagen", "II",
   "Familie Nowak zahlt einige Ausgaben nicht jeden Monat (Modellwerte). Rechne jede Ausgabe auf einen Monat um.",
   [feld("Kfz-Versicherung pro Monat", eur(kv / 12)), feld("Kfz-Steuer pro Monat", eur(ks / 12)), feld("Hausratversicherung pro Monat", eur(hr / 3))],
   f"Jahresbeträge teilt man durch 12, Beträge für drei Monate durch 3. Kfz-Versicherung: {f(kv)} : 12 = {f(kv/12)}. Kfz-Steuer: {f(ks)} : 12 = {f(ks/12)}. Hausrat: {f(hr)} : 3 = {f(hr/3)}.",
   "AB 29, Infotext Absatz 2; AB 29, Aufgabe 2",
   tabelle=[["Ausgabe", "Betrag"], ["Kfz-Versicherung", "480,00 € einmal im Jahr"], ["Kfz-Steuer", "156,00 € einmal im Jahr"], ["Hausratversicherung", "66,00 € alle drei Monate"]])

# Haushaltsplan Nowak
ein = [("Nettolohn Herr Nowak", 1980), ("Nettolohn Frau Nowak", 1100), ("Kindergeld für Mila (13)", 259)]
fix = [("Kaltmiete", 850), ("Nebenkosten-Vorauszahlung mit Heizung", 230), ("Stromabschlag", 98), ("Handy und Internet", 70), ("Versicherungen", 35), ("Rate Autokredit", 120)]
var = [("Lebensmittel und Drogerie", 950), ("Kleidung", 150), ("Freizeit", 300), ("Tanken", 160), ("Sonstiges", 200)]
E, F, V = sum(b for _, b in ein), sum(b for _, b in fix), sum(b for _, b in var); sal = E - F - V
assert (E, F, V, sal) == (3339, 1403, 1760, 176)
tab = [["Posten", "Betrag pro Monat"], ["Einnahmen", ""]] + [[a, f(b)] for a, b in ein] + [["Ausgaben", ""]] + [[a, f(b)] for a, b in fix + var]
rechnen("S9-06", "klausur", "II",
   "Hier ist der Haushaltsplan von Familie Nowak für einen Monat (Modellwerte). Ordne die Ausgaben selbst in Fixkosten und variable Kosten ein und berechne.",
   [feld("Summe Einnahmen", E), feld("Summe Fixkosten", F), feld("Summe variable Kosten", V), feld("Saldo", sal),
    wahl("Der Saldo ist ein …", ["Überschuss", "Defizit"], 0)],
   f"Einnahmen: 1.980 + 1.100 + 259 = {f(E)}. Fixkosten (Miete, Nebenkosten, Strom, Handy, Versicherungen, Kredit): 850 + 230 + 98 + 70 + 35 + 120 = {f(F)}. Variable Kosten (Lebensmittel, Kleidung, Freizeit, Tanken, Sonstiges): 950 + 150 + 300 + 160 + 200 = {f(V)}. Saldo: {f(E)} − {f(F)} − {f(V)} = {f(sal)}. Er ist positiv, also ein Überschuss.",
   "AB 29, Infotext Absatz 2; AB 29, Aufgabe 3 und 4", tabelle=tab)

# Mehrkosten und neuer Saldo
e, a, nk, st = 1420, 1360, 45, 12
rechnen("S9-07", "klausur", "II",
   f"Herr Wagner (Rentner) hat {f(e)} Einnahmen und bisher {f(a)} Ausgaben im Monat. Jetzt steigt die Nebenkosten-Vorauszahlung um {f(nk)} und der Stromabschlag um {f(st)} im Monat (Modellwerte). Berechne.",
   [feld("Mehrkosten pro Monat", nk + st), feld("Mehrkosten pro Jahr", (nk + st) * 12), feld("Neuer Saldo pro Monat", e - a - nk - st)],
   f"Mehrkosten: {f(nk)} + {f(st)} = {f(nk+st)} im Monat, × 12 = {f((nk+st)*12)} im Jahr. Neuer Saldo: {f(e)} − ({f(a)} + {f(nk+st)}) = {f(e-a-nk-st)}. Es bleiben nur noch 3 € übrig.",
   "AB 29, Aufgabe 5; AB 31, Fall 5")

# Anteil in %
e, s_, nk = 2840, 105, 245
ant = round((s_ + nk) / e * 100, 2)
rechnen("S9-08", "klausur", "II",
   f"Familie Schulz hat {f(e)} Einnahmen im Monat. Sie zahlt {f(s_)} Stromabschlag und {f(nk)} Nebenkosten-Vorauszahlung mit Heizung (Modellwerte). Wie viel Prozent der Einnahmen zahlt sie für Strom und Nebenkosten? Runde auf zwei Nachkommastellen.",
   [feld("Strom und Nebenkosten zusammen", s_ + nk), feld("Anteil an den Einnahmen", ant, "%")],
   f"Teil: {f(s_)} + {f(nk)} = {f(s_+nk)}. Anteil = Teil : Ganzes × 100 = 350 : 2.840 × 100 = " + f"{(s_+nk)/e*100:.4f}".replace(".", ",") + f" %, gerundet {p(ant)}.",
   "AB 29, Infotext Absatz 3; AB 29, Aufgabe 5c")

# Tarifwechsel
kwh, gp, ap, alt = 2300, 9.50, 0.29, 82
jk = eur(gp * 12 + kwh * ap); ab = auf(jk / 12)
rechnen("S9-09", "klausur", "II",
   f"Kemal verbraucht {n(kwh)} kWh im Jahr und zahlt jetzt {alt} € Abschlag im Monat. Er wechselt in einen Tarif mit 9,50 € Grundpreis pro Monat und 29 ct je kWh (Modellwerte). Berechne. Runde den Abschlag auf volle Euro auf.",
   [feld("Jahreskosten im neuen Tarif", jk), feld("Neuer Abschlag pro Monat", ab, nachkomma=0), feld("Ersparnis pro Monat", alt - ab)],
   f"Jahreskosten: 12 × 9,50 € + 2.300 kWh × 0,29 € = 114,00 € + 667,00 € = {f(jk)}. Abschlag: {f(jk)} : 12 = {f(jk/12)}, aufgerundet {ab} €. Ersparnis: {alt} € − {ab} € = {alt-ab},00 € im Monat.",
   "AB 30, Aufgabe 1; Stunde 7")

# Strom sparen
ap = 0.32; M = [("Standby: Steckdosenleiste mit Schalter", 80), ("LED-Lampen statt alter Lampen", 60), ("Wäsche auf der Leine statt im Trockner", 180)]
ers = [eur(k * ap) for _, k in M]; summe = eur(sum(ers)); mon = eur(summe / 12)
rechnen("S9-10", "grundlagen", "II",
   "Nico und Lea wollen in ihrer WG Strom sparen. Sie zahlen 32 ct je kWh (Modellwerte). Berechne die Ersparnis. Runde die Ersparnis pro Monat auf Cent.",
   [feld(f"Ersparnis pro Jahr: {m}", e) for (m, _), e in zip(M, ers)] + [feld("Ersparnis pro Jahr gesamt", summe), feld("Ersparnis pro Monat", mon)],
   "Ersparnis = eingesparte kWh × Arbeitspreis. " + " ".join(f"{k} kWh × 0,32 € = {f(e)}." for (_, k), e in zip(M, ers)) + f" Summe: {f(summe)} im Jahr, : 12 = " + f"{summe/12:.4f}".replace(".", ",") + f" €, gerundet {f(mon)} im Monat. Der Grundpreis bleibt gleich.",
   "AB 30, Infotext Absatz 1; AB 30, Aufgabe 2",
   tabelle=[["Maßnahme", "eingesparte kWh pro Jahr"]] + [[m, f"{k} kWh"] for m, k in M])

# Gerät
w, h, tage, apc = 2500, 2, 100, 0.30
kwh = w / 1000 * h * tage; kost = eur(kwh * apc)
rechnen("S9-11", "klausur", "II",
   f"Familie Schulz hat einen Wäschetrockner mit {n(w)} Watt. Eine Ladung dauert {h} Stunden, im Jahr sind es {tage} Ladungen. Der Strom kostet 30 ct je kWh (Modellwerte). Berechne.",
   [feld("Stromverbrauch pro Jahr", int(kwh), "kWh", 0), feld("Stromkosten pro Jahr", kost)],
   f"{n(w)} Watt = 2,5 kW. Verbrauch: 2,5 kW × {h} Stunden × {tage} Ladungen = {int(kwh)} kWh. Kosten: {int(kwh)} kWh × 0,30 € = {f(kost)} im Jahr.",
   "AB 30, Infotext Absatz 1; AB 31, Fall 2")

# Heizen
von, bis, hk = 24, 20, 1500
pz = (von - bis) * 6; ej = eur(hk * pz / 100); em = eur(ej / 12)
rechnen("S9-12", "klausur", "II",
   f"Familie Demir heizt ihre Wohnung bisher auf {von} °C. Die Heizung kostet {f(hk)} im Jahr (Modellwert). Jetzt will sie auf {bis} °C heizen. Nutze die Faustregel: Jedes Grad weniger spart etwa 6 %.",
   [feld("Ersparnis in Prozent", pz, "%", 0), feld("Ersparnis pro Jahr", ej), feld("Ersparnis pro Monat", em)],
   f"{von - bis} Grad weniger × 6 % = {pz} %. {f(hk)} × {pz} % = {f(ej)} im Jahr. {f(ej)} : 12 = {f(em)} im Monat. Die 6 % sind eine Faustregel, das Ergebnis ist ein Schätzwert.",
   "AB 30, Infotext Absatz 2; AB 30, Aufgabe 3")

# Gefrierschrank
alt_k, neu_k, preis, apc = 300, 150, 450, 0.30
ek = alt_k - neu_k; ej = eur(ek * apc); jahre = round(preis / ej, 2)
rechnen("S9-13", "klausur", "III",
   f"Herr Özkans alter Gefrierschrank verbraucht {alt_k} kWh im Jahr. Ein neuer, sparsamer Gefrierschrank verbraucht {neu_k} kWh und kostet {f(preis)}. Der Strom kostet 30 ct je kWh (Modellwerte). Berechne.",
   [feld("Eingesparte kWh pro Jahr", ek, "kWh", 0), feld("Ersparnis pro Jahr", ej), feld("Nach wie vielen Jahren hat sich das Gerät bezahlt gemacht?", jahre, "Jahre", 0)],
   f"{alt_k} − {neu_k} = {ek} kWh. {ek} kWh × 0,30 € = {f(ej)} im Jahr. {f(preis)} : {f(ej)} = {jahre:g} Jahre. Danach spart er jedes Jahr {f(ej)}.".replace("10.0", "10"),
   "AB 31, Fall 3")
assert jahre == 10

# Neuer Saldo mit Rücklagenziel
saldo, er = -22.00, [("Tarifwechsel", 18.00), ("Strom sparen", 9.50), ("Einkaufsliste und Wochenplan", 35.00)]
se = eur(sum(b for _, b in er)); ns = eur(saldo + se)
rechnen("S9-14", "klausur", "II",
   "Familie Krüger hat ein Defizit von 22,00 € im Monat. Sie plant diese Ersparnisse pro Monat: Tarifwechsel 18,00 €, Strom sparen 9,50 €, Einkaufsliste und Wochenplan 35,00 € (Modellwerte). Die Familie möchte jeden Monat mindestens 50 € als Rücklage zurücklegen.",
   [feld("Summe der Ersparnisse", se), feld("Neuer Saldo", ns), wahl("Erreicht die Familie ihr Ziel?", ["ja", "nein"], 0 if ns >= 50 else 1)],
   f"Ersparnisse: 18,00 € + 9,50 € + 35,00 € = {f(se)}. Neuer Saldo: −22,00 € + {f(se)} = {f(ns)}. Das sind weniger als 50 €, das Ziel ist noch nicht erreicht.",
   "AB 30, Aufgabe 4")

sc("S9-15", "klausur", "II",
   "Lara wohnt zur Miete. Ihre Heizung bezahlt sie über die Nebenkosten an den Vermieter. Sie heizt ab jetzt weniger. Wann merkt sie die Ersparnis im Geldbeutel?",
   ["schon mit der Vorauszahlung im nächsten Monat",
    "mit der nächsten Abrechnung des Vermieters",
    "erst, wenn sie aus der Wohnung ganz auszieht",
    "gar nicht, die Vorauszahlung ist für immer fest"], 1,
   "Die Vorauszahlung an den Vermieter bleibt bis zur nächsten Abrechnung gleich. Die Ersparnis kommt erst mit der Nebenkostenabrechnung zurück, als Guthaben oder niedrigere Vorauszahlung.",
   "AB 30, Infotext, Absatz 2")
sc("S9-16", "klausur", "II",
   "Herr Wagner hat ein Defizit. Ein Freund rät: „Senk einfach deinen Stromabschlag.“ Warum ist das keine gute Idee?",
   ["Der Verbrauch bleibt gleich, am Jahresende droht eine Nachzahlung.",
    "Der Versorger darf dann sofort und ohne Warnung den Strom sperren.",
    "Der Grundpreis des Stromtarifs steigt dann automatisch mit an.",
    "Herr Wagner verliert dadurch sein Recht auf Wohngeld vom Staat."], 0,
   "Ein niedrigerer Abschlag ändert nichts am Verbrauch. Am Ende des Jahres kommt dann eine hohe Nachzahlung.",
   "AB 30, Infotext, Absatz 3")
sc("S9-17", "grundlagen", "I",
   "Wie warm sollte es laut Umweltbundesamt im Wohnzimmer höchstens sein?",
   ["18 °C", "20 °C", "22 °C", "24 °C"], 1,
   "Das Umweltbundesamt empfiehlt im Wohnzimmer höchstens 20 °C, in der Küche 18 °C und im Schlafzimmer 17 °C.",
   "AB 30, Infotext, Absatz 2")
sc("S9-18", "grundlagen", "II",
   "Emma ist jeden Tag acht Stunden bei der Arbeit. Was ist beim Heizen in dieser Zeit richtig?",
   ["die Heizung ganz ausschalten",
    "das Fenster gekippt lassen",
    "die Heizung voll aufdrehen",
    "auf etwa 18 °C absenken"], 3,
   "Wer einige Stunden weg ist, senkt die Temperatur nur auf etwa 18 °C ab. Ganz ausschalten ist riskant, weil die Wohnung nicht unter etwa 16 °C abkühlen soll (Schimmel). Ein gekipptes Fenster verschwendet Heizenergie.",
   "AB 30, Infotext, Absatz 2")
kprim("S9-19", "grundlagen", "I", "Familie Nowak sammelt Tipps zum Heizen und Strom sparen. Prüfe, ob die Tipps richtig sind.",
   [("Mehrmals am Tag 5 bis 10 Minuten mit weit geöffnetem Fenster lüften.", True),
    ("Das Fenster den ganzen Tag gekippt lassen, das spart Heizenergie.", False),
    ("Geräte ganz ausschalten statt Standby, das spart Strom.", True),
    ("Die Wohnung ruhig auf 12 °C abkühlen lassen, das spart am meisten.", False)],
   "Stoßlüften ist richtig, ein dauerhaft gekipptes Fenster verschwendet Heizenergie. Standby verbraucht weiter Strom. Die Wohnung soll nicht unter etwa 16 °C abkühlen, sonst kann sich Schimmel bilden.",
   "AB 30, Infotext, Absatz 1 und 2")
kprim("S9-20", "klausur", "II",
   "Frau Lehmann hat wenig Einkommen. Sie soll 390 € Nebenkosten nachzahlen und hat kaum Erspartes. Prüfe die Aussagen.",
   [("Sie kann den Vermieter fragen, ob sie in Raten zahlen darf.", True),
    ("Sie kann prüfen lassen, ob sie Wohngeld bekommt.", True),
    ("Im Wohngeld ist auch ein Anteil für die Heizkosten enthalten.", True),
    ("Die Verbraucherzentrale und die Schuldnerberatung können sie beraten.", True)],
   "Alle vier Aussagen sind richtig. Bei einer Nachzahlung kann man nach Raten fragen. Wohngeld ist ein Zuschuss zu den Wohnkosten mit einem Anteil für Heizkosten. Verbraucherzentrale und Schuldnerberatung helfen, wenn man nicht weiterweiß.",
   "AB 30, Infotext, Absatz 3")
kprim("S9-21", "grundlagen", "I", "Prüfe, ob die Aussagen zu Einnahmen und Ausgaben richtig sind.",
   [("Kindergeld ist Transfereinkommen.", True),
    ("Das Kindergeld beträgt im Jahr 2026 259 € pro Kind und Monat.", True),
    ("Der Lohn für eine Arbeit ist Transfereinkommen.", False),
    ("Fixkosten kann man kurzfristig leicht ändern.", False)],
   "Kindergeld ist Geld vom Staat ohne Gegenleistung, also Transfereinkommen; 2026 sind es 259 € pro Kind und Monat. Lohn ist Erwerbseinkommen. Fixkosten sind meist durch Verträge festgelegt und kurzfristig kaum änderbar.",
   "AB 29, Infotext, Absatz 1 und 2")
kprim("S9-22", "klausur", "II", "Tim wohnt zur Miete. Prüfe die Aussagen zu den Nebenkosten.",
   [("Die Heizung bezahlen Mieter oft über die Nebenkosten an den Vermieter.", True),
    ("Der Vermieter rechnet die Nebenkosten einmal im Jahr ab.", True),
    ("Nach der Abrechnung darf der Vermieter die Vorauszahlung anpassen und muss das in Textform mitteilen.", True),
    ("Hat Tim zu viel vorausgezahlt, bekommt er das Geld nicht zurück.", False)],
   "Mieter zahlen die Heizung oft als Vorauszahlung über die Nebenkosten. Einmal im Jahr wird abgerechnet: zu wenig gezahlt heißt nachzahlen, zu viel gezahlt heißt Geld zurück. Danach darf der Vermieter die Vorauszahlung anpassen, in Textform.",
   "AB 29, Infotext, Absatz 3")

S.speichern(9, titel="Haushaltsrechnung",
  untertitel="Einnahmen, Ausgaben, Saldo, Energieanteil, Sparen und Hilfen",
  kurzErklaert=[
    "Ein Haushaltsplan zeigt alle Einnahmen und Ausgaben eines Monats. Lohn und Gehalt sind Erwerbseinkommen, Geld vom Staat ohne Gegenleistung wie das Kindergeld (2026: 259 € pro Kind und Monat) ist Transfereinkommen. Fixkosten sind jeden Monat gleich und meist durch Verträge festgelegt, zum Beispiel Miete oder Stromabschlag. Variable Kosten schwanken, zum Beispiel Lebensmittel oder Freizeit. Ausgaben, die man nur jährlich zahlt, teilt man durch 12, solche für drei Monate durch 3 [1][2].",
    "Einnahmen minus alle Ausgaben ergibt den Saldo. Ist er positiv, ist es ein Überschuss (auch Puffer genannt), ist er negativ, ein Defizit. Wie stark Energiekosten belasten, zeigt ihr Anteil an den Einnahmen: Teil : Ganzes × 100. Mieter zahlen die Heizung oft als Vorauszahlung über die Nebenkosten; der Vermieter rechnet einmal im Jahr ab und darf die Vorauszahlung danach in Textform anpassen [1][3].",
    "Wer ein Defizit hat, prüft zuerst seine Verträge und spart dann Energie: Eingesparte kWh mal Arbeitspreis ergibt die Ersparnis, Leistung in kW mal Stunden ergibt kWh. Beim Heizen gilt als Faustregel: Jedes Grad weniger spart etwa 6 % Heizenergie; im Wohnzimmer reichen 20 °C, und man lüftet kurz mit weit offenem Fenster, statt es dauerhaft zu kippen. Den Abschlag einfach zu senken hilft nicht. Reicht das Geld nicht, kann man nach Raten fragen, Wohngeld prüfen lassen und sich beraten lassen [1][4]."],
  quellen=["[1] Verbraucherzentrale: Check dein Budget; Energiekosten im Griff (verbraucherzentrale.de)", "[2] Bundesfamilienministerium: Kindergeld (familienportal.de)",
           "[3] Bürgerliches Gesetzbuch, Regeln zu Nebenkosten (gesetze-im-internet.de/bgb)", "[4] Umweltbundesamt: Heizen, Raumtemperatur (umweltbundesamt.de)"],
  hinweis="Alle Namen sind erfunden. Alle Beträge sind Modellwerte. Die 6-%-Regel ist eine Faustregel.")
