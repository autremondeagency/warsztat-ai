  // ---- pikselowe postacie do scen z newsami (build.py wkleja ten plik w miejsce {{ROBOTY}}) ----
  // Wszystko z prostokątów: robot ma osobne części, żeby dało się go rozrzucić po upadku.
  const RB_K = "#12050a";
  const RB_EL = (parent, css) => {
    const e = document.createElement("div");
    e.style.cssText = "position:absolute;" + css;
    parent.appendChild(e);
    return e;
  };
  // prostokąt w jednostkach piksela (u = bok piksela w px)
  const PXR = (parent, u, x, y, w, h, color) => RB_EL(parent, `left:${x * u}px;top:${y * u}px;width:${w * u}px;height:${h * u}px;background:${color}`);
  // prostokąt z ciemnym obrysem
  const BOXR = (parent, u, x, y, w, h, color, b = 0.5) =>
    RB_EL(parent, `left:${x * u}px;top:${y * u}px;width:${w * u}px;height:${h * u}px;background:${color};border:${b * u}px solid ${RB_K};box-sizing:border-box`);
  // część ciała: pusty pojemnik z punktem obrotu w stawie
  const PARTR = (root, u, x, y, w, h, origin) => RB_EL(root, `left:${x * u}px;top:${y * u}px;width:${w * u}px;height:${h * u}px;transform-origin:${origin}`);

  // robot humanoidalny, siatka 12×26; o: u, x, y, col (blacha), sh (cień), eye, acc, nr (numer startowy)
  const ROBOT = (box, o = {}) => {
    const u = o.u ?? 10;
    const C = o.col ?? "#c9d1dc", S = o.sh ?? "#8d97a5", E = o.eye ?? "#4fd6ff", A = o.acc ?? "#ffc247";
    const root = RB_EL(typeof box === "string" ? q(box) : box, `left:${o.x ?? 0}px;top:${o.y ?? 0}px;width:${12 * u}px;height:${26 * u}px`);
    const legL = PARTR(root, u, 2, 16, 4, 10, "50% 4%");
    BOXR(legL, u, 0.5, 0, 3, 8.5, S);
    BOXR(legL, u, 0, 8, 4, 2, C);
    const legR = PARTR(root, u, 6, 16, 4, 10, "50% 4%");
    BOXR(legR, u, 0.5, 0, 3, 8.5, S);
    BOXR(legR, u, 0, 8, 4, 2, C);
    const armL = PARTR(root, u, 0, 8, 2.5, 9, "50% 6%");
    BOXR(armL, u, 0, 0, 2.5, 7, S);
    BOXR(armL, u, 0, 6.5, 2.5, 2, C);
    const armR = PARTR(root, u, 9.5, 8, 2.5, 9, "50% 6%");
    BOXR(armR, u, 0, 0, 2.5, 7, S);
    BOXR(armR, u, 0, 6.5, 2.5, 2, C);
    const torso = PARTR(root, u, 2, 7.5, 8, 9.5, "50% 100%");
    BOXR(torso, u, 0, 0, 8, 9.5, C);
    if (o.nr) {
      const bib = BOXR(torso, u, 1.5, 2, 5, 4.5, "#fff1e2", 0.4);
      bib.style.cssText += `;font-family:"Press Start 2P",monospace;font-size:${u * 1.9}px;line-height:${u * 3.7}px;text-align:center;color:${RB_K}`;
      bib.textContent = o.nr;
    } else {
      BOXR(torso, u, 1.5, 1.5, 5, 3.5, "#1a2028", 0.4);
      PXR(torso, u, 2.5, 2.75, 1, 1, A);
      PXR(torso, u, 4.5, 2.75, 1, 1, E);
    }
    PXR(torso, u, 1.5, 7, 5, 0.5, S);
    const head = PARTR(root, u, 3, 0, 6, 8, "50% 100%");
    PXR(head, u, 2.75, 0.8, 0.5, 1.8, RB_K);
    PXR(head, u, 2.4, 0, 1.2, 1.2, A);
    PXR(head, u, 2, 7.4, 2, 0.8, S);
    BOXR(head, u, 0, 2.5, 6, 5, C);
    const eyeL = PXR(head, u, 1.2, 4.2, 1.3, 1.3, E);
    const eyeR = PXR(head, u, 3.5, 4.2, 1.3, 1.3, E);
    const mouth = PXR(head, u, 1.8, 6.2, 2.4, 0.5, RB_K);
    return { root, head, torso, armL, armR, legL, legR, eyeL, eyeR, mouth, u, parts: [head, torso, armL, armR, legL, legR] };
  };
  // chód albo bieg: nogi i ręce na zmianę, skokowo jak w starej grze
  const RB_WALK = (r, t, dur, o = {}) => {
    const a = o.a ?? 22, step = o.step ?? 0.16, n = Math.max(1, Math.round(dur / step));
    for (let i = 0; i < n; i++) {
      const s = i % 2 ? 1 : -1;
      tl.set(r.legL, { rotation: a * s }, t + i * step);
      tl.set(r.legR, { rotation: -a * s }, t + i * step);
      tl.set(r.armL, { rotation: -a * 0.8 * s }, t + i * step);
      tl.set(r.armR, { rotation: a * 0.8 * s }, t + i * step);
      tl.set(r.root, { y: (o.y0 ?? 0) + (i % 2 ? -(o.hop ?? 4) : 0) }, t + i * step);
    }
    tl.set([r.legL, r.legR, r.armL, r.armR], { rotation: 0 }, t + n * step);
    tl.set(r.root, { y: o.y0 ?? 0 }, t + n * step);
  };
  // rozpad na części: każda leci w swoją stronę i ląduje na ziemi (stopy robota stoją na podłożu)
  const RB_SHATTER = (r, t, o = {}) => {
    const u = r.u, g = o.ground ?? 0, k = o.spread ?? 1;
    const cel = [
      [r.head, -8 * k, 18.5, -200],
      [r.torso, 1.5 * k, 9.75, 90],
      [r.armL, -12 * k, 12.25, -100],
      [r.armR, 9 * k, 12.25, 80],
      [r.legL, -4.5 * k, 3, -90],
      [r.legR, 6.5 * k, 3, 90],
    ];
    r.rest = cel.map(([el, dx, dy, rot]) => ({ el, x: dx * u, y: dy * u + g, rot }));
    cel.forEach(([el, dx, dy, rot], i) => {
      const d = 0.3 + i * 0.03;
      tl.set(el, { rotation: 0, transformOrigin: "50% 50%" }, t - 0.001);
      tl.to(el, { x: dx * u * 0.5, y: -2.5 * u, rotation: rot * 0.35, duration: 0.12, ease: "power1.out" }, t);
      tl.to(el, { x: dx * u, y: dy * u + g, rotation: rot, duration: d, ease: "power2.in" }, t + 0.12);
      tl.to(el, { y: dy * u + g - 1.1 * u, duration: 0.07, ease: "power1.out" }, t + 0.12 + d);
      tl.to(el, { y: dy * u + g, duration: 0.09, ease: "power1.in" }, t + 0.19 + d);
    });
  };
  // drgające nogi po upadku (po RB_SHATTER: nogi leżą obrócone o -90 i 90 stopni)
  const RB_TWITCH = (r, t, dur) => {
    const n = Math.round(dur / 0.09);
    for (let i = 0; i < n; i++) {
      tl.set(r.legL, { rotation: -90 + (i % 2 ? 18 : -8) }, t + i * 0.09);
      tl.set(r.legR, { rotation: 90 + (i % 3 ? -16 : 10) }, t + i * 0.09 + 0.04);
    }
    tl.set(r.legL, { rotation: -90 }, t + n * 0.09);
    tl.set(r.legR, { rotation: 90 }, t + n * 0.09);
  };
  // mały człowiek 8×14 (ratownik, strażak, sędzia); o: u, x, y, col (ubranie), kask
  const LUDZIK = (box, o = {}) => {
    const u = o.u ?? 8;
    const root = RB_EL(typeof box === "string" ? q(box) : box, `left:${o.x ?? 0}px;top:${o.y ?? 0}px;width:${8 * u}px;height:${14 * u}px`);
    const legL = PARTR(root, u, 2, 9, 2, 5, "50% 0%");
    PXR(legL, u, 0, 0, 2, 5, "#2b3442");
    const legR = PARTR(root, u, 4, 9, 2, 5, "50% 0%");
    PXR(legR, u, 0, 0, 2, 5, "#2b3442");
    BOXR(root, u, 1.5, 3.5, 5, 6, o.col ?? "#f2ece3", 0.4);
    BOXR(root, u, 2.5, 0.5, 3, 3.4, "#f2c9a0", 0.4);
    if (o.kask) PXR(root, u, 2, 0, 4, 1.4, o.kask);
    if (o.krzyz) {
      PXR(root, u, 3.5, 4.6, 1, 3, "#ff2f5f");
      PXR(root, u, 2.5, 5.6, 3, 1, "#ff2f5f");
    }
    return { root, legL, legR, u };
  };
  const LU_RUN = (m, t, dur, step = 0.1) => {
    const n = Math.round(dur / step);
    for (let i = 0; i < n; i++) {
      tl.set(m.legL, { rotation: i % 2 ? 28 : -28 }, t + i * step);
      tl.set(m.legR, { rotation: i % 2 ? -28 : 28 }, t + i * step);
    }
    tl.set([m.legL, m.legR], { rotation: 0 }, t + n * step);
  };
  // płomień z trzech prostokątów, który skacze skokowo; zwraca element do pokazania i schowania
  const OGIEN = (box, o = {}) => {
    const u = o.u ?? 10;
    const root = RB_EL(typeof box === "string" ? q(box) : box, `left:${o.x ?? 0}px;top:${o.y ?? 0}px;width:${8 * u}px;height:${9 * u}px;transform-origin:50% 100%`);
    const a = PXR(root, u, 0.5, 3, 7, 6, "#ff5a1f");
    const b = PXR(root, u, 1.5, 1.5, 4, 7.5, "#ff9a1f");
    const c = PXR(root, u, 2.5, 4.5, 3, 4.5, "#ffe45c");
    const d = PXR(root, u, 5, 0, 2, 4, "#ff5a1f");
    [a, b, c, d].forEach((e) => (e.style.transformOrigin = "50% 100%"));
    root.flicker = (t, dur) => {
      const n = Math.round(dur / 0.08);
      for (let i = 0; i < n; i++) {
        tl.set(a, { scaleY: 0.8 + ((i * 7) % 5) * 0.09 }, t + i * 0.08);
        tl.set(b, { scaleY: 0.7 + ((i * 3) % 4) * 0.13, x: (i % 3) * u * 0.5 - u * 0.5 }, t + i * 0.08);
        tl.set(c, { scaleY: 0.7 + ((i * 5) % 3) * 0.2 }, t + i * 0.08);
        tl.set(d, { scaleY: 0.4 + ((i * 2) % 3) * 0.4, x: (i % 2) * -u }, t + i * 0.08);
      }
    };
    return root;
  };
