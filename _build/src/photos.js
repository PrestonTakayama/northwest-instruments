// Click a photo to see it big (school pages, Press/Media, Partners, Non-Profit). Arrow keys or the buttons go to the next one.
const shots = [...document.querySelectorAll(".shot")];
const viewer = document.getElementById("viewer");
const viewimg = document.getElementById("viewimg");
let at = 0;   // which photo is open

function show(i) {
  at = (i + shots.length) % shots.length;
  viewimg.src = shots[at].dataset.full;
  viewimg.alt = shots[at].querySelector("img").alt;
  if (!viewer.open) viewer.showModal();
}

shots.forEach((b, i) => b.addEventListener("click", () => show(i)));
document.getElementById("viewprev").addEventListener("click", () => show(at - 1));
document.getElementById("viewnext").addEventListener("click", () => show(at + 1));
document.getElementById("viewclose").addEventListener("click", () => viewer.close());
viewer.addEventListener("click", e => { if (e.target === viewer) viewer.close(); });   // click the dark area to close
viewer.addEventListener("keydown", e => {
  if (e.key === "ArrowLeft") show(at - 1);
  if (e.key === "ArrowRight") show(at + 1);
});
