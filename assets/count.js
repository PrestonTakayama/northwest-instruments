// The big numbers count up the first time they scroll into view. Used on the home and About pages.
const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
if (!still && "IntersectionObserver" in window) {
  const nums = [...document.querySelectorAll("#nums b")];
  nums.forEach(b => { b.textContent = "0" + b.dataset.end; });
  const watch = new IntersectionObserver(entries => {
    if (!entries.some(en => en.isIntersecting)) return;
    watch.disconnect();
    const start = performance.now(), ms = 1400;
    const tick = now => {
      const t = Math.min(1, (now - start) / ms), ease = 1 - Math.pow(1 - t, 3);
      nums.forEach(b => { b.textContent = Math.round(b.dataset.to * ease) + b.dataset.end; });
      if (t < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }, { threshold: 0.4 });
  watch.observe(document.getElementById("nums"));
}
