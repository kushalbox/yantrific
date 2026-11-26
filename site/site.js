// Shared behaviour for all Yantrific pages
window.YT = (() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(pointer: fine)").matches;

  function init() {
    // Mobile nav
    const b = document.getElementById("burger"), m = document.getElementById("mnav");
    if (b && m) {
      const set = o => { m.dataset.open = o; b.setAttribute("aria-expanded", o); };
      b.addEventListener("click", () => set(m.dataset.open !== "true"));
      m.querySelectorAll("a").forEach(a => a.addEventListener("click", () => set(false)));
    }

    // Nav hover highlight that glides between links
    const ul = document.querySelector(".nav ul"), hl = ul && ul.querySelector(".hl");
    if (hl) ul.querySelectorAll("a").forEach(a => a.addEventListener("mouseenter", () => {
      hl.style.left = a.offsetLeft + "px"; hl.style.width = a.offsetWidth + "px";
    }));

    // Word-by-word blur reveal for headings marked .words
    document.querySelectorAll(".words").forEach(el => {
      let i = 0;
      const walk = node => [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(t => {
            if (!t) return;
            if (/^\s+$/.test(t)) { frag.append(t); return; }
            const s = document.createElement("span"); s.className = "w"; s.style.setProperty("--i", i++); s.textContent = t; frag.append(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && !n.classList.contains("rot") && n.tagName !== "BR") walk(n);
        else if (n.nodeType === 1 && n.classList.contains("rot")) { n.classList.add("w"); n.style.setProperty("--i", i++); }
      });
      walk(el);
    });

    // Scroll reveal
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("vis"); io.unobserve(e.target); }
    }), { threshold: .12, rootMargin: "0px 0px -40px 0px" });
    document.querySelectorAll(".rv").forEach(el => io.observe(el));

    // Cursor spotlight on tiles
    document.querySelectorAll(".tile").forEach(t => t.addEventListener("pointermove", e => {
      const r = t.getBoundingClientRect();
      t.style.setProperty("--mx", e.clientX - r.left + "px"); t.style.setProperty("--my", e.clientY - r.top + "px");
    }));

    // Magnetic buttons
    if (fine && !reduce) document.querySelectorAll(".mag").forEach(btn => {
      btn.addEventListener("pointermove", e => {
        const r = btn.getBoundingClientRect();
        btn.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .18}px, ${(e.clientY - r.top - r.height / 2) * .3}px)`;
      });
      btn.addEventListener("pointerleave", () => btn.style.transform = "");
    });

    // Count-up numbers
    const cio = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; cio.unobserve(e.target);
      const el = e.target, to = +el.dataset.to, pre = el.dataset.pre || "", suf = el.dataset.suf || "";
      if (reduce) { el.textContent = pre + to + suf; return; }
      const t0 = performance.now(), D = 1400;
      const f = now => { const p = Math.min(1, (now - t0) / D), k = 1 - Math.pow(1 - p, 4); el.textContent = pre + Math.round(to * k) + suf; if (p < 1) requestAnimationFrame(f); };
      requestAnimationFrame(f);
    }), { threshold: .6 });
    document.querySelectorAll("[data-to]").forEach(el => cio.observe(el));

    // Dot field in CTA panels
    document.querySelectorAll(".cta canvas").forEach(dots);
  }

  // Rotating headline word
  function rotate(el, ms = 2600) {
    if (!el || reduce) return;
    const ws = [...el.children]; let i = 0;
    setInterval(() => {
      const cur = ws[i], nxt = ws[(i + 1) % ws.length];
      cur.classList.remove("on"); cur.classList.add("out");
      nxt.classList.remove("out"); nxt.classList.add("on");
      setTimeout(() => cur.classList.remove("out"), 800);
      i = (i + 1) % ws.length;
    }, ms);
  }

  // Shuffling card deck
  function deck(root, onFront) {
    if (!root) return;
    const cards = [...root.querySelectorAll(".card")], dotsEl = [...root.querySelectorAll(".deck-dots i")];
    let order = cards.map((_, i) => i);
    const paint = () => {
      order.forEach((c, p) => cards[c].dataset.p = p);
      dotsEl.forEach((d, j) => { d.classList.remove("on"); if (j === order[0]) { void d.offsetWidth; d.classList.add("on"); } });
      onFront && onFront(cards[order[0]]);
    };
    paint();
    if (reduce) return;
    let timer = 0;
    const next = () => {
      const front = order.shift(); order.push(front);
      cards[front].dataset.p = "out";
      order.slice(0, -1).forEach((c, p) => cards[c].dataset.p = p);
      setTimeout(paint, 450);
    };
    new IntersectionObserver(es => {
      if (es[0].isIntersecting && !timer) timer = setInterval(next, 3600);
      else if (!es[0].isIntersecting && timer) { clearInterval(timer); timer = 0; }
    }).observe(root);
  }

  // Scroll-linked progress rail for steps
  function steps(root) {
    if (!root) return;
    const rail = root.querySelector(".rail i"), items = [...root.querySelectorAll(".step")];
    const upd = () => {
      const r = root.getBoundingClientRect(), mid = innerHeight * .55;
      const p = Math.max(0, Math.min(1, (mid - r.top) / r.height));
      root.style.setProperty("--p", p);
      if (rail) rail.style.height = p * 100 + "%";
      items.forEach(s => s.classList.toggle("lit", s.getBoundingClientRect().top < mid));
    };
    addEventListener("scroll", upd, { passive: true }); addEventListener("resize", upd); upd();
  }

  // Interactive dot field: a calm wave; dots swell near the cursor
  function dots(cv) {
    const ctx = cv.getContext("2d"); if (!ctx) return;
    let w = 0, h = 0, dpr = 1, mx = -999, my = -999, raf = 0, t = 0, vis = false;
    const size = () => { dpr = Math.min(2, devicePixelRatio || 1); w = cv.clientWidth; h = cv.clientHeight; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
    const G = 22;
    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (let y = G / 2; y < h; y += G) for (let x = G / 2; x < w; x += G) {
        const wave = Math.sin(x * .012 + t) * Math.cos(y * .018 - t * .7);
        const d = Math.hypot(x - mx, y - my), near = Math.max(0, 1 - d / 160);
        const r = .7 + (wave + 1) * .45 + near * 2.4;
        ctx.fillStyle = `rgba(255,255,255,${.07 + (wave + 1) * .05 + near * .5})`;
        ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill();
      }
    };
    const loop = () => { t += .012; draw(); raf = requestAnimationFrame(loop); };
    size(); addEventListener("resize", () => { size(); draw(); });
    cv.parentElement.addEventListener("pointermove", e => { const r = cv.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
    cv.parentElement.addEventListener("pointerleave", () => { mx = my = -999; });
    if (reduce) { draw(); return; }
    new IntersectionObserver(es => {
      vis = es[0].isIntersecting;
      if (vis && !raf) loop(); else if (!vis && raf) { cancelAnimationFrame(raf); raf = 0; }
    }).observe(cv);
  }

  return { init, rotate, deck, steps };
})();
