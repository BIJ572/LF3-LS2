/* LF3-Übungsseite: Startseite, Themenseiten, Aufgaben mit Selbstkontrolle, Rechentrainer.
   Keine Server-Kommunikation außer dem Laden der eigenen Aufgabendateien. Fortschritt nur im localStorage. */
(function () {
  "use strict";
  var THEMEN = [
    { stunde: 7, titel: "Energieverträge", text: "Stromkosten, Abschlag, Tarife, Rechte", aktiv: true },
    { stunde: 8, titel: "Datenschutz rund um Energie", text: "Daten, Einwilligung, Werbeanrufe, Phishing", aktiv: true },
    { stunde: 9, titel: "Haushaltsrechnung", text: "Einnahmen, Ausgaben, Saldo, Energie sparen", aktiv: true }
  ];
  var SPEICHER = "lf3-ls2-fortschritt";
  var cache = {};
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var inhalt = $("#inhalt");

  // ---------- Hilfen ----------
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function zahlText(x, nk) { var s = Number(x).toFixed(nk); var t = s.split("."); t[0] = t[0].replace(/\B(?=(\d{3})+(?!\d))/g, "."); return t.join(","); }
  function leseZahl(roh) {
    var s = String(roh).replace(/\s|€|kWh|ct|EUR/gi, "").replace("−", "-");
    if (s === "") return NaN;
    if (s.indexOf(",") >= 0) s = s.replace(/\./g, "").replace(",", ".");
    else if (/^-?\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, "");
    return /^-?\d+(\.\d+)?$/.test(s) ? parseFloat(s) : NaN;
  }
  function laden() { try { return JSON.parse(localStorage.getItem(SPEICHER)) || {}; } catch (e) { return {}; } }
  function speichern(id, punkte, max) {
    var d = laden(); var alt = d[id] || { p: 0 };
    if (punkte >= alt.p) d[id] = { p: punkte, m: max };
    try { localStorage.setItem(SPEICHER, JSON.stringify(d)); } catch (e) { /* privat-Modus */ }
  }
  function maxPunkte(a) { return a.format === "rechnen" ? a.felder.length : (a.punkte || (a.format === "sc" ? 1 : 2)); }
  function holeStunde(n) {
    if (cache[n]) return Promise.resolve(cache[n]);
    return fetch("daten/stunde" + n + ".json", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) { cache[n] = d; return d; });
  }
  function zeige(html) { inhalt.innerHTML = html; window.scrollTo(0, 0); inhalt.focus({ preventScroll: true }); }

  // ---------- Seiten ----------
  function startseite() {
    var h = '<div class="banner"><h1>LF3 üben: Klausurvorbereitung</h1><p>Lernsituation 2 „Steigende Energiepreise“. Wähle ein Thema und übe so oft du willst.</p></div>';
    h += '<div class="kacheln">';
    THEMEN.forEach(function (t) {
      h += '<a class="kachel' + (t.aktiv ? "" : " aus") + '" href="#/stunde/' + t.stunde + '"><b>Stunde ' + t.stunde + ": " + esc(t.titel) + "</b><small>" + esc(t.text) + (t.aktiv ? "" : " · kommt bald") + "</small></a>";
    });
    h += '<a class="kachel" href="#/trainer/alle"><b>Rechentrainer</b><small>Immer neue Zahlen zum Üben</small></a>';
    h += '<a class="kachel aus" href="#/"><b>Probeklausur</b><small>gemischt aus allen Themen · kommt bald</small></a>';
    h += "</div>";
    h += '<div class="karte" style="margin-top:1rem"><h2 style="margin-top:0">So funktioniert es</h2><p>Bearbeite eine Aufgabe und tippe auf <b>Prüfen</b>. Ist etwas falsch, kannst du es noch einmal versuchen. Danach siehst du den Lösungsweg. Die Punkte zählen wie in der Klausur: Single Choice 1 Punkt, Multiple Choice 2 Punkte (bei 3 von 4 richtigen Kreuzen 1 Punkt), beim Rechnen 1 Punkt pro richtigem Feld. Ein Taschenrechner ist erlaubt.</p></div>';
    zeige(h);
  }

  function themenseite(n) {
    holeStunde(n).then(function (d) {
      var f = laden(), gesamt = 0, fertig = 0;
      var h = '<a class="zurueck" href="#/">← Startseite</a><div class="banner"><h1>Stunde ' + d.stunde + ": " + esc(d.titel) + "</h1><p>" + esc(d.untertitel) + "</p></div>";
      h += '<details class="karte"><summary><b>Kurz erklärt</b> (zum Nachlesen)</summary>' + d.kurzErklaert.map(function (p) { return "<p>" + esc(p) + "</p>"; }).join("") +
        '<p class="quellen">' + d.quellen.map(esc).join("<br>") + "</p></details>";
      [["grundlagen", "Grundlagen"], ["klausur", "Klausurniveau"]].forEach(function (st) {
        var liste = d.aufgaben.filter(function (a) { return a.stufe === st[0]; });
        h += "<h2>" + st[1] + '</h2><div class="karte"><ul class="liste">';
        liste.forEach(function (a) {
          var m = maxPunkte(a), e = f[a.id], cls = "neu", sym = "○";
          gesamt++;
          if (e && e.p >= m) { cls = "ok"; sym = "✓"; fertig++; } else if (e && e.p > 0) { cls = "teil"; sym = "◐"; }
          h += '<li><a href="#/aufgabe/' + a.id + '"><span class="status ' + cls + '">' + sym + '</span><span class="nr">' + a.id + "</span><span>" + esc(kurztitel(a)) + "</span></a></li>";
        });
        h += "</ul></div>";
      });
      var pz = gesamt ? Math.round(100 * fertig / gesamt) : 0;
      h = h.replace('<details', '<div class="karte"><b>Dein Stand:</b> ' + fertig + " von " + gesamt + ' Aufgaben voll richtig<div class="fortschritt"><span style="width:' + pz + '%"></span></div></div><details');
      if (window.TRAINER[n]) h += '<p><a class="kachel" href="#/trainer/' + n + '"><b>Rechentrainer Stunde ' + n + "</b><small>Rechenaufgaben mit immer neuen Zahlen</small></a></p>";
      h += '<p class="hinweis">' + esc(d.hinweis) + "</p>";
      zeige(h);
    }).catch(fehler);
  }
  function kurztitel(a) {
    var art = { sc: "Single Choice", kprim: "Multiple Choice", rechnen: "Rechnen", zuordnen: "Zuordnen" }[a.format];
    var t = a.stamm.split(/(?<=[.?!:])\s/)[0];
    if (t.length > 70) t = t.slice(0, 67) + "…";
    return art + ": " + t;
  }

  function aufgabeSeite(id) {
    var n = parseInt(id.slice(1), 10);
    holeStunde(n).then(function (d) {
      var i = d.aufgaben.findIndex(function (a) { return a.id === id; });
      if (i < 0) return fehler();
      var a = d.aufgaben[i];
      var nach = d.aufgaben[i + 1], vor = d.aufgaben[i - 1];
      var kopf = '<a class="zurueck" href="#/stunde/' + n + '">← Stunde ' + n + ": " + esc(d.titel) + "</a>";
      renderAufgabe(a, kopf, {
        vor: vor ? "#/aufgabe/" + vor.id : null, nach: nach ? "#/aufgabe/" + nach.id : "#/stunde/" + n,
        nachText: nach ? "Nächste Aufgabe →" : "Zur Übersicht", speichern: true
      });
    }).catch(fehler);
  }

  function trainerSeite(n, key) {
    if (isNaN(n)) {
      var a = '<a class="zurueck" href="#/">← Startseite</a><div class="banner"><h1>Rechentrainer</h1><p>Jedes Mal neue Zahlen (Modellwerte). Wähle eine Aufgabenart.</p></div>';
      THEMEN.forEach(function (t) {
        if (!window.TRAINER[t.stunde]) return;
        a += "<h2>Stunde " + t.stunde + ": " + esc(t.titel) + '</h2><div class="kacheln">';
        window.TRAINER[t.stunde].forEach(function (x) { a += '<a class="kachel" href="#/trainer/' + t.stunde + "/" + x.key + '"><b>' + esc(x.name) + "</b></a>"; });
        a += "</div>";
      });
      return zeige(a);
    }
    var liste = window.TRAINER[n];
    if (!liste) return fehler();
    if (!key) {
      var h = '<a class="zurueck" href="#/trainer/alle">← Rechentrainer</a><div class="banner"><h1>Rechentrainer Stunde ' + n + "</h1><p>Jedes Mal neue Zahlen (Modellwerte). Übe, bis es sicher sitzt.</p></div><div class=\"kacheln\">";
      liste.forEach(function (t) { h += '<a class="kachel" href="#/trainer/' + n + "/" + t.key + '"><b>' + esc(t.name) + "</b></a>"; });
      zeige(h + "</div>");
      return;
    }
    var a = window.TRAINER.neu(key);
    var kopf = '<a class="zurueck" href="#/trainer/' + n + '">← Rechentrainer Stunde ' + n + '</a>';
    renderAufgabe(a, kopf, { neu: true, nach: null });
  }

  // ---------- Aufgaben-Darstellung ----------
  function renderAufgabe(a, kopf, nav) {
    var h = kopf + '<div class="karte"><div class="hinweis">' + (a.id === "Trainer" ? "Rechentrainer · " + esc(a.titel) : esc(a.id)) +
      '<span class="badge">' + { sc: "Single Choice", kprim: "Multiple Choice", rechnen: "Rechnen", zuordnen: "Zuordnen" }[a.format] + "</span>" +
      '<span class="badge">' + maxPunkte(a) + (maxPunkte(a) === 1 ? " Punkt" : " Punkte") + "</span></div>";
    h += '<p class="stamm">' + esc(a.stamm) + "</p>";
    if (a.tabelle) h += tabelle(a.tabelle);
    h += '<form id="aufg" autocomplete="off">';
    if (a.format === "sc") {
      h += '<p class="hinweis">Kreuze die eine richtige Antwort an.</p>';
      a.optionen.forEach(function (o, i) { h += '<label class="option" data-i="' + i + '"><input type="radio" name="sc" value="' + i + '"><span>' + "ABCDE"[i] + ") " + esc(o.text) + "</span></label>"; });
    } else if (a.format === "kprim") {
      h += '<p class="hinweis">Entscheide bei jeder Aussage: richtig oder falsch.</p><table class="kprim"><tr><th>Aussage</th><th>richtig</th><th>falsch</th></tr>';
      a.aussagen.forEach(function (o, i) {
        h += '<tr data-i="' + i + '"><td>' + (i + 1) + ". " + esc(o.text) + '</td><td class="k"><label><input type="radio" name="k' + i + '" value="1" aria-label="richtig"></label></td><td class="k"><label><input type="radio" name="k' + i + '" value="0" aria-label="falsch"></label></td></tr>';
      });
      h += "</table>";
    } else if (a.format === "zuordnen") {
      h += '<table class="zuord">';
      a.elemente.forEach(function (e, i) {
        h += '<tr data-i="' + i + '"><td>' + esc(e.text) + '</td><td><select name="z' + i + '"><option value="">bitte wählen</option>' + a.gruppen.map(function (g, j) { return '<option value="' + j + '">' + esc(g) + "</option>"; }).join("") + "</select></td></tr>";
      });
      h += "</table>";
    } else if (a.format === "rechnen") {
      h += '<p class="hinweis">Taschenrechner erlaubt. Schreibe Beträge mit Komma, z. B. 81,60. Negative Beträge schreibst du mit Minus, z. B. -15,00.</p>';
      a.felder.forEach(function (f, i) {
        h += '<div class="feld" data-i="' + i + '"><label for="f' + i + '">' + esc(f.label) + "</label>";
        if (f.typ === "auswahl") h += '<select id="f' + i + '"><option value="">bitte wählen</option>' + f.optionen.map(function (o, j) { return '<option value="' + j + '">' + esc(o) + "</option>"; }).join("") + "</select><span class=\"einheit\"></span>";
        else h += '<input id="f' + i + '" inputmode="decimal"><span class="einheit">' + esc(f.einheit) + "</span>";
        h += '<span class="loes-wert" hidden></span></div>';
      });
      h += '<textarea class="nebenrechnung" placeholder="Platz für deine Nebenrechnung (wird nicht geprüft)"></textarea>';
    }
    h += '<div class="knoepfe"><button class="k haupt" type="submit" id="pruefen">Prüfen</button>' +
      '<button class="k" type="button" id="loesung" hidden>Lösung zeigen</button>' +
      (nav.neu ? '<button class="k" type="button" id="neu">Neue Zahlen</button>' : "") +
      (nav.vor ? '<a class="k" href="' + nav.vor + '">← Zurück</a>' : "") +
      (nav.nach ? '<a class="k" href="' + nav.nach + '">' + nav.nachText + "</a>" : "") +
      '</div></form><div id="rm"></div></div>';
    zeige(h);
    var versuche = 0, form = $("#aufg");
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var erg = bewerte(a, form);
      if (erg.fehlt) { $("#rm").innerHTML = '<div class="rueckmeldung teil">Bitte bearbeite zuerst alle Teile der Aufgabe.</div>'; return; }
      versuche++;
      var max = maxPunkte(a);
      if (nav.speichern) speichern(a.id, erg.punkte, max);
      var cls = erg.punkte >= max ? "ok" : (erg.punkte > 0 ? "teil" : "nein");
      var txt = erg.punkte >= max ? "Richtig! " : (erg.punkte > 0 ? "Teilweise richtig. " : "Leider noch nicht richtig. ");
      txt += erg.punkte + " von " + max + (max === 1 ? " Punkt." : " Punkten.");
      if (erg.punkte < max && versuche < 2) {
        txt += " Sieh dir deine Eingaben noch einmal an und versuche es erneut.";
        $("#loesung").hidden = false;
        markiere(a, form, false);
      }
      $("#rm").innerHTML = '<div class="rueckmeldung ' + cls + '">' + txt + "</div>";
      if (erg.punkte >= max || versuche >= 2) loesungZeigen(a, form);
    });
    $("#loesung").addEventListener("click", function () { loesungZeigen(a, form); });
    if (nav.neu) $("#neu").addEventListener("click", function () { renderAufgabe(window.TRAINER.neu(location.hash.split("/")[3]), kopf, nav); });
  }

  function tabelle(t) {
    var h = '<div style="overflow-x:auto"><table><tr>' + t[0].map(function (c) { return "<th>" + esc(c) + "</th>"; }).join("") + "</tr>";
    t.slice(1).forEach(function (z) { h += "<tr>" + z.map(function (c) { return "<td>" + esc(c) + "</td>"; }).join("") + "</tr>"; });
    return h + "</table></div>";
  }

  // Bewertung nach Klausurregeln: SC 1 P; Multiple Choice (Kprim) 4/4 = 2 P, 3/4 = 1 P; Zuordnen ebenso 2/1/0; Rechnen 1 P je Feld.
  function bewerte(a, form) {
    if (a.format === "sc") {
      var w = form.querySelector("input[name=sc]:checked");
      if (!w) return { fehlt: true };
      return { punkte: a.optionen[+w.value].richtig ? 1 : 0 };
    }
    if (a.format === "kprim" || a.format === "zuordnen") {
      var items = a.format === "kprim" ? a.aussagen : a.elemente, ok = 0;
      for (var i = 0; i < items.length; i++) {
        var v = a.format === "kprim" ? form.querySelector("input[name=k" + i + "]:checked") : form.querySelector("select[name=z" + i + "]");
        v = v ? v.value : "";
        if (v === "") return { fehlt: true };
        if (a.format === "kprim" ? ((v === "1") === items[i].richtig) : (+v === items[i].gruppe)) ok++;
      }
      var fehler = items.length - ok;
      return { punkte: fehler === 0 ? 2 : (fehler === 1 ? 1 : 0) };
    }
    var p = 0, leer = false;
    a.felder.forEach(function (f, i) {
      var el = form.querySelector("#f" + i), v = el.value;
      if (v === "") { leer = true; return; }
      if (f.typ === "auswahl") { if (+v === f.loesung) p++; return; }
      var z = leseZahl(v), tol = f.nachkomma > 0 ? 0.005 : 0.0001;
      if (!isNaN(z) && Math.abs(z - f.loesung) < tol) p++;
    });
    if (leer) return { fehlt: true };
    return { punkte: p };
  }

  function markiere(a, form, mitLoesung) {
    if (a.format === "sc") {
      form.querySelectorAll(".option").forEach(function (el) {
        var i = +el.dataset.i, gew = el.querySelector("input").checked;
        el.classList.remove("richtig", "falsch");
        if (mitLoesung && a.optionen[i].richtig) el.classList.add("richtig");
        else if (gew) el.classList.add(a.optionen[i].richtig ? "richtig" : "falsch");
      });
    } else if (a.format === "kprim" || a.format === "zuordnen") {
      form.querySelectorAll("tr[data-i]").forEach(function (tr) {
        var i = +tr.dataset.i, v, ok;
        if (a.format === "kprim") { v = form.querySelector("input[name=k" + i + "]:checked"); ok = v && ((v.value === "1") === a.aussagen[i].richtig); }
        else { v = form.querySelector("select[name=z" + i + "]"); ok = v && +v.value === a.elemente[i].gruppe; }
        tr.classList.remove("richtig", "falsch"); tr.classList.add(ok ? "richtig" : "falsch");
      });
    } else {
      a.felder.forEach(function (f, i) {
        var box = form.querySelector('.feld[data-i="' + i + '"]'), v = form.querySelector("#f" + i).value, ok;
        ok = f.typ === "auswahl" ? +v === f.loesung : Math.abs(leseZahl(v) - f.loesung) < (f.nachkomma > 0 ? 0.005 : 0.0001);
        box.classList.remove("richtig", "falsch"); box.classList.add(ok ? "richtig" : "falsch");
        if (mitLoesung && !ok) { var s = box.querySelector(".loes-wert"); s.hidden = false; s.textContent = "→ " + (f.typ === "auswahl" ? f.optionen[f.loesung] : zahlText(f.loesung, f.nachkomma) + " " + f.einheit); }
      });
    }
  }

  function loesungZeigen(a, form) {
    markiere(a, form, true);
    var h = '<div class="loesung"><b>Lösung:</b> ';
    if (a.format === "sc") h += "ABCDE"[a.optionen.findIndex(function (o) { return o.richtig; })] + ") " + esc(a.optionen.find(function (o) { return o.richtig; }).text);
    else if (a.format === "kprim") h += a.aussagen.map(function (o, i) { return (i + 1) + ". " + (o.richtig ? "richtig" : "falsch"); }).join(" · ");
    else if (a.format === "zuordnen") h += a.elemente.map(function (e) { return esc(e.text) + " → " + esc(a.gruppen[e.gruppe]); }).join("; ");
    else h += a.felder.map(function (f) { return esc(f.label) + ": " + (f.typ === "auswahl" ? esc(f.optionen[f.loesung]) : zahlText(f.loesung, f.nachkomma) + " " + f.einheit); }).join(" · ");
    h += "<p>" + esc(a.erklaerung) + "</p>" + (a.fundstelle ? '<p class="hinweis">Nachlesen: ' + esc(a.fundstelle) + "</p>" : "") + "</div>";
    var rm = $("#rm"); if (!rm.querySelector(".loesung")) rm.insertAdjacentHTML("beforeend", h);
    $("#pruefen").disabled = true; $("#loesung").hidden = true;
    form.querySelectorAll("input,select").forEach(function (el) { el.disabled = true; });
  }

  function fehler() { zeige('<div class="karte"><p>Diese Seite gibt es nicht oder sie konnte nicht geladen werden.</p><p><a href="#/">Zur Startseite</a></p></div>'); }

  // ---------- Router ----------
  function route() {
    var t = location.hash.replace(/^#\/?/, "").split("/");
    if (t[0] === "stunde" && t[1]) return themenseite(+t[1]);
    if (t[0] === "aufgabe" && t[1]) return aufgabeSeite(t[1]);
    if (t[0] === "trainer") return trainerSeite(+t[1], t[2]);
    startseite();
  }
  window.addEventListener("hashchange", route);

  // Große Schrift
  var knopf = $("#schrift");
  function setzeGross(an) { document.documentElement.classList.toggle("gross", an); knopf.setAttribute("aria-pressed", an); try { localStorage.setItem("lf3-gross", an ? "1" : ""); } catch (e) {} }
  knopf.addEventListener("click", function () { setzeGross(!document.documentElement.classList.contains("gross")); });
  try { setzeGross(localStorage.getItem("lf3-gross") === "1"); } catch (e) {}
  $("#reset").addEventListener("click", function () { if (window.confirm("Deinen Fortschritt auf diesem Gerät löschen?")) { localStorage.removeItem(SPEICHER); route(); } });

  route();
})();
