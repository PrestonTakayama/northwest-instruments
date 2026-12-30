// Home page: the moving music staff behind "Procuring Instruments".
// Five wavy lines drift like the staff in the logo, and notes ride along them.
// It draws on the <canvas id="staff"> that sits behind the headline.

(function () {
  const canvas = document.getElementById("staff");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  let W = 0, H = 0;        // size of the drawing area in CSS pixels
  let gap = 16;            // space between staff lines
  let notes = [];          // each note: where it is across the page, which line it sits on, what kind it is

  function resize() {
    const box = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = box.width; H = box.height;
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    gap = W < 700 ? 11 : 16;
    // one note about every 120 pixels, on a fixed pattern so it looks the same every visit
    const count = Math.max(6, Math.round(W / 120));
    const slots = [1, -2, 3, 0, -3, 2, -1, 4, -4, 1, 3, -2];
    notes = Array.from({ length: count }, (_, i) => ({
      at: i / count,                          // 0 to 1 across the page
      slot: slots[i % slots.length] / 2,      // which line or space (in line gaps, 0 is the middle line)
      pair: i % 4 === 2                       // every fourth one is two notes joined by a beam
    }));
  }

  // Height of the middle staff line at x. Two slow waves added together.
  function wave(x, t) {
    return H * 0.52
      + H * 0.15 * Math.sin(x / W * 5.2 + t * 0.22)
      + H * 0.06 * Math.sin(x / W * 11 - t * 0.31 + 1.7);
  }

  function drawHead(x, y) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(-0.35);
    ctx.beginPath();
    ctx.ellipse(0, 0, gap * 0.62, gap * 0.44, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function drawNote(n, t) {
    const x = ((n.at + t * 0.012) % 1) * (W + 120) - 60;   // drifts left to right, then comes back around
    const y = wave(x, t) + n.slot * gap;
    const stem = gap * 3.1, sx = gap * 0.55;
    ctx.lineWidth = Math.max(1.6, gap * 0.12);
    drawHead(x, y);
    ctx.beginPath(); ctx.moveTo(x + sx, y - 2); ctx.lineTo(x + sx, y - stem); ctx.stroke();
    if (n.pair) {
      const x2 = x + gap * 2.4, y2 = wave(x2, t) + (n.slot - 0.5) * gap;
      drawHead(x2, y2);
      ctx.beginPath(); ctx.moveTo(x2 + sx, y2 - 2); ctx.lineTo(x2 + sx, y2 - stem); ctx.stroke();
      ctx.lineWidth = gap * 0.34;
      ctx.beginPath(); ctx.moveTo(x + sx, y - stem); ctx.lineTo(x2 + sx, y2 - stem); ctx.stroke();
    }
  }

  function draw(ms) {
    const t = ms / 1000;
    ctx.clearRect(0, 0, W, H);
    // same blue to purple as the logo
    const ink = ctx.createLinearGradient(0, 0, W, 0);
    ink.addColorStop(0, "#3d49b5");
    ink.addColorStop(1, "#8a4bd0");
    ctx.strokeStyle = ink;
    ctx.fillStyle = ink;

    ctx.globalAlpha = 0.3;
    ctx.lineWidth = 1.5;
    for (let line = -2; line <= 2; line++) {
      ctx.beginPath();
      for (let x = -10; x <= W + 10; x += 12) {
        const y = wave(x, t) + line * gap;
        if (x === -10) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }

    ctx.globalAlpha = 0.42;
    notes.forEach(n => drawNote(n, t));
    ctx.globalAlpha = 1;
  }

  resize();
  window.addEventListener("resize", () => { resize(); if (still) draw(8000); });

  if (still) { draw(8000); return; }       // people who turn off motion get one still frame

  // Only animate while the top of the page is on screen.
  let running = false, frame = 0;
  function loop(ms) { draw(ms); if (running) frame = requestAnimationFrame(loop); }
  new IntersectionObserver(entries => {
    const on = entries[0].isIntersecting;
    if (on && !running) { running = true; frame = requestAnimationFrame(loop); }
    if (!on && running) { running = false; cancelAnimationFrame(frame); }
  }).observe(canvas);
})();
