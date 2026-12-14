"""Gemeinsame Helfer für die Aufgaben-Generatoren."""
import json, math, pathlib

def eur(x): return round(x + 1e-9, 2)
def auf(x): return math.ceil(round(x, 2) - 1e-9)
def n(x): return f"{x:,}".replace(",", ".")
def f(b):
    return f"{b:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"
def p(x): return f"{x:.2f}".replace(".", ",") + " %"

class Set:
    def __init__(self): self.A = []
    def sc(self, id, stufe, afb, stamm, opts, richtig, erkl, fund, tabelle=None):
        self.A.append(dict(id=id, stufe=stufe, afb=afb, format="sc", punkte=1, stamm=stamm, **({"tabelle": tabelle} if tabelle else {}),
            optionen=[{"text": t, "richtig": i == richtig} for i, t in enumerate(opts)], erklaerung=erkl, fundstelle=fund))
    def kprim(self, id, stufe, afb, stamm, aussagen, erkl, fund):
        assert len(aussagen) == 4
        self.A.append(dict(id=id, stufe=stufe, afb=afb, format="kprim", punkte=2, stamm=stamm,
            aussagen=[{"text": t, "richtig": r} for t, r in aussagen], erklaerung=erkl, fundstelle=fund))
    def zuordnen(self, id, stufe, afb, stamm, gruppen, elemente, erkl, fund):
        self.A.append(dict(id=id, stufe=stufe, afb=afb, format="zuordnen", punkte=2, stamm=stamm, gruppen=gruppen,
            elemente=[{"text": t, "gruppe": g} for t, g in elemente], erklaerung=erkl, fundstelle=fund))
    def rechnen(self, id, stufe, afb, stamm, felder, erkl, fund, tabelle=None):
        self.A.append(dict(id=id, stufe=stufe, afb=afb, format="rechnen", punkte=len(felder), stamm=stamm,
            **({"tabelle": tabelle} if tabelle else {}), felder=felder, erklaerung=erkl, fundstelle=fund))
    def speichern(self, stunde, **kopf):
        ids = [a["id"] for a in self.A]; assert len(ids) == len(set(ids)), "doppelte IDs"
        d = dict(stunde=stunde, **kopf, aufgaben=self.A)
        ziel = pathlib.Path(__file__).resolve().parent.parent / "daten" / f"stunde{stunde}.json"
        ziel.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(self.A), "Aufgaben ->", ziel)

def feld(label, wert, einheit="€", nachkomma=2):
    return {"label": label, "loesung": wert, "einheit": einheit, "nachkomma": nachkomma}
def wahl(label, optionen, richtig):
    return {"label": label, "typ": "auswahl", "optionen": optionen, "loesung": richtig}
