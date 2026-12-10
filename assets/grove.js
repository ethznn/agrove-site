/* A GROVE — living grove.
   Leaf-pair trees drawn from the brand's grove mark sway in an idle breeze.
   Moving the pointer stirs wind: trees near the cursor lean away and loose leaves drift.
   Respects prefers-reduced-motion (draws one still frame) and pauses when off screen. */
(() => {
  const root = document.documentElement;
  root.classList.add("js");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Reveal on scroll */
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }), { rootMargin: "0px 0px -8% 0px" });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add("in"));

  document.querySelectorAll("canvas.grove").forEach(grove);
  document.querySelectorAll("[data-rail]").forEach(rail);

  /* Project rail: swipe/scroll-snap track that advances on its own.
     Pauses while hovered, focused, touched, off screen or in a hidden tab; never auto-moves with reduced motion. */
  function rail(track) {
    const section = track.closest("section");
    const behavior = reduce ? "auto" : "smooth";
    const step = () => {
      const a = track.children;
      return a.length > 1 ? a[1].offsetLeft - a[0].offsetLeft : track.clientWidth;
    };
    const overflowing = () => track.scrollWidth > track.clientWidth + 4;
    const go = (dir) => {
      const end = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
      const start = track.scrollLeft <= 4;
      if (dir > 0 && end) track.scrollTo({ left: 0, behavior });
      else if (dir < 0 && start) track.scrollTo({ left: track.scrollWidth, behavior });
      else track.scrollBy({ left: dir * step(), behavior });
    };
    let until = 0, hover = false, visible = false;
    const hold = (ms) => { until = performance.now() + ms; };
    section.querySelectorAll(".rail-btn").forEach((b) => b.addEventListener("click", () => { go(Number(b.dataset.dir)); hold(8000); }));
    const nav = section.querySelector(".rail-nav");
    const sync = () => { if (nav) nav.hidden = !overflowing(); };
    addEventListener("resize", sync); sync();
    if (reduce) return;
    track.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") hover = true; });
    track.addEventListener("pointerleave", () => { hover = false; });
    ["pointerdown", "wheel", "touchstart", "keydown"].forEach((ev) => track.addEventListener(ev, () => hold(8000), { passive: true }));
    track.addEventListener("focusin", () => hold(15000));
    if ("IntersectionObserver" in window) new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.5 }).observe(track);
    else visible = true;
    setInterval(() => {
      if (!visible || hover || document.hidden || performance.now() < until || !overflowing()) return;
      go(1);
    }, 4200);
  }

  function rng(seed) {
    return () => {
      seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
      let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function grove(canvas) {
    const ctx = canvas.getContext("2d");
    const host = canvas.closest("[data-grove-host]") || canvas.parentElement;
    const strip = canvas.dataset.mode === "strip";
    const LAYERS = [
      { color: "#d6dfc9", trunk: "#c8d2ba", h: [0.30, 0.46], count: 10, depth: 0.2, zone: [-0.05, 1.05] },
      { color: "#adc59c", trunk: "#97b188", h: [0.28, 0.42], count: 8, depth: 0.45, zone: [-0.05, 1.05] },
      { color: "#5f8a5d", trunk: "#4b7149", h: [0.26, 0.38], count: 5, depth: 0.75, zone: [0.38, 1.06] },
      { color: "#24493a", trunk: "#1c3b2d", h: [0.22, 0.32], count: 3, depth: 1, zone: [0.62, 1.08] },
    ];
    const LEAF_COLORS = ["#7fa36b", "#9dbb86", "#5f8a5d", "#b8cf9f", "#4f7a52"];
    let W = 0, H = 0, dpr = 1, trees = [], leaves = [];
    let wind = 0, windTarget = 0, t = 0, last = performance.now(), raf = 0, onScreen = true;
    const pointer = { x: -1e4, y: -1e4, nx: 0.5, sx: 0.5, lastX: null, active: false };

    function layout() {
      const rect = canvas.getBoundingClientRect();
      W = Math.max(1, rect.width); H = Math.max(1, rect.height);
      dpr = Math.min(2, devicePixelRatio || 1);
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const r = rng(7);
      const narrow = W < 700;
      const scaleH = strip ? 2.3 : narrow ? 0.9 : 1;
      const density = Math.max(0.45, Math.min(1.25, W / 1280));
      trees = [];
      LAYERS.forEach((L, li) => {
        const n = Math.max(2, Math.round(L.count * (strip ? Math.max(0.6, density) : density)));
        const zone = strip ? [-0.05, 1.05] : L.zone;
        for (let i = 0; i < n; i++) {
          const slot = (i + 0.2 + r() * 0.6) / n;
          const x = W * (zone[0] + slot * (zone[1] - zone[0]));
          const u = Math.max(0, Math.min(1, (x / W - 0.2) / 0.5));
          const clearText = strip ? 1 : narrow ? 0.8 : 0.62 + 0.38 * u * u * (3 - 2 * u);
          const hh = Math.min(strip ? 0.98 : 0.6, (L.h[0] + r() * (L.h[1] - L.h[0])) * scaleH * clearText) * H;
          trees.push({
            layer: li, depth: L.depth, color: L.color, trunk: L.trunk,
            x, h: hh,
            n: 5 + Math.floor(r() * 3), w: 0.85 + r() * 0.3,
            phase: r() * Math.PI * 2, speed: 0.75 + r() * 0.5,
            flex: 0.7 + r() * 0.6 + L.depth * 0.2, b: 0, v: 0,
          });
        }
      });
      if (reduce) draw();
    }

    function leafPath(s, dir, spread) {
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.quadraticCurveTo(dir * spread * 0.95 * s, -0.15 * s, dir * spread * s, -s);
      ctx.quadraticCurveTo(dir * spread * 0.28 * s, -0.62 * s, 0, 0);
      ctx.fill();
    }

    function drawTree(tr, shift) {
      const bx = tr.x + shift, by = H + 2, h = tr.h, b = tr.b;
      const at = (f) => [bx + b * f * f, by - h * f];
      ctx.strokeStyle = tr.trunk;
      ctx.lineWidth = Math.max(1.4, h * 0.016);
      ctx.lineCap = "round";
      const top = at(0.97);
      ctx.beginPath();
      ctx.moveTo(bx, by);
      ctx.quadraticCurveTo(bx + b * 0.25, by - h * 0.5, top[0], top[1]);
      ctx.stroke();
      ctx.fillStyle = tr.color;
      const gust = 1 + Math.min(2, Math.abs(wind)) * 0.6;
      for (let i = 0; i < tr.n; i++) {
        const k = i / (tr.n - 1);
        const f = 0.36 + k * 0.56;
        const [px, py] = at(f);
        const lean = Math.atan2(2 * b * f, h);
        const s = h * 0.19 * (1 - k * 0.5) * tr.w;
        const spread = 0.85 - k * 0.35;
        const flutter = Math.sin(t * 2.3 * tr.speed + tr.phase + i * 1.3) * 0.07 * gust;
        ctx.save(); ctx.translate(px, py); ctx.rotate(lean - flutter - Math.max(0, wind) * 0.05); leafPath(s, -1, spread); ctx.restore();
        ctx.save(); ctx.translate(px, py); ctx.rotate(lean + flutter * 0.7 + Math.min(0, wind) * 0.05); leafPath(s, 1, spread); ctx.restore();
      }
      const [tx, ty] = at(1);
      const s = h * 0.12;
      ctx.save();
      ctx.translate(tx, ty);
      ctx.rotate(Math.atan2(2 * b, h) + Math.sin(t * 2 + tr.phase) * 0.05);
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.quadraticCurveTo(-0.36 * s, -0.52 * s, 0, -s);
      ctx.quadraticCurveTo(0.36 * s, -0.6 * s, 0, 0);
      ctx.fill();
      ctx.restore();
    }

    /* Three slanted light rays echo the /// of the logo */
    function drawRays(shift) {
      if (strip) return;
      for (let i = 0; i < 3; i++) {
        const x0 = W * (0.66 + i * 0.055) + shift * 0.4;
        const bw = Math.max(18, W * 0.028);
        const a = 0.16 + 0.06 * Math.sin(t * 0.5 + i);
        const g = ctx.createLinearGradient(0, 0, 0, H * 0.85);
        g.addColorStop(0, `rgba(127, 163, 107, ${a * 0.35})`);
        g.addColorStop(1, "rgba(127, 163, 107, 0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.moveTo(x0, -10);
        ctx.lineTo(x0 + bw, -10);
        ctx.lineTo(x0 + bw - H * 0.42, H * 0.85);
        ctx.lineTo(x0 - H * 0.42, H * 0.85);
        ctx.closePath();
        ctx.fill();
      }
    }

    function spawnLeaf(x, y, power) {
      if (leaves.length > 70) return;
      leaves.push({
        x, y, vx: (Math.random() - 0.5) * 1.5 + power, vy: -Math.random() * 1.2,
        r: Math.random() * Math.PI * 2, vr: (Math.random() - 0.5) * 0.12,
        s: 5 + Math.random() * 7, ph: Math.random() * 6, c: LEAF_COLORS[(Math.random() * LEAF_COLORS.length) | 0],
      });
    }

    function step(dt) {
      t += dt;
      windTarget *= Math.pow(0.94, dt * 60);
      const breeze = Math.sin(t * 0.35) * 0.35 + Math.sin(t * 0.9) * 0.12;
      wind += (windTarget + breeze - wind) * Math.min(1, dt * 3);
      pointer.sx += (pointer.nx - pointer.sx) * Math.min(1, dt * 2.5);
      const R = Math.max(150, W * 0.13);
      for (const tr of trees) {
        const sway = Math.sin(t * 0.9 * tr.speed + tr.phase) * tr.h * 0.022 + Math.sin(t * 2.1 + tr.phase * 1.7) * tr.h * 0.006;
        let push = 0;
        if (pointer.active) {
          const dx = tr.x - pointer.x;
          const dy = (H - tr.h * 0.6) - pointer.y;
          const d = Math.hypot(dx, dy * 0.7);
          if (d < R) push = Math.sign(dx || 1) * (1 - d / R) ** 2 * tr.h * 0.18 * tr.flex;
        }
        const target = sway + wind * tr.h * 0.07 * tr.flex + push;
        tr.v += (target - tr.b) * 0.055;
        tr.v *= 0.87;
        tr.b += tr.v * Math.min(2, dt * 60);
      }
      if (Math.random() < dt * (strip ? 0.4 : 0.9)) {
        const tr = trees[(Math.random() * trees.length) | 0];
        if (tr) spawnLeaf(tr.x + tr.b, H - tr.h * (0.5 + Math.random() * 0.4), wind * 0.5);
      }
      for (const p of leaves) {
        p.vx += (wind * 1.2 - p.vx) * 0.02;
        p.vy = Math.min(1.1, p.vy + 0.02);
        p.x += (p.vx + Math.sin(t * 2 + p.ph) * 0.5) * dt * 60;
        p.y += p.vy * dt * 60;
        p.r += p.vr * dt * 60;
      }
      leaves = leaves.filter((p) => p.y < H + 20 && p.x > -40 && p.x < W + 40);
    }

    function draw() {
      ctx.clearRect(0, 0, W, H);
      const base = (pointer.sx - 0.5) * -24;
      drawRays(base);
      for (const tr of trees) drawTree(tr, base * tr.depth);
      for (const p of leaves) {
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.r);
        ctx.fillStyle = p.c;
        ctx.globalAlpha = 0.85;
        leafPath(p.s, 1, 0.7);
        ctx.restore();
      }
    }

    function frame(now) {
      raf = 0;
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      step(dt);
      draw();
      if (onScreen && !document.hidden) raf = requestAnimationFrame(frame);
    }
    function start() { if (!raf && !reduce) { last = performance.now(); raf = requestAnimationFrame(frame); } }

    host.addEventListener("pointermove", (e) => {
      const rect = canvas.getBoundingClientRect();
      pointer.x = e.clientX - rect.left;
      pointer.y = e.clientY - rect.top;
      pointer.nx = Math.max(0, Math.min(1, pointer.x / W));
      pointer.active = true;
      if (pointer.lastX !== null) {
        const vx = pointer.x - pointer.lastX;
        windTarget = Math.max(-3, Math.min(3, windTarget + vx * 0.012));
        if (Math.abs(vx) > 7 && Math.random() < 0.35) spawnLeaf(pointer.x, pointer.y, vx * 0.08);
      }
      pointer.lastX = pointer.x;
    }, { passive: true });
    host.addEventListener("pointerleave", () => { pointer.active = false; pointer.lastX = null; });

    new ResizeObserver(layout).observe(canvas);
    layout();
    if (reduce) { draw(); return; }
    new IntersectionObserver(([e]) => { onScreen = e.isIntersecting; if (onScreen) start(); }).observe(canvas);
    document.addEventListener("visibilitychange", () => { if (!document.hidden) start(); });
    start();
  }
})();
