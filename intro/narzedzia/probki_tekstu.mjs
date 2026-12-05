import { readdir, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import { dirname, join, sep } from "node:path";
import { setTimeout as odczekaj } from "node:timers/promises";
import { pathToFileURL } from "node:url";

// Ta sama instalacja HyperFrames, z której korzysta film/hf.sh.
const require = createRequire(import.meta.url);
const dist = join(dirname(require.resolve("hyperframes/package.json")), "dist");
const kompilatory = (await readdir(dist)).filter((name) => /^compiler-[A-Z0-9]+\.js$/.test(name));
if (kompilatory.length !== 1) throw new Error("Nie znaleziono kompilatora HyperFrames 0.9.7.");
const { bundleToSingleHtml } = await import(pathToFileURL(join(dist, kompilatory[0])));
const puppeteer = require("puppeteer-core");

function zbierzNapisy() {
  const root = document.querySelector('[data-composition-id="main"]');
  const fps = Number(root.dataset.fps);
  const klatki = Math.round(Number(root.dataset.duration) * fps);
  if (!(fps > 0 && klatki > 0)) throw new Error("Brak poprawnego czasu lub FPS w index.html.");

  const napisy = [];
  let otwarte = new Map();
  const zakres = document.createRange();

  for (let klatka = 0; klatka < klatki; klatka++) {
    // Odtwarzacz zaokrągla w dół, więc celujemy tuż za początkiem klatki.
    window.__player.renderSeek((klatka + 0.1) / fps);
    const style = new Map();
    const css = (el) => {
      if (!style.has(el)) style.set(el, getComputedStyle(el));
      return style.get(el);
    };
    const widocznosc = new Map();
    const uklad = new Map();
    const maUklad = (el) => {
      if (!el || el === root.parentElement) return true;
      if (!uklad.has(el)) uklad.set(el, css(el).display !== "none" && maUklad(el.parentElement));
      return uklad.get(el);
    };
    const widoczny = (el) => {
      if (!el || el === root.parentElement) return true;
      if (!widocznosc.has(el)) {
        const s = css(el);
        widocznosc.set(el, s.visibility === "visible" &&
          Number(s.opacity) >= 0.05 && widoczny(el.parentElement));
      }
      return widocznosc.get(el);
    };
    const zaslania = (el) => {
      if (!widoczny(el) || Number(css(el).opacity) < 0.98) return false;
      const kolor = css(el).backgroundColor;
      return el.matches("video, img") || kolor.startsWith("rgb(") || /,\s*1\)$/.test(kolor);
    };
    const punktWidoczny = (el, x, y) => {
      for (const nad of document.elementsFromPoint(x, y)) {
        if (nad.contains(el) || el.contains(nad)) return true;
        if (zaslania(nad)) return false;
      }
      return false;
    };
    const fragmentWidoczny = (el, wezel) => {
      if (!widoczny(el)) return false;
      zakres.selectNodeContents(wezel);
      return [...zakres.getClientRects()].some((r) => {
        const a = Math.max(0, r.left);
        const b = Math.min(innerWidth, r.right);
        const gora = Math.max(0, r.top);
        const dol = Math.min(innerHeight, r.bottom);
        return b > a && dol > gora && punktWidoczny(el, (a + b) / 2, (gora + dol) / 2);
      });
    };

    const grupy = new Map();
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    while (walker.nextNode()) {
      const wezel = walker.currentNode;
      const nowaLinia = wezel.nodeName === "BR";
      if (wezel.nodeType !== Node.TEXT_NODE && !nowaLinia) continue;
      const rodzic = wezel.parentElement;
      if (rodzic.closest("script, style, title, desc, audio, video, noscript")) continue;
      // Krótkie wartości liczbowe w jawnie oznaczonym liczniku są dozwolone.
      if (rodzic.closest("[data-licznik]") && /^\d+$/.test(wezel.textContent)) continue;
      if (!maUklad(rodzic)) continue;
      const scena = rodzic.closest("[data-composition-id]");
      const lektor = scena.dataset.trackKind === "captions" || scena.dataset.compositionId === "captions";
      let blok = rodzic.closest(lektor ? ".cap" : "[data-napis], text");
      if (!blok) {
        blok = rodzic;
        while (blok !== scena && ["inline", "contents"].includes(css(blok).display)) {
          blok = blok.parentElement;
        }
      }
      if (!grupy.has(blok)) {
        grupy.set(blok, { scena: scena.dataset.compositionId, lektor, tekst: [], widoczny: true });
      }
      const grupa = grupy.get(blok);
      const fragment = nowaLinia ? " " : wezel.textContent;
      grupa.tekst.push(fragment);
      if (fragment.trim() && !fragmentWidoczny(rodzic, wezel)) grupa.widoczny = false;
    }

    const nowe = new Map();
    for (const [blok, grupa] of grupy) {
      const tekst = grupa.tekst.join(grupa.lektor ? " " : "").replace(/\s+/g, " ").trim();
      if (!tekst || !grupa.widoczny) continue;
      const poprzedni = otwarte.get(blok);
      const napis = poprzedni?.tekst === tekst ? poprzedni : {
        tekst, scena: grupa.scena, lektor: grupa.lektor, start: klatka,
      };
      if (napis !== poprzedni) napisy.push(napis);
      napis.koniec = klatka + 1;
      nowe.set(blok, napis);
    }
    otwarte = nowe;
  }
  return { fps, napisy };
}

const [film, executablePath, scratch] = process.argv.slice(2);
const plik = join(scratch, "index.html");
const baza = pathToFileURL(film + sep).href;
const html = await bundleToSingleHtml(film);
await writeFile(plik, html.replace(/<head>/i, '<head><base href="' + baza + '">'));
const browser = await puppeteer.launch({
  executablePath,
  headless: true,
  userDataDir: join(scratch, "chrome"),
  args: ["--allow-file-access-from-files"],
  defaultViewport: { width: 1080, height: 1920 },
});
try {
  const page = await browser.newPage();
  const bledy = [];
  page.on("pageerror", (err) => bledy.push(err.message));
  await page.goto(pathToFileURL(plik).href, { waitUntil: "load" });
  const termin = Date.now() + 5000;
  while (!(await page.evaluate(() => typeof window.__player?.renderSeek === "function"))) {
    if (bledy.length || Date.now() >= termin) {
      throw new Error(bledy.join("\n") || "Oś HyperFrames nie jest gotowa.");
    }
    await odczekaj(50);
  }
  await page.evaluate(() => document.fonts.ready);
  const wynik = await page.evaluate(zbierzNapisy);
  if (bledy.length) throw new Error(bledy.join("\n"));
  process.stdout.write(JSON.stringify(wynik));
} finally {
  await browser.close();
}
