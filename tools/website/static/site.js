// The key bar's keys, as Navigator's: F1 the contents, F2 Install, F3/F4 the
// previous and next page, F8 the page's Markdown on GitHub (F5 is left to
// reload), F9 the Language menu, Esc closes a menu.  The page
// needs none of this; every key is a link too.
document.addEventListener("keydown", (event) => {
  if (event.ctrlKey || event.altKey || event.metaKey || event.shiftKey) return;
  const open = document.querySelector("details.menu[open]");
  if (event.key === "Escape" && open) {
    open.open = false;
    open.querySelector("summary").focus();
    return;
  }
  const language = document.getElementById("language");
  if (event.key === "F9" && language) {
    event.preventDefault();
    language.open = true;
    const first = language.querySelector("a");
    if (first) first.focus();
    return;
  }
  const link = document.querySelector(`.keybar a[data-key="${event.key}"]`);
  if (link) {
    event.preventDefault();
    window.location.href = link.href;
  }
});

// A click outside an open menu closes it, and opening one closes the other,
// as DN's menu boxes do.
document.addEventListener("click", (event) => {
  for (const menu of document.querySelectorAll("details.menu[open]")) {
    if (!menu.contains(event.target)) menu.open = false;
  }
});

// The Font menu: the system's monospace or the IBM VGA's 8x16, a class on
// <html> that site.css reads, remembered for the next page and the next visit
// (the inline script in <head> puts it back before the first paint).  It is
// hidden until here, since it does nothing without a script.
(() => {
  const menu = document.getElementById("font");
  if (!menu) return;
  const root = document.documentElement;
  const show = () => {
    for (const button of menu.querySelectorAll("button[data-font]")) {
      const chosen = root.classList.contains(button.dataset.font);
      button.setAttribute("aria-checked", String(chosen));
      button.querySelector(".mark").textContent = chosen ? "(•)" : "( )";
    }
  };
  menu.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-font]");
    if (!button) return;
    root.className = button.dataset.font;
    try { localStorage.setItem("navigator-font", button.dataset.font); } catch (error) { /* private mode */ }
    show();
    menu.open = false;
  });
  menu.hidden = false;
  show();
})();

// A tree's groups (Help's contents, the widget showroom's, the reference's
// packages): collapsible branches, [+] closed and [-] open as Navigator's
// TreeView draws them.  A row names every group it is in, innermost last, in
// data-in, and shows only while all of them are open.  The HTML has them all
// open, so the tree is whole without a script; here every group but the
// current page's (or the current page itself, for a package) is closed, and a
// click (or Enter or Space) on a group opens or closes it.
(() => {
  const toggles = new Map();
  for (const button of document.querySelectorAll(".tree button.toggle[data-group]")) {
    toggles.set(button.dataset.group, button);
  }
  const isOpen = (id) => toggles.get(id)?.getAttribute("aria-expanded") !== "false";
  const show = (button, open) => {
    button.setAttribute("aria-expanded", String(open));
    button.querySelector(".mark").textContent = open ? "[-]" : "[+]";
    for (const row of document.querySelectorAll(`.tree li[data-in~="${button.dataset.group}"]`)) {
      row.hidden = !row.dataset.in.split(" ").every(isOpen);
    }
  };
  for (const button of toggles.values()) {
    const id = button.dataset.group;
    const here = document.querySelector(`.tree li.selected[data-in~="${id}"]`) !== null
      || button.closest("li").classList.contains("selected");
    if (!here) show(button, false);
    button.addEventListener("click", () => show(button, !isOpen(id)));
  }
})();
