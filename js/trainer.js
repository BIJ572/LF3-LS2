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

  // ---------- Stunde 9: Haushaltsrechnung ----------
  function prozent(teil, ganz) { return Math.round(teil * 10000 / ganz) / 100; }
  function pz(x) { return String(x.toFixed(2)).replace(".", ",") + " %"; }
  G.monat = function () {
    // [Name, Teiler, Monatsbetrag min/max in Cent] (Modellwerte, realistische Spannen)
    var POOL = [["Kfz-Versicherung", 12, 2500, 6000], ["Kfz-Steuer", 12, 1000, 3000], ["Haftpflichtversicherung", 12, 500, 1500], ["Hausratversicherung", 3, 500, 2000], ["Wasser-Abschlag", 3, 1500, 4500], ["Vereinsbeitrag", 12, 800, 2500], ["Zeitschriften-Abo", 3, 500, 1500]];
    var name = wahl(NAMEN), teile = POOL.slice().sort(function () { return Math.random() - 0.5; }).slice(0, 3);
    var zeilen = teile.map(function (t) { var proMonat = zufall(t[2], t[3], 50); return { name: t[0], teiler: t[1], betrag: proMonat * t[1], monat: proMonat }; });
    return { titel: "Auf den Monat umrechnen", format: "rechnen",
      stamm: name + " zahlt einige Ausgaben nicht jeden Monat. Rechne jede Ausgabe auf einen Monat um.",
      tabelle: [["Ausgabe", "Betrag"]].concat(zeilen.map(function (z) { return [z.name, euro(z.betrag) + (z.teiler === 12 ? " einmal im Jahr" : " alle drei Monate")]; })),
      felder: zeilen.map(function (z) { return feld(z.name + " pro Monat", z.monat / 100); }),
      erklaerung: "Jahresbeträge teilt man durch 12, Beträge für drei Monate durch 3. " + zeilen.map(function (z) { return z.name + ": " + euro(z.betrag) + " : " + z.teiler + " = " + euro(z.monat) + "."; }).join(" ") };
  };
  G.saldo = function () {
    var MIETE = ["Kaltmiete", 400, 750, 10];
    var FIX = [["Nebenkosten-Vorauszahlung", 120, 320, 5], ["Stromabschlag", 45, 160, 1], ["Handy und Internet", 20, 90, 5], ["Versicherungen", 15, 60, 1], ["Kreditrate", 60, 250, 10], ["Deutschlandticket", 63, 63, 1]];
    var VAR = [["Lebensmittel und Drogerie", 200, 450, 10], ["Kleidung", 30, 180, 10], ["Freizeit", 50, 300, 10], ["Tanken", 60, 200, 10], ["Sonstiges", 30, 200, 10]];
    var name = wahl(NAMEN);
    function ziehe(pool, k) { return pool.slice().sort(function () { return Math.random() - 0.5; }).slice(0, k).map(function (t) { return [t[0], zufall(t[1], t[2], t[3])]; }); }
    var fix = ziehe([MIETE], 1).concat(ziehe(FIX, 3)), vari = ziehe(VAR, 3);
    var F = fix.reduce(function (s, x) { return s + x[1]; }, 0), V = vari.reduce(function (s, x) { return s + x[1]; }, 0);
    var E = F + V + zufall(-120, 150, 1); if (E === F + V) E += 7;
    var saldo = E - F - V;
    var zeilen = fix.concat(vari).sort(function () { return Math.random() - 0.5; });
    return { titel: "Haushaltsplan und Saldo", format: "rechnen",
      stamm: name + " hat " + euro(E * 100) + " Einnahmen im Monat. Hier sind die Ausgaben. Ordne sie selbst in Fixkosten und variable Kosten ein und berechne.",
      tabelle: [["Ausgabe", "Betrag pro Monat"]].concat(zeilen.map(function (z) { return [z[0], euro(z[1] * 100)]; })),
      felder: [feld("Summe Fixkosten", F), feld("Summe variable Kosten", V), feld("Saldo", saldo),
        { label: "Der Saldo ist ein …", typ: "auswahl", optionen: ["Überschuss", "Defizit"], loesung: saldo > 0 ? 0 : 1 }],
      erklaerung: "Fixkosten: " + fix.map(function (x) { return x[0]; }).join(", ") + " = " + euro(F * 100) + ". Variable Kosten: " + vari.map(function (x) { return x[0]; }).join(", ") + " = " + euro(V * 100) +
        ". Saldo: " + euro(E * 100) + " − " + euro(F * 100) + " − " + euro(V * 100) + " = " + euro(saldo * 100) + (saldo > 0 ? ". Positiv, also ein Überschuss." : ". Negativ, also ein Defizit.") };
  };
  G.anteil = function () {
    var name = wahl(NAMEN), E = zufall(1100, 4200, 10), klein = E < 1800, s = zufall(45, klein ? 90 : 160), nk = zufall(120, klein ? 220 : 320, 5), t = s + nk, a = prozent(t, E);
    return { titel: "Energieanteil in Prozent", format: "rechnen",
      stamm: name + " hat " + euro(E * 100) + " Einnahmen im Monat und zahlt " + euro(s * 100) + " Stromabschlag und " + euro(nk * 100) + " Nebenkosten-Vorauszahlung mit Heizung. Wie viel Prozent der Einnahmen sind das? Runde auf zwei Nachkommastellen.",
      felder: [feld("Strom und Nebenkosten zusammen", t), feld("Anteil an den Einnahmen", a, "%")],
      erklaerung: "Teil: " + euro(s * 100) + " + " + euro(nk * 100) + " = " + euro(t * 100) + ". Anteil = Teil : Ganzes × 100 = " + tz(t) + " : " + tz(E) + " × 100 = " + String((t / E * 100).toFixed(4)).replace(".", ",") + " %, gerundet " + pz(a) + "." };
  };
  G.sparen = function () {
    var POOL = [["Standby: Geräte ganz ausschalten", 40, 140], ["LED-Lampen statt alter Lampen", 30, 120], ["Wäsche auf der Leine trocknen", 100, 300], ["Wäsche bei 30 °C statt 60 °C", 40, 120], ["Deckel beim Kochen benutzen", 20, 60]];
    var name = wahl(NAMEN), ap = zufall(28, 40), m = POOL.slice().sort(function () { return Math.random() - 0.5; }).slice(0, 3).map(function (x) { return [x[0], zufall(x[1], x[2], 10)]; });
    var ers = m.map(function (x) { return x[1] * ap; }), sum = ers.reduce(function (a, b) { return a + b; }, 0), mon = Math.round(sum / 12);
    return { titel: "Strom sparen", format: "rechnen",
      stamm: name + " will Strom sparen und zahlt " + ct(ap) + " je kWh. Berechne die Ersparnis. Runde die Ersparnis pro Monat auf Cent.",
      tabelle: [["Maßnahme", "eingesparte kWh pro Jahr"]].concat(m.map(function (x) { return [x[0], x[1] + " kWh"]; })),
      felder: m.map(function (x, i) { return feld("Ersparnis pro Jahr: " + x[0], ers[i] / 100); }).concat([feld("Ersparnis pro Jahr gesamt", sum / 100), feld("Ersparnis pro Monat", mon / 100)]),
      erklaerung: m.map(function (x, i) { return x[1] + " kWh × " + ctEuro(ap) + " = " + euro(ers[i]) + "."; }).join(" ") + " Summe: " + euro(sum) + " im Jahr, : 12 = " + String((sum / 1200).toFixed(4)).replace(".", ",") + " €, gerundet " + euro(mon) + " im Monat." };
  };
  G.geraet = function () {
    // [Gerät, Watt, Stunden pro Tag, Tage pro Jahr min/max/Schritt] (Modellwerte; Schritte so gewählt, dass die kWh ganzzahlig sind)
    var GER = [["einen Föhn", [1500, 2000], [0.25, 0.5], [120, 240, 40]], ["einen Heizlüfter", [2000], [0.5, 1, 1.5, 2], [60, 180, 20]], ["einen Backofen", [2500], [0.5, 1, 1.5], [80, 200, 20]],
      ["einen Wäschetrockner", [2000, 2500], [1.5, 2, 2.5], [60, 140, 20]], ["ein Klimagerät", [1000, 1200], [1, 2, 3], [20, 60, 20]]];
    var name = wahl(NAMEN), g = wahl(GER), w = wahl(g[1]), h = wahl(g[2]), tage = zufall(g[3][0], g[3][1], g[3][2]), ap = zufall(28, 40);
    var kwh = w * h * tage / 1000, kost = kwh * ap;
    var hT = String(h).replace(".", ",");
    return { titel: "Stromverbrauch eines Geräts", format: "rechnen",
      stamm: name + " nutzt " + g[0] + " mit " + tz(w) + " Watt. Das Gerät läuft " + hT + (h === 1 ? " Stunde" : " Stunden") + " pro Tag an " + tage + " Tagen im Jahr. Der Strom kostet " + ct(ap) + " je kWh. Berechne.",
      felder: [feld("Stromverbrauch pro Jahr", kwh, "kWh", 0), feld("Stromkosten pro Jahr", kost / 100)],
      erklaerung: tz(w) + " Watt = " + String(w / 1000).replace(".", ",") + " kW. Verbrauch: " + String(w / 1000).replace(".", ",") + " kW × " + hT + " h × " + tage + " Tage = " + tz(kwh) + " kWh. Kosten: " + tz(kwh) + " kWh × " + ctEuro(ap) + " = " + euro(kost) + " im Jahr." };
  };
  G.heizen = function () {
    var name = wahl(NAMEN), paar = wahl([[21, 20], [23, 20], [24, 20], [22, 21], [25, 21]]), hk = zufall(900, 2400, 50);
    var d = paar[0] - paar[1], p = d * 6, ej = hk * p, em = Math.round(ej / 12);
    return { titel: "Heizkosten sparen", format: "rechnen",
      stamm: name + " heizt bisher auf " + paar[0] + " °C. Die Heizung kostet " + euro(hk * 100) + " im Jahr. Jetzt soll die Wohnung " + paar[1] + " °C warm sein. Nutze die Faustregel: Jedes Grad weniger spart etwa 6 %. Runde auf Cent.",
      felder: [feld("Ersparnis in Prozent", p, "%", 0), feld("Ersparnis pro Jahr", ej / 100), feld("Ersparnis pro Monat", em / 100)],
      erklaerung: d + (d === 1 ? " Grad" : " Grad") + " weniger × 6 % = " + p + " %. " + euro(hk * 100) + " × " + p + " % = " + euro(ej) + " im Jahr. " + euro(ej) + " : 12 = " + euro(em) + " im Monat (Schätzwert nach Faustregel)." };
  };

  window.TRAINER = {
    7: [{ key: "jahreskosten", name: "Jahreskosten und Abschlag" }, { key: "abrechnung", name: "Jahresabrechnung" },
        { key: "bonus", name: "Neukundenbonus über zwei Jahre" }, { key: "paket", name: "Pakettarif" }, { key: "preiserhoehung", name: "Preiserhöhung" }],
    9: [{ key: "monat", name: "Auf den Monat umrechnen" }, { key: "saldo", name: "Haushaltsplan und Saldo" }, { key: "anteil", name: "Energieanteil in Prozent" },
        { key: "sparen", name: "Strom sparen" }, { key: "geraet", name: "Stromverbrauch eines Geräts" }, { key: "heizen", name: "Heizkosten sparen" }],
    neu: function (key) { var a = G[key](); a.id = "Trainer"; a.punkte = a.felder.length; a.modellwerte = true; return a; },
    _G: G
  };
})();
