/* Rechentrainer: erzeugt Rechenaufgaben mit neuen Zahlen (Modellwerte).
   Gerechnet wird in Cent (ganze Zahlen), damit keine Rundungsfehler entstehen. */
(function () {
  "use strict";
  var NAMEN = ["Aylin", "Nico", "Emma", "Kemal", "Frau Albers", "Herr Wagner", "Finn", "Marek", "Tarek", "Frau Demir", "Lara", "Jonah", "Herr Özkan", "Frau Lehmann"];
  function zufall(min, max, schritt) { schritt = schritt || 1; var n = Math.floor((max - min) / schritt) + 1; return min + schritt * Math.floor(Math.random() * n); }
  function wahl(liste) { return liste[Math.floor(Math.random() * liste.length)]; }
  function tz(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function euro(cent) { var neg = cent < 0; cent = Math.abs(Math.round(cent)); var s = tz(Math.floor(cent / 100)) + "," + String(cent % 100).padStart(2, "0") + " €"; return neg ? "−" + s : s; }
  function ct(c) { return c + " ct"; }
  function ctEuro(c) { return "0," + String(c).padStart(2, "0") + " €"; }
  function aufrunden(centJahr) { return Math.ceil(centJahr / 1200); } // Jahreskosten in Cent -> Abschlag in vollen Euro
  function rund(cent, ab) { return euro(cent) + " : 12 = " + euro(Math.round(cent / 12)) + (cent % 1200 === 0 ? ", glatt, nichts aufzurunden" : ", aufgerundet " + ab + " €"); }
  function feld(label, cent, einheit, nachkomma) { return { label: label, loesung: cent, einheit: einheit || "€", nachkomma: nachkomma === undefined ? 2 : nachkomma }; }

  var G = {};
  G.jahreskosten = function () {
    var name = wahl(NAMEN), kwh = zufall(1200, 5200, 50), gp = zufall(800, 1600, 50), ap = zufall(26, 40);
    var gpJ = gp * 12, vk = kwh * ap, jk = gpJ + vk, ab = aufrunden(jk);
    return { titel: "Jahreskosten und Abschlag", format: "rechnen",
      stamm: name + " verbraucht " + tz(kwh) + " kWh Strom im Jahr. Tarif: Grundpreis " + euro(gp) + " pro Monat, Arbeitspreis " + ct(ap) + " je kWh. Berechne. Runde den Abschlag auf volle Euro auf.",
      felder: [feld("Grundpreis pro Jahr", gpJ / 100), feld("Verbrauchskosten", vk / 100), feld("Jahreskosten", jk / 100), feld("Abschlag pro Monat", ab, "€", 0)],
      erklaerung: "Grundpreis: 12 × " + euro(gp) + " = " + euro(gpJ) + ". Verbrauch: " + tz(kwh) + " kWh × " + ctEuro(ap) + " = " + euro(vk) + ". Jahreskosten: " + euro(gpJ) + " + " + euro(vk) + " = " + euro(jk) + ". Abschlag: " + rund(jk, ab) + "." };
  };
  G.abrechnung = function () {
    var name = wahl(NAMEN), alt = zufall(10000, 60000), v = zufall(1200, 5000, 10), gp = zufall(800, 1600, 50), ap = zufall(26, 40);
    var schaetz = v + (Math.random() < 0.5 ? -1 : 1) * zufall(200, 700, 50);
    var abAlt = aufrunden(gp * 12 + schaetz * ap);
    var k = gp * 12 + v * ap, gez = abAlt * 1200, d = k - gez;
    if (d === 0) return G.abrechnung();
    var neu = aufrunden(k);
    return { titel: "Jahresabrechnung", format: "rechnen",
      stamm: "Jahresabrechnung von " + name + ". Es wurde jeden Monat ein Abschlag von " + abAlt + " € gezahlt. Berechne. Runde den neuen Abschlag auf volle Euro auf.",
      tabelle: [["Angabe", "Wert"], ["Zählerstand alt", tz(alt) + " kWh"], ["Zählerstand neu", tz(alt + v) + " kWh"], ["Tarif", "Grundpreis " + euro(gp) + " pro Monat, Arbeitspreis " + ct(ap) + " je kWh"]],
      felder: [feld("Verbrauch im Jahr", v, "kWh", 0), feld("Wirkliche Jahreskosten", k / 100), feld("Gezahlte Abschläge im Jahr", gez / 100),
        { label: "Ergebnis der Abrechnung", typ: "auswahl", optionen: ["Nachzahlung", "Guthaben"], loesung: d > 0 ? 0 : 1 },
        feld("Betrag", Math.abs(d) / 100), feld("Neuer Abschlag pro Monat", neu, "€", 0)],
      erklaerung: "Verbrauch: " + tz(alt + v) + " − " + tz(alt) + " = " + tz(v) + " kWh. Kosten: 12 × " + euro(gp) + " + " + tz(v) + " kWh × " + ctEuro(ap) + " = " + euro(k) + ". Gezahlt: 12 × " + abAlt + ",00 € = " + euro(gez) + ". " +
        (d > 0 ? "Die Kosten sind höher als die Abschläge, also Nachzahlung: " + euro(k) + " − " + euro(gez) : "Die Abschläge sind höher als die Kosten, also Guthaben: " + euro(gez) + " − " + euro(k)) + " = " + euro(Math.abs(d)) + ". Neuer Abschlag: " + rund(k, neu) + "." };
  };
  G.preiserhoehung = function () {
    var name = wahl(NAMEN), kwh = zufall(1000, 4500, 100), alt = zufall(26, 36), plus = zufall(2, 8);
    var m = kwh * plus;
    return { titel: "Preiserhöhung", format: "rechnen",
      stamm: name + " verbraucht " + tz(kwh) + " kWh im Jahr. Der Arbeitspreis steigt von " + ct(alt) + " auf " + ct(alt + plus) + " je kWh. Der Grundpreis bleibt gleich. Wie viel muss " + name.replace(/^(Herr|Frau) /, "$1 ") + " im Jahr mehr bezahlen?",
      felder: [feld("Mehrkosten pro Jahr", m / 100)],
      erklaerung: "Der Preis steigt um " + plus + " ct je kWh. " + tz(kwh) + " kWh × " + ctEuro(plus) + " = " + euro(m) + " mehr im Jahr." };
  };
  G.paket = function () {
    var name = wahl(NAMEN), menge = zufall(15, 40) * 100, preis = zufall(menge * 28, menge * 36, 1000), extra = zufall(40, 52);
    var v = menge + (Math.random() < 0.65 ? 1 : -1) * zufall(1, 6) * 100;
    var mehr = Math.max(0, v - menge), k = preis + mehr * extra;
    return { titel: "Pakettarif", format: "rechnen",
      stamm: name + " hat einen Pakettarif: " + euro(preis) + " für " + tz(menge) + " kWh im Jahr. Jede weitere kWh kostet " + ct(extra) + ". Wer weniger verbraucht, bekommt nichts zurück. Verbrauch: " + tz(v) + " kWh. Wie viel kostet der Strom im Jahr?",
      felder: [feld("Kosten im Jahr", k / 100)],
      erklaerung: mehr > 0 ? (tz(mehr) + " kWh mehr als im Paket. " + euro(preis) + " + " + tz(mehr) + " kWh × " + ctEuro(extra) + " = " + euro(k) + ".") : ("Der Verbrauch liegt unter der Paketmenge. Es gibt nichts zurück, die Kosten bleiben " + euro(preis) + ".") };
  };
  G.bonus = function () {
    var name = wahl(NAMEN), kwh = zufall(1200, 4500, 100), gp = zufall(600, 1400, 50), ap = zufall(28, 38), j2 = gp * 12 + kwh * ap, bonus = zufall(5, Math.max(5, Math.min(20, Math.floor(j2 * 0.25 / 1000)))) * 1000;
    var j1 = j2 - bonus;
    return { titel: "Neukundenbonus", format: "rechnen",
      stamm: name + " verbraucht " + tz(kwh) + " kWh im Jahr. Tarif: Grundpreis " + euro(gp) + " pro Monat, Arbeitspreis " + ct(ap) + " je kWh, Neukundenbonus " + euro(bonus) + " nur im ersten Jahr. Berechne die Kosten. Im zweiten Jahr gelten die gleichen Preise.",
      felder: [feld("Kosten 1. Jahr", j1 / 100), feld("Kosten 2. Jahr", j2 / 100), feld("Kosten für beide Jahre zusammen", (j1 + j2) / 100)],
      erklaerung: "Ohne Bonus: 12 × " + euro(gp) + " + " + tz(kwh) + " kWh × " + ctEuro(ap) + " = " + euro(j2) + ". 1. Jahr: " + euro(j2) + " − " + euro(bonus) + " = " + euro(j1) + ". 2. Jahr: " + euro(j2) + ". Zusammen: " + euro(j1 + j2) + "." };
  };

  window.TRAINER = {
    7: [{ key: "jahreskosten", name: "Jahreskosten und Abschlag" }, { key: "abrechnung", name: "Jahresabrechnung" },
        { key: "bonus", name: "Neukundenbonus über zwei Jahre" }, { key: "paket", name: "Pakettarif" }, { key: "preiserhoehung", name: "Preiserhöhung" }],
    neu: function (key) { var a = G[key](); a.id = "Trainer"; a.punkte = a.felder.length; a.modellwerte = true; return a; },
    _G: G
  };
})();
