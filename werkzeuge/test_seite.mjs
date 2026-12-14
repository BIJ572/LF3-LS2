// Browser-Test der Übungsseite: jede Aufgabe richtig und falsch lösen, Rechentrainer 10x je Typ.
// Aufruf: node werkzeuge/test_seite.mjs [Port]   (vorher: python3 -m http.server <Port> im Repo-Ordner)
import { chromium } from "playwright";
import fs from "fs";
const port = process.argv[2] || 8765, base = `http://localhost:${port}/`;
const ORDNER = process.env.DATEN || new URL("../daten/", import.meta.url).pathname;
const STUNDEN = [7, 8, 9];
const alle = STUNDEN.map(n => JSON.parse(fs.readFileSync(ORDNER + `stunde${n}.json`)));
const daten = { aufgaben: alle.flatMap(d => d.aufgaben) };
const fmt = (x, nk) => { const [a, b] = Number(x).toFixed(nk).split("."); return a.replace(/\B(?=(\d{3})+(?!\d))/g, ".") + (b ? "," + b : ""); };
const browser = await chromium.launch({ executablePath: "/usr/bin/google-chrome" });
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
const fehler = []; page.on("pageerror", e => fehler.push(e.message)); page.on("console", m => m.type() === "error" && fehler.push(m.text()));
async function loese(a, richtig) {
  if (a.format === "sc") { const i = a.optionen.findIndex(o => o.richtig === richtig); await page.check(`input[name=sc][value="${i}"]`); }
  if (a.format === "kprim") for (let i = 0; i < 4; i++) { const r = a.aussagen[i].richtig; const v = (i < 2 && !richtig) ? !r : r; await page.check(`input[name=k${i}][value="${v ? 1 : 0}"]`); }
  if (a.format === "zuordnen") for (let i = 0; i < a.elemente.length; i++) { const g = (i < 2 && !richtig) ? 1 - a.elemente[i].gruppe : a.elemente[i].gruppe; await page.selectOption(`select[name=z${i}]`, String(g)); }
  if (a.format === "rechnen") for (let i = 0; i < a.felder.length; i++) { const f = a.felder[i];
    if (f.typ) await page.selectOption(`#f${i}`, String(richtig ? f.loesung : 1 - f.loesung));
    else await page.fill(`#f${i}`, richtig ? fmt(f.loesung, f.nachkomma) : "1"); }
  await page.click("#pruefen");
  return (await page.textContent("#rm")).trim();
}
await page.goto(base); await page.waitForSelector(".kachel");
await page.screenshot({ path: "/tmp/shot_start.png", fullPage: true });
for (const n of STUNDEN) { await page.goto(base + "#/stunde/" + n); await page.waitForSelector(".liste"); await page.screenshot({ path: `/tmp/shot_stunde${n}.png`, fullPage: true }); }
for (const a of daten.aufgaben) {
  await page.goto(base + "#/aufgabe/" + a.id); await page.waitForSelector("#pruefen");
  const t = await loese(a, true);
  if (!t.startsWith("Richtig!")) fehler.push(a.id + " richtig gelöst, aber: " + t);
  await page.goto(base + "#/"); await page.goto(base + "#/aufgabe/" + a.id); await page.waitForSelector("#pruefen");
  const f1 = await loese(a, false);
  if (f1.startsWith("Richtig!")) fehler.push(a.id + " falsch gelöst, aber Richtig");
  const f2 = await (async () => { await page.click("#pruefen"); return (await page.textContent("#rm")); })();
  if (!f2.includes("Lösung:")) fehler.push(a.id + " nach 2. Versuch keine Lösung");
}
await page.goto(base + "#/aufgabe/S7-25"); await page.waitForSelector("#pruefen"); await loese(daten.aufgaben.find(a => a.id === "S7-25"), false); await page.click("#pruefen");
await page.screenshot({ path: "/tmp/shot_rechnen_loesung.png", fullPage: true });
await page.goto(base + "#/aufgabe/S7-22"); await page.waitForSelector("#pruefen");
await page.screenshot({ path: "/tmp/shot_kprim.png", fullPage: true });
for (const d of alle) { await page.goto(base + "#/stunde/" + d.stunde); await page.waitForSelector(".liste");
  const stand = await page.textContent(".karte"); if (!stand.includes(`${d.aufgaben.length} von ${d.aufgaben.length}`)) fehler.push("Fortschritt: " + stand); }
// Trainer
await page.addInitScript(() => { const iv = setInterval(() => { if (window.TRAINER && !window.TRAINER._w) { const o = window.TRAINER.neu; window.TRAINER.neu = k => (window.__last = o(k)); window.TRAINER._w = 1; clearInterval(iv); } }, 1); });
const TR = [[7, "jahreskosten"], [7, "abrechnung"], [7, "bonus"], [7, "paket"], [7, "preiserhoehung"], [9, "monat"], [9, "saldo"], [9, "anteil"], [9, "sparen"], [9, "geraet"], [9, "heizen"]];
for (const [tn, key] of TR) {
  await page.goto(base + "#/"); await page.reload(); await page.goto(base + `#/trainer/${tn}/` + key); await page.waitForSelector("#pruefen");
  for (let r = 0; r < 10; r++) {
    const a = await page.evaluate(() => window.__last);
    const t = await loese(a, true); if (!t.startsWith("Richtig!")) fehler.push(`Trainer ${key}: ${t} ${JSON.stringify(a.felder)}`);
    await page.click("#neu"); await page.waitForSelector("#pruefen:not([disabled])");
  }
}
await page.goto(base + "#/trainer/alle"); await page.waitForSelector(".kachel"); await page.screenshot({ path: "/tmp/shot_trainer_alle.png", fullPage: true });
await page.goto(base + "#/trainer/9/saldo"); await page.waitForSelector("#pruefen");
await page.screenshot({ path: "/tmp/shot_trainer.png", fullPage: true });
await page.click("#schrift"); await page.screenshot({ path: "/tmp/shot_gross.png" });
await browser.close();
console.log(fehler.length ? "FEHLER:\n" + fehler.join("\n") : "Alle Tests bestanden (" + daten.aufgaben.length + " Aufgaben, " + TR.length * 10 + " Trainer-Runden).");
process.exit(fehler.length ? 1 : 0);
