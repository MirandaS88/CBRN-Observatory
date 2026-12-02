// Observatory page: dive-profile position, explorable crosswalk, copy buttons.
// The page is complete without this script; it adds filtering, sorting, links to a view,
// and the per-framework details.
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // ---------- where am I in the dive
  const links = $$(".rail a[data-stop]");
  const sections = links.map(a => document.getElementById(a.dataset.stop)).filter(Boolean);
  if ("IntersectionObserver" in window && sections.length) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (!en.isIntersecting) return;
        links.forEach(a => {
          const on = a.dataset.stop === en.target.id;
          a.setAttribute("aria-current", on ? "true" : "false");
          // keep the current stop visible when the profile is a sideways bar
          if (on && a.parentElement.parentElement.scrollWidth > a.parentElement.parentElement.clientWidth)
            a.parentElement.parentElement.scrollTo({ left: a.parentElement.offsetLeft - 12, behavior: "smooth" });
        });
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    sections.forEach(s => io.observe(s));
    // the last stop is too short to cross the middle of the screen: mark it at the bottom
    addEventListener("scroll", () => {
      if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4)
        links.forEach(a => a.setAttribute("aria-current", a === links[links.length - 1] ? "true" : "false"));
    }, { passive: true });
  }

  // ---------- crosswalk
  const table = $("#xw");
  if (!table) return;
  const tbody = table.tBodies[0];
  const rows = $$("tr[data-fw]", tbody);
  const details = Object.fromEntries($$("tr.detail", tbody).map(r => [r.dataset.for, r]));
  const fCop = $("#f-cop"), fPos = $("#f-posture"), fSort = $("#f-sort");
  const status = $("#xw-status"), empty = $("#xw-empty");
  $("#xw-controls").hidden = false;

  const params = () => new URLSearchParams(location.search);
  function readState() {
    const p = params();
    fCop.value = p.get("cop") || "";
    fPos.value = p.get("posture") || "";
    fSort.value = p.get("sort") || "";
    return p.get("fw");
  }
  function writeState(fw) {
    const p = new URLSearchParams();
    if (fCop.value) p.set("cop", fCop.value);
    if (fPos.value) p.set("posture", fPos.value);
    if (fSort.value) p.set("sort", fSort.value);
    if (fw) p.set("fw", fw);
    const q = p.toString();
    history.replaceState(null, "", (q ? "?" + q : location.pathname) + "#crosswalk");
  }
  let openFw = null;

  function apply() {
    const keyed = rows.map(r => ({ r, i: +r.dataset.i, n: +r.dataset.n, deep: +r.dataset.deep, full: +r.dataset.full }));
    const s = fSort.value;
    keyed.sort((a, b) => (s ? (b[s] - a[s]) : 0) || a.i - b.i);
    let shown = 0;
    keyed.forEach(({ r }) => {
      const ok = (!fCop.value || r.dataset.cop === fCop.value) && (!fPos.value || r.dataset.posture === fPos.value);
      r.hidden = !ok;
      const det = details[r.dataset.fw];
      tbody.appendChild(r);
      tbody.appendChild(det);
      det.hidden = !ok || openFw !== r.dataset.fw;
      if (ok) shown++;
    });
    empty.hidden = shown > 0;
    const parts = [];
    if (fCop.value) parts.push(fCop.value === "yes" ? "Code signatories" : "not signatories");
    if (fPos.value) { const t = fPos.options[fPos.selectedIndex].text; parts.push(t[0].toLowerCase() + t.slice(1)); }
    status.textContent = `Showing ${shown} of ${rows.length} frameworks` + (parts.length ? `: ${parts.join(", ")}` : "") +
      (s ? `, ordered by ${fSort.options[fSort.selectedIndex].text.toLowerCase()}` : "") + ".";
  }

  function setOpen(fw, key) {
    openFw = fw;
    rows.forEach(r => {
      const on = r.dataset.fw === fw;
      $(".fwbtn", r).setAttribute("aria-expanded", on ? "true" : "false");
      r.classList.toggle("focus", on);
      details[r.dataset.fw].hidden = !on || r.hidden;
    });
    if (fw && key) {
      const j = $(`.j[data-key="${key}"]`, details[fw]);
      $$(".j", details[fw]).forEach(x => x.style.background = "");
      if (j) j.style.background = "#EAF1F6";
    }
    writeState(fw);
  }

  rows.forEach(r => {
    $(".fwbtn", r).addEventListener("click", () => setOpen(openFw === r.dataset.fw ? null : r.dataset.fw));
    $$("td.c", r).forEach(td => {
      td.style.cursor = "pointer";
      td.addEventListener("click", () => setOpen(r.dataset.fw, td.dataset.key));
    });
  });
  [fCop, fPos, fSort].forEach(el => el.addEventListener("change", () => { apply(); writeState(openFw); }));
  $("#f-clear").addEventListener("click", () => { fCop.value = fPos.value = ""; apply(); writeState(openFw); fCop.focus(); });
  $("#f-link").addEventListener("click", async e => {
    writeState(openFw);
    const btn = e.currentTarget, was = btn.textContent;
    try { await navigator.clipboard.writeText(location.href); btn.textContent = "Link copied"; }
    catch { btn.textContent = "Copy the address bar"; }
    setTimeout(() => (btn.textContent = was), 2200);
  });

  // links between the descent and the crosswalk
  document.addEventListener("click", e => {
    const toXw = e.target.closest("a[data-fw]");
    if (toXw) {
      e.preventDefault();
      fCop.value = fPos.value = "";
      apply();
      setOpen(toXw.dataset.fw);
      document.getElementById("crosswalk").scrollIntoView();
      $(`tr[data-fw="${toXw.dataset.fw}"] .fwbtn`).focus({ preventScroll: true });
      return;
    }
    const toClaims = e.target.closest("a[data-open]");
    if (toClaims) {
      const li = document.getElementById("fw-" + toClaims.dataset.open);
      if (li) { $("details", li).open = true; }
    }
  });

  const fw = readState();
  apply();
  if (fw && details[fw]) setOpen(fw);
  if (params().toString() && location.hash === "#crosswalk") document.getElementById("crosswalk").scrollIntoView();

  // ---------- copy citation
  const cbtn = $("#copy-cite");
  if (cbtn && navigator.clipboard) {
    cbtn.hidden = false;
    cbtn.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText($("#citation").textContent.trim()); $("#copied").textContent = "Citation copied."; }
      catch { $("#copied").textContent = "Select the citation above and copy it."; }
    });
  }
})();
