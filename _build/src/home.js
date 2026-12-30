// Home page: the map, the instrument buttons and the counting numbers.
// SCHOOLS, MAP_W and MAP_H come from schools.js.

const KINDS = [
  ["all", "All schools"], ["flute", "Flutes"], ["clarinet", "Clarinets"], ["sax", "Saxophones"],
  ["trumpet", "Trumpets"], ["trombone", "Trombones"], ["drum", "Drums"], ["keys", "Keyboards"]
];
let kind = "all";   // which instrument button is on
let hot = -1;       // which school the mouse or keyboard is on (-1 is none)

const $ = id => document.getElementById(id);
const SVG = "http://www.w3.org/2000/svg";
const svg = (tag, attrs) => { const n = document.createElementNS(SVG, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); return n; };
const page = s => "schools/" + s.slug + ".html";

// How many of this kind a school got. null if it got none.
// Drums and keyboards don't always have a number on the site, so those return 0 (got some, no number).
function countOf(s, k) {
  const hits = s.got.filter(g => g[1] === k);
  if (!hits.length) return null;
  return hits.every(g => typeof g[2] === "number") ? hits.reduce((a, g) => a + g[2], 0) : 0;
}

// ---------- The dots. Each one is a link to that school's page. ----------
const dotEls = SCHOOLS.map((s, i) => {
  const a = svg("a", { class: "dot", href: page(s), "aria-label": s.name, transform: `translate(${s.x} ${s.y})` });
  const size = svg("g", { class: "size" }), grow = svg("g", { class: "grow" });
  const num = svg("text", { class: "num", dy: 6 });
  grow.append(svg("circle", { class: "ring", r: 13 }), svg("circle", { class: "core", r: 9.5 }), num);
  size.append(grow);
  // side says where the name goes so names don't run into each other
  const spot = { left: { x: -30, dy: 9, "text-anchor": "end" }, right: { x: 30, dy: 9, "text-anchor": "start" }, above: { x: 14, dy: -26, "text-anchor": "end" } }[s.side];
  const label = svg("text", { class: "name", ...spot });
  label.textContent = s.name;
  a.append(svg("circle", { class: "hit", r: 26 }), size, label);
  a.addEventListener("mouseenter", () => setHot(i));
  a.addEventListener("mouseleave", () => coolSoon());
  a.addEventListener("focus", () => setHot(i));
  a.addEventListener("blur", () => coolSoon());
  $("dots").append(a);
  return { a, num };
});

// ---------- The list next to the map. Same schools, same links. ----------
const rowEls = SCHOOLS.map((s, i) => {
  const a = document.createElement("a");
  a.href = page(s);
  const words = document.createElement("span"); words.className = "w";
  const n = document.createElement("span"); n.className = "n"; n.textContent = s.name;
  const sub = document.createElement("span"); sub.className = "s";
  words.append(n, sub);
  const go = document.createElement("span"); go.className = "go"; go.textContent = "View page \u2192";
  a.append(words, go);
  a.addEventListener("mouseenter", () => setHot(i));
  a.addEventListener("mouseleave", () => coolSoon());
  a.addEventListener("focus", () => setHot(i));
  a.addEventListener("blur", () => coolSoon());
  $("rows").append(a);
  return { a, sub };
});

// ---------- The little photo card that follows the school you point at ----------
// The card is a link too. It waits a moment before it goes away, so you can move the mouse onto it and click.
let cooling = 0;
function coolSoon() {
  clearTimeout(cooling);
  cooling = setTimeout(() => setHot(-1), 250);
}
$("tip").addEventListener("mouseenter", () => clearTimeout(cooling));
$("tip").addEventListener("mouseleave", () => coolSoon());

function setHot(i) {
  clearTimeout(cooling);
  hot = i;
  dotEls.forEach((d, n) => d.a.classList.toggle("is-hot", n === i));
  rowEls.forEach((r, n) => r.a.classList.toggle("is-hot", n === i));
  const tip = $("tip");
  if (i < 0) { tip.hidden = true; return; }
  const s = SCHOOLS[i];
  // Put this dot on top of its neighbors. Only when it isn't already, because moving it
  // while the mouse is on it can make the browser miss the click.
  if ($("dots").lastElementChild !== dotEls[i].a) $("dots").append(dotEls[i].a);
  tip.href = page(s);
  $("tipimg").src = s.thumb;
  $("tipimg").alt = "";
  $("tipname").textContent = s.name;
  $("tipsub").textContent = s.leader;
  // Above the dot, unless the dot is near the top of the map. Never off the side of the page.
  const below = s.y < MAP_H * 0.5;
  const shift = s.x > MAP_W * 0.7 ? "-88%" : s.x < MAP_W * 0.3 ? "-12%" : "-50%";
  tip.style.left = (s.x / MAP_W * 100) + "%";
  tip.style.top = (s.y / MAP_H * 100) + "%";
  tip.style.transform = `translate(${shift}, ${below ? "18px" : "calc(-100% - 18px)"})`;
  tip.hidden = false;
}

// ---------- Light up the schools that got the instrument that's on ----------
function draw() {
  let on = 0;
  SCHOOLS.forEach((s, i) => {
    const c = kind === "all" ? null : countOf(s, kind);
    const match = kind !== "all" && c !== null;
    if (match) on++;
    const { a, num } = dotEls[i];
    a.classList.toggle("is-on", match);
    a.classList.toggle("is-off", kind !== "all" && !match);
    a.classList.toggle("has-num", match && c > 0);
    num.textContent = match && c > 0 ? c : "";
    rowEls[i].a.classList.toggle("is-off", kind !== "all" && !match);
    rowEls[i].sub.textContent = kind === "all" ? s.leader : s.got.filter(g => g[1] === kind).map(g => g[0]).join(", ");
  });
  const label = KINDS.find(k => k[0] === kind)[1];
  $("hint").textContent = kind === "all"
    ? "Click a school to open its page."
    : `${label} went to ${on} of these schools. Click one to open its page.`;
}

KINDS.forEach(([k, label]) => {
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = label;
  b.setAttribute("aria-pressed", String(k === kind));
  b.addEventListener("click", () => {
    kind = k;
    for (const other of $("switch").children) other.setAttribute("aria-pressed", String(other === b));
    draw();
  });
  $("switch").append(b);
});
draw();
