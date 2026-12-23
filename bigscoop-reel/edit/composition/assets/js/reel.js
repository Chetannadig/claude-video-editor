/* Shared motion helpers. Everything here is a pure function of timeline time (no clocks, seeded randomness). */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const $ = (s) => document.querySelector(s);
  function rng(a) {
    return function () {
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  /* wrap every letter so a line can rise from behind its mask */
  function split(root) {
    const walk = (n) => {
      [...n.childNodes].forEach((c) => {
        if (c.nodeType === 3) {
          const f = document.createDocumentFragment();
          [...c.textContent].forEach((ch) => {
            const s = document.createElement("span");
            s.className = "bsc-ch";
            s.textContent = ch;
            f.appendChild(s);
          });
          c.replaceWith(f);
        } else walk(c);
      });
    };
    walk(root);
    return root.querySelectorAll(".bsc-ch");
  }
  function rise(tl, sel, at, o = {}) {
    const ch = split($(sel));
    tl.fromTo(ch, { yPercent: 125 }, { yPercent: 0, duration: o.dur || 0.75, ease: "expo.out", stagger: o.stagger || 0.02 }, at);
  }
  function rule(tl, sel, at, dur = 0.7) {
    tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: dur, ease: "expo.out" }, at);
  }
  /* slow gold dust and boba pearls behind the food */
  function drift(tl, sel, seed, dur, o = {}) {
    const R = rng(seed), box = $(sel), np = o.pearls ?? 7, ns = o.specks ?? 26;
    for (let i = 0; i < np + ns; i++) {
      const pearl = i < np, e = document.createElement("div");
      e.className = pearl ? "bsc-pearl" : "bsc-speck";
      const s = pearl ? 26 + R() * 46 : 5 + R() * 9;
      const side = R() < 0.5 ? -1 : 1;
      const x = pearl ? 540 + side * (390 + R() * 140) - s / 2 : R() * 1080;
      const y = R() * 1900, up = pearl ? 90 + R() * 150 : 60 + R() * 130;
      e.style.width = e.style.height = s + "px";
      e.style.opacity = pearl ? (o.pearlOpacity ?? 0.55) : 0.25 + R() * 0.5;
      if (o.pearlBg && pearl) e.style.background = o.pearlBg;
      box.appendChild(e);
      tl.fromTo(e, { x, y }, { x: x + (R() - 0.5) * 60, y: y + (o.fall ? up : -up), duration: dur, ease: o.ease || "none" }, 0);
    }
  }
  /* art-deco rays that turn slowly behind the hero */
  function rays(tl, sel, cx, cy, r0, r1, dur, ease = "none", n = 60) {
    const g = document.createElementNS(NS, "g");
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2, l = document.createElementNS(NS, "line"), q = i % 2 ? r1 * 0.82 : r1;
      l.setAttribute("x1", cx + Math.cos(a) * r0); l.setAttribute("y1", cy + Math.sin(a) * r0);
      l.setAttribute("x2", cx + Math.cos(a) * q); l.setAttribute("y2", cy + Math.sin(a) * q);
      l.setAttribute("stroke", "#C9A45C"); l.setAttribute("stroke-width", i % 2 ? 1.5 : 2.5);
      g.appendChild(l);
    }
    $(sel).appendChild(g);
    tl.fromTo(g, { rotation: 0, svgOrigin: cx + " " + cy }, { rotation: 9, svgOrigin: cx + " " + cy, duration: dur, ease }, 0);
  }
  /* gold outline arches that draw themselves around a card */
  function arches(tl, sel, box, at, o = {}) {
    const n = o.n || 3, gap = o.gap || 26;
    for (let i = 1; i <= n; i++) {
      const x = box.x - gap * i, w = box.w + gap * 2 * i, y = box.y - gap * i, b = box.y + box.h, r = box.ry ? box.ry + gap * i * 0.4 : w / 2;
      const p = document.createElementNS(NS, "path");
      p.setAttribute("d", `M${x} ${b}V${y + r}A${w / 2} ${r} 0 0 1 ${x + w} ${y + r}V${b}`);
      p.setAttribute("pathLength", "100"); p.setAttribute("fill", "none"); p.setAttribute("stroke", "#C9A45C");
      p.setAttribute("stroke-width", i === 1 ? 3 : 2); p.setAttribute("opacity", [0.95, 0.5, 0.25][i - 1]);
      p.style.strokeDasharray = "100 120"; p.style.strokeDashoffset = "110";
      $(sel).appendChild(p);
      tl.to(p, { strokeDashoffset: 0, autoRound: false, duration: 1.1, ease: "power2.inOut" }, at + (i - 1) * 0.12);
    }
  }
  const A0 = "inset(100% 24% 0% 24% round 420px 420px 0px 0px)", A1 = "inset(0% 0% 0% 0% round 0px 0px 0px 0px)";
  /* scene change 1: an arch with a gold rim rises and opens to full frame */
  function archWipe(tl, goldSel, sceneSel) {
    tl.fromTo(goldSel, { clipPath: A0 }, { clipPath: A1, duration: 0.4, ease: "power2.inOut" }, 0);
    tl.fromTo(sceneSel, { clipPath: A0 }, { clipPath: A1, duration: 0.4, ease: "power2.inOut" }, 0.014);
  }
  /* scene change 2: a soft gold light sweep uncovers the next layer */
  function sweep(tl, bandSel, layerSel, at) {
    const p = (x) => `polygon(-60px 0px, ${x}px 0px, ${x - 551}px 1920px, -60px 1920px)`;
    tl.fromTo(layerSel, { clipPath: p(-240) }, { clipPath: p(1880), duration: 0.4, ease: "power2.inOut" }, at);
    tl.fromTo(bandSel, { x: -745, skewX: -16 }, { x: 1375, skewX: -16, duration: 0.4, ease: "power2.inOut" }, at);
  }
  /* boba pearls: small seeded physics run, solved once at load, then read back by time */
  function pearls(tl, sel, o) {
    const R = rng(o.seed), box = $(sel), N = o.n, P = [], F = Math.round(o.dur * 60), sub = 6, dt = 1 / 60 / sub;
    for (let i = 0; i < N; i++) {
      const r = o.r[0] + R() * (o.r[1] - o.r[0]);
      P.push({ r, x: o.cx + (R() - 0.5) * o.spread, y: o.y0 - (i / N) * o.column - R() * 60, vx: (R() - 0.5) * 60, vy: o.vy || 500 });
    }
    const track = [P.map((p) => [p.x, p.y])];
    for (let f = 1; f <= F; f++) {
      for (let s = 0; s < sub; s++) {
        P.forEach((p) => { p.vy += o.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; });
        for (let k = 0; k < 3; k++) {
          for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
            const a = P[i], b = P[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1e-3, m = a.r + b.r - d;
            if (m > 0) {
              const nx = dx / d, ny = dy / d; a.x -= nx * m / 2; a.y -= ny * m / 2; b.x += nx * m / 2; b.y += ny * m / 2;
              const rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
              if (rv < 0) { const q = -rv * 0.56; a.vx -= nx * q; a.vy -= ny * q; b.vx += nx * q; b.vy += ny * q; }
            }
          }
          P.forEach((p) => {
            const dx = p.x - o.cx, dy = p.y - o.cy, d = Math.hypot(dx, dy);
            if (dy > 0 && d > o.R - p.r) {
              const nx = dx / d, ny = dy / d; p.x = o.cx + nx * (o.R - p.r); p.y = o.cy + ny * (o.R - p.r);
              const v = p.vx * nx + p.vy * ny; if (v > 0) { p.vx -= 1.22 * v * nx; p.vy -= 1.22 * v * ny; }
              p.vx *= 0.995; p.vy *= 0.995;
            }
          });
        }
        const damp = f > F * 0.6 ? 0.985 : 0.9992;
        P.forEach((p) => { p.vx *= damp; p.vy *= damp; });
      }
      track.push(P.map((p) => [p.x, p.y]));
    }
    const els = P.map((p) => {
      const e = document.createElement("div"); e.className = "bsc-pearl"; e.style.width = e.style.height = p.r * 2 + "px"; box.appendChild(e); return e;
    });
    let cur = 0;
    const clock = { get f() { return cur; }, set f(v) {
      cur = v; const i = Math.max(0, Math.min(F, Math.floor(v))), j = Math.min(F, i + 1), u = v - i;
      els.forEach((e, k) => {
        const a = track[i][k], b = track[j][k];
        e.style.transform = `translate(${(a[0] + (b[0] - a[0]) * u - P[k].r).toFixed(2)}px,${(a[1] + (b[1] - a[1]) * u - P[k].r).toFixed(2)}px)`;
      });
    } };
    clock.f = o.from || 0;
    /* settle: the last stretch eases to a dead stop */
    tl.fromTo(clock, { f: o.from || 0 }, { f: F, duration: (F - (o.from || 0)) / 60, ease: "none" }, o.at || 0);
  }
  window.BSC = { $, rng, split, rise, rule, drift, rays, arches, archWipe, sweep, pearls };
})();
