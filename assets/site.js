const root = document.documentElement;
const button = document.getElementById("theme");
const label = () => { button.textContent = root.dataset.theme === "dark" ? "Light mode" : "Dark mode"; };
button.addEventListener("click", () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  localStorage.setItem("theme", root.dataset.theme);
  label();
});
label();

// The sv-SE locale formats dates as YYYY-MM-DD, so they compare as strings.
const today = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Stockholm" });
const isPast = (event) => event.dataset.until < today;

for (const list of document.querySelectorAll(".events")) {
  const events = [...list.children];
  for (const event of events) event.hidden = isPast(event);
  if (events.every(isPast)) {
    list.hidden = true;
    list.nextElementSibling.hidden = false;
  }
}

const next = document.getElementById("next");
if (next) {
  fetch("/events.html")
    .then((response) => response.ok ? response.text() : Promise.reject(response.status))
    .then((html) => {
      const page = new DOMParser().parseFromString(html, "text/html");
      const upcoming = [...page.querySelectorAll("#meetups .events > div")].filter((event) => !isPast(event));
      if (!upcoming.length) return;
      const items = upcoming.slice(0, 2).map((event) => {
        const item = document.createElement("li");
        item.append(event.querySelector("time"), " ", event.querySelector("a"));
        return item;
      });
      next.querySelector("ul").replaceChildren(...items);
      next.hidden = false;
    })
    .catch((error) => console.warn("Could not load the next meetups:", error));
}
