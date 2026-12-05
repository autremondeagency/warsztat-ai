  // ---- wspólne pomocniki sceny (wklejane przez build.py do każdej sceny) ----
  const R = document.querySelector('[data-composition-id="{{ID}}"]');
  const q = (s) => R.querySelector(s);
  const qa = (s) => Array.from(R.querySelectorAll(s));
  const VO = {{VO}};
  const LEAD = {{LEAD}};
  const DUR = {{DUR}};
  // czas (w sekundach sceny), w którym lektor zaczyna n-te wystąpienie słowa p
  // (dokładne słowo, bez interpunkcji; z gwiazdką na końcu: „zaczyna się od”)
  const at = (p, n = 1) => {
    let k = 0;
    const pre = p.endsWith("*");
    const key = pre ? p.slice(0, -1) : p;
    for (const w of VO) {
      const matches = [w.e, w.z].some((text) => {
        const core = text.replace(/^[„"(]+|[.,?!:;”")]+$/g, "");
        return pre ? core.startsWith(key) : core === key;
      });
      if (matches && ++k === n) return +(w.s + LEAD).toFixed(3);
    }
    throw new Error("{{ID}}: nie ma słowa " + p + " #" + n);
  };
  const tl = gsap.timeline({ paused: true });
  const els = (sel) => (typeof sel === "string" ? qa(sel) : sel);
  // linia pojawia się jak wypisana przez program
  const LN = (sel, t, o = {}) => tl.fromTo(els(sel), { opacity: 0, x: o.x ?? -14 }, { opacity: 1, x: 0, duration: o.d ?? 0.16, ease: "power2.out", stagger: o.st ?? 0.09 }, t);
  const IN = (sel, t, o = {}) =>
    tl.fromTo(els(sel), { opacity: 0, x: o.x ?? 0, y: o.y ?? 0, scale: o.s ?? 1 }, { opacity: 1, x: 0, y: 0, scale: 1, duration: o.d ?? 0.3, ease: o.ease ?? "power3.out", stagger: o.st ?? 0 }, t);
  const POP = (sel, t, o = {}) => tl.fromTo(els(sel), { opacity: 0, scale: o.from ?? 0.6 }, { opacity: 1, scale: 1, duration: o.d ?? 0.24, ease: "steps(4)", stagger: o.st ?? 0 }, t);
  const OUT = (sel, t, o = {}) => tl.to(els(sel), { opacity: 0, duration: o.d ?? 0.1, ease: "none", stagger: o.st ?? 0 }, t);
  const TO = (sel, t, vars) => tl.to(els(sel), vars, t);
  const chars = (el) => {
    const out = [];
    const walk = (node) => {
      for (const n of Array.from(node.childNodes)) {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          for (const ch of n.textContent) {
            const s = document.createElement("span");
            s.className = "tc";
            s.textContent = ch;
            frag.appendChild(s);
            out.push(s);
          }
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1) walk(n);
      }
    };
    walk(el);
    return out;
  };
  // pisanie na klawiaturze
  const TYPE = (sel, t, d) => {
    const cs = chars(q(sel));
    tl.fromTo(cs, { opacity: 0 }, { opacity: 1, duration: 0.01, stagger: d / Math.max(1, cs.length), ease: "none" }, t);
    return cs;
  };
  // zakłócenie obrazu przy zmianie ekranu
  const GLITCH = (sel, t) => {
    tl.to(els(sel), { x: 14, skewX: 8, duration: 0.04, ease: "none" }, t)
      .to(els(sel), { x: -10, skewX: -6, duration: 0.04, ease: "none" }, t + 0.04)
      .to(els(sel), { x: 0, skewX: 0, duration: 0.04, ease: "none" }, t + 0.08);
  };
  // wymiana całego ekranu terminala
  const SWAP = (from, to, t) => {
    if (from) {
      GLITCH(from, t - 0.12);
      OUT(from, t - 0.02, { d: 0.02 });
    }
    tl.fromTo(els(to), { opacity: 0 }, { opacity: 1, duration: 0.02, ease: "none" }, t);
  };
  const DANE = {{DANE}};
  // pisanie tekstu, który się zawija: litery trzymają się w słowach, więc wiersz nie łamie się w środku słowa
  const TYPEW = (sel, t, d) => {
    const cs = [];
    const walk = (node) => {
      for (const n of Array.from(node.childNodes)) {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) {
              frag.appendChild(document.createTextNode(" "));
              return;
            }
            const w = document.createElement("span");
            w.style.display = "inline-block";
            w.style.whiteSpace = "nowrap";
            for (const ch of part) {
              const s = document.createElement("span");
              s.textContent = ch;
              w.appendChild(s);
              cs.push(s);
            }
            frag.appendChild(w);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1) walk(n);
      }
    };
    walk(q(sel));
    tl.fromTo(cs, { opacity: 0 }, { opacity: 1, duration: 0.01, stagger: d / Math.max(1, cs.length), ease: "none" }, t);
    return cs;
  };
  // zmieniający się napis (licznik, procenty): kolejne napisy w tym samym miejscu, przełączane w podanych sekundach.
  // Bez wywołań zwrotnych, bo render skacze po klatkach i ich nie odpala.
  const NAPISY = (sel, items) => {
    const box = q(sel);
    box.textContent = "";
    box.style.position = "relative";
    box.style.display = "inline-block";
    const out = items.map(([txt], i) => {
      const s = document.createElement("span");
      s.textContent = txt;
      s.dataset.napis = "";
      s.style.whiteSpace = "nowrap";
      if (i) {
        s.style.position = "absolute";
        s.style.left = "0";
        s.style.top = "0";
      }
      box.appendChild(s);
      return s;
    });
    gsap.set(out, { opacity: 0 });
    items.forEach(([, t], i) => {
      tl.set(out[i], { opacity: 1 }, t);
      if (i + 1 < items.length) tl.set(out[i], { opacity: 0 }, items[i + 1][1]);
    });
    return out;
  };
  // stempel: wpada z dużej skali, lekko się trzęsie, potem stoi
  const SLAM = (sel, t, o = {}) => {
    tl.fromTo(els(sel), { opacity: 0, scale: o.from ?? 2.6, rotation: o.r0 ?? -14 }, { opacity: 1, scale: 1, rotation: o.r ?? -4, duration: 0.18, ease: "power4.in" }, t);
    tl.to(els(sel), { x: 10, duration: 0.03, ease: "none" }, t + 0.18)
      .to(els(sel), { x: -8, duration: 0.03, ease: "none" }, t + 0.21)
      .to(els(sel), { x: 0, duration: 0.04, ease: "none" }, t + 0.24);
  };
  // błysk przy cięciu
  const FLASH = (t, o = {}) => tl.fromTo(q(".nflash"), { opacity: o.v ?? 0.75 }, { opacity: 0, duration: o.d ?? 0.22, ease: "power2.out" }, t);
  // plakietka wjeżdża z lewej
  const CHIP = (sel, t, o = {}) => tl.fromTo(els(sel), { opacity: 0, x: o.x ?? -260 }, { opacity: 1, x: 0, duration: 0.32, ease: "back.out(1.7)" }, t);
  // nagranie lekko się przybliża (ruch kamery), sterowane przez skalę warstwy-zbliżenia
  const ZOOM = (sel, t, d, o = {}) => tl.fromTo(els(sel), { scale: o.od ?? 1 }, { scale: o.do ?? 1.08, duration: d, ease: "none" }, t);
  // korektor głosu w dolnym panelu: słupki skaczą na każdym słowie lektora (bez tekstu)
  (() => {
    if (!VO.length) return;
    const box = document.createElement("div");
    box.style.cssText = "position:absolute;left:335px;top:1337px;width:558px;height:100px;display:flex;align-items:center;gap:10px;pointer-events:none";
    const bars = [];
    for (let i = 0; i < 28; i++) {
      const b = document.createElement("div");
      b.style.cssText = "flex:1;height:100%;background:var(--cyan);opacity:0.85;transform-origin:50% 50%;box-shadow:0 0 12px color-mix(in srgb,var(--cyan) 45%,transparent)";
      box.appendChild(b);
      bars.push(b);
    }
    R.appendChild(box);
    gsap.set(bars, { scaleY: 0.06 });
    VO.forEach((w, k) => {
      const t0 = w.s + LEAD, d = Math.max(0.12, w.x - w.s);
      bars.forEach((b, i) => {
        const h = 0.25 + 0.75 * Math.abs(Math.sin((i + 1) * 1.7 + k * 2.3)) * (1 - Math.abs(i - 13.5) / 20);
        tl.to(b, { scaleY: h, duration: d * 0.45, ease: "power2.out" }, t0);
        tl.to(b, { scaleY: 0.06, duration: d * 0.55, ease: "power2.in" }, t0 + d * 0.45);
      });
    });
  })();

  // Wygaszenie przed wymianą napisu i krótki, jednorazowy impuls wskaźnika.
  const FADE = (sel, t, d = 0.1) =>
    tl.fromTo(els(sel), { opacity: 1 }, { opacity: 0, duration: d, ease: "none", immediateRender: false }, t);
  // przygasza element, ale zostawia go na ekranie (poprzednie pozycje listy)
  const DIM = (sel, t, o = 0.5) =>
    tl.fromTo(els(sel), { opacity: 1 }, { opacity: o, duration: 0.1, ease: "none", immediateRender: false }, t);
  const PULSE = (sel, t, { scale = 1.12, d = 0.35, repeat = 1 } = {}) =>
    tl.fromTo(els(sel), { scale: 1 }, { scale, duration: d, ease: "sine.inOut", yoyo: true, repeat, immediateRender: false }, t);
