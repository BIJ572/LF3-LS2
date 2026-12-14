"""Erzeugt pruefung/Pruefpaket_Stunde<N>.md: alle Aufgaben mit Lösung und Lösungsweg, zum Prüfen durch Gemini.
Aufruf: python3 werkzeuge/pruefpaket.py 7"""
import json, sys, pathlib, subprocess
n = sys.argv[1]
root = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((root / "daten" / f"stunde{n}.json").read_text(encoding="utf-8"))
def z(x, nk): s = f"{x:,.{nk}f}"; return s.replace(",", "X").replace(".", ",").replace("X", ".")
L = [f"# Prüfpaket Stunde {n}: {d['titel']}", "",
     "Alle Übungsaufgaben der Übungsseite mit Lösung (✔) und Lösungsweg. Alle Namen erfunden, alle Preise Modellwerte.", "",
     "Bewertung wie in der Klausur: Single Choice 1 P; Multiple Choice (je Aussage richtig/falsch) 4 von 4 = 2 P, 3 von 4 = 1 P; Zuordnen: alle richtig = 2 P, ein Fehler = 1 P, sonst 0 P; Rechnen 1 P je Feld. Abschläge werden auf volle Euro aufgerundet.", "",
     "## Kurz erklärt (Lesetext auf der Seite)", ""] + [p + "\n" for p in d["kurzErklaert"]] + ["Quellen: " + " · ".join(d["quellen"]), ""]
for a in d["aufgaben"]:
    art = {"sc": "Single Choice", "kprim": "Multiple Choice", "rechnen": "Rechnen", "zuordnen": "Zuordnen"}[a["format"]]
    L += [f"## {a['id']} · {art} · {'Grundlagen' if a['stufe']=='grundlagen' else 'Klausurniveau'} · AFB {a['afb']}", "", a["stamm"], ""]
    if a.get("tabelle"):
        t = a["tabelle"]; L += ["| " + " | ".join(t[0]) + " |", "|" + "---|" * len(t[0])] + ["| " + " | ".join(r) + " |" for r in t[1:]] + [""]
    if a["format"] == "sc":
        L += [f"- {'ABCDE'[i]}) {o['text']}{'  ✔' if o['richtig'] else ''}" for i, o in enumerate(a["optionen"])]
    elif a["format"] == "kprim":
        L += [f"{i+1}. {o['text']} → **{'richtig' if o['richtig'] else 'falsch'}**" for i, o in enumerate(a["aussagen"])]
    elif a["format"] == "zuordnen":
        L += [f"- {e['text']} → **{a['gruppen'][e['gruppe']]}**" for e in a["elemente"]]
    else:
        for f in a["felder"]:
            w = f["optionen"][f["loesung"]] if f.get("typ") == "auswahl" else z(f["loesung"], f["nachkomma"]) + " " + f["einheit"]
            L.append(f"- {f['label']}: **{w}**")
    L += ["", f"**Lösungsweg/Begründung:** {a['erklaerung']}", "", f"*Fundstelle im Unterrichtsmaterial:* {a['fundstelle']}", ""]
GRENZEN = {
 "7": "Grenzen: Verbrauch 1.000–5.200 kWh, Grundpreis 6,00–16,00 € pro Monat, Arbeitspreis 26–40 ct. Jahresabrechnung: Der alte Abschlag beruht auf einer Schätzung, die 200–700 kWh vom wirklichen Verbrauch abweicht, daher gibt es immer eine Nachzahlung oder ein Guthaben (nie 0 €). Pakettarif: 1.500–4.000 kWh, effektiv 28–36 ct je kWh im Paket, Verbrauch weicht 100–600 kWh von der Paketmenge ab (nie gleich), Mehrverbrauch 40–52 ct. Bonus 50–200 €, höchstens 25 % der Jahreskosten. Preiserhöhung 2–8 ct.",
 "9": "Grenzen: Monatsbeträge 5–60 €, als Jahres- oder Quartalsbetrag vorgegeben (immer glatt teilbar). Haushaltsplan: vier Fixkosten und drei variable Kosten aus realistischen Spannen (z. B. Kaltmiete 450–1.100 €, Lebensmittel 200–950 €), Saldo zwischen −120 € und +150 €, nie 0 €. Energieanteil: Einnahmen 1.100–4.200 €, Strom 45–160 €, Nebenkosten 120–320 €. Strom sparen: drei Maßnahmen mit Richtwerten (z. B. Standby 40–140 kWh, Leine statt Trockner 100–300 kWh), 28–40 ct. Geräte: Föhn, Heizlüfter, Backofen, Wäschetrockner, Klimagerät mit 1.000–2.500 W, 0,5–3 Stunden an 20–240 Tagen. Heizen: 21→20, 22→21, 23→20, 24→20 oder 25→21 °C (nie genau 2 Grad, um nicht den LF1-Fachcheck vorwegzunehmen), Heizkosten 900–2.400 € pro Jahr, Faustregel 6 % je Grad.",
}
# Rechentrainer: Regeln + Beispiele
tr = root / "js" / "trainer.js"
if tr.exists():
    js = f"""global.window={{}};require({json.dumps(str(tr))});const T=window.TRAINER;const out=[];
for(const t of (T[{n}]||[])){{for(let i=0;i<2;i++){{const a=T.neu(t.key);out.push({{name:t.name,a}});}}}}console.log(JSON.stringify(out));"""
    try:
        bsp = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
        if not bsp: raise LookupError
        L += ["## Rechentrainer (Zufallszahlen)", "",
              "Der Rechentrainer erzeugt Aufgaben mit zufälligen Zahlen und rechnet die Lösung selbst (in Cent, ohne Rundungsfehler). " + GRENZEN.get(n, "") + " Hier je zwei Beispiele, die der Trainer erzeugt hat:", ""]
        for b in bsp:
            a = b["a"]; L += [f"### {b['name']}", "", a["stamm"], ""]
            if a.get("tabelle"): L += ["| " + " | ".join(a["tabelle"][0]) + " |", "|---|---|"] + ["| " + " | ".join(r) + " |" for r in a["tabelle"][1:]] + [""]
            for f in a["felder"]:
                w = f["optionen"][f["loesung"]] if f.get("typ") == "auswahl" else z(f["loesung"], f["nachkomma"]) + " " + f["einheit"]
                L.append(f"- {f['label']}: **{w}**")
            L += ["", f"**Lösungsweg:** {a['erklaerung']}", ""]
    except LookupError:
        pass
    except Exception as e:
        L += [f"(Rechentrainer-Beispiele konnten nicht erzeugt werden: {e})"]
ziel = root / "pruefung" / f"Pruefpaket_Stunde{n}.md"; ziel.parent.mkdir(exist_ok=True)
ziel.write_text("\n".join(L), encoding="utf-8"); print(ziel)
