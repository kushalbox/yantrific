// Shared behaviour for all Yantrific pages
window.YT = (() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Die faces 1 to 6 on a 40 × 40 face. Every service carries one.
  const P = { c: [20, 20], tl: [11, 11], tr: [29, 11], ml: [11, 20], mr: [29, 20], bl: [11, 29], br: [29, 29] };
  const FACES = [["c"], ["tl", "br"], ["tl", "c", "br"], ["tl", "tr", "bl", "br"], ["tl", "tr", "c", "bl", "br"], ["tl", "tr", "ml", "mr", "bl", "br"]];
  const die = n => `<svg class="die" viewBox="0 0 40 40" aria-hidden="true"><rect x="1" y="1" width="38" height="38" rx="8"/>${
    FACES[(n - 1) % 6].map((k, i) => `<circle cx="${P[k][0]}" cy="${P[k][1]}" r="3.4" style="transition-delay:${i * 40}ms"/>`).join("")}</svg>`;

  function init() {
    // Die faces: any element with data-die="1..6"
    document.querySelectorAll("[data-die]").forEach(el => el.outerHTML = die(+el.dataset.die));

    // Mobile menu
    const b = document.getElementById("burger"), m = document.getElementById("mnav");
    if (b && m) {
      const set = o => { m.dataset.open = o; b.setAttribute("aria-expanded", o); };
      b.addEventListener("click", () => set(m.dataset.open !== "true"));
      m.querySelectorAll("a").forEach(a => a.addEventListener("click", () => set(false)));
      addEventListener("keydown", e => e.key === "Escape" && set(false));
    }

    // Scroll reveal
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("vis"); io.unobserve(e.target); }
    }), { threshold: .1, rootMargin: "0px 0px -40px 0px" });
    document.querySelectorAll(".rv").forEach(el => io.observe(el));

    // Gentle parallax on full-bleed photographs
    const pics = [...document.querySelectorAll(".shot img, .band img")];
    if (pics.length && !reduce) {
      const upd = () => pics.forEach(img => {
        const r = img.parentElement.getBoundingClientRect();
        if (r.bottom > 0 && r.top < innerHeight) img.style.transform = `translateY(${(r.top / innerHeight) * -5}%)`;
      });
      addEventListener("scroll", upd, { passive: true }); upd();
    }

    // Copy email
    const cp = document.getElementById("copy");
    if (cp) cp.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText("contact@yantrific.com"); cp.textContent = "Copied"; } catch { cp.textContent = "contact@yantrific.com"; }
      setTimeout(() => cp.textContent = "Copy email", 2000);
    });
  }

  return { init, die };
})();
