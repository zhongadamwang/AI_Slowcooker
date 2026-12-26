
/* MOCK: page addresses for the navigator. #at=<frame>&c=<choices> is where this page was left; #from=<folder>@<frame>
 * says the page was opened by stepping inside. The browser's back button returns to the parent at the step left. */
(function (L) {
  const h = {};
  location.hash.replace(/^#/, "").split("&").filter(Boolean).forEach(p => { const i = p.indexOf("="); h[p.slice(0, i)] = decodeURIComponent(p.slice(i + 1)); });
  L.from = h.from || null;
  if (h.at) L.initial = { i: +h.at, choices: h.c ? JSON.parse(h.c) : {} };
  L.leave = (player, child) => {
    const st = player ? player.state : { i: 0, choices: {} };
    history.replaceState(null, "", `#at=${st.i}&c=${encodeURIComponent(JSON.stringify(st.choices || {}))}` + (L.from ? `&from=${encodeURIComponent(L.from)}` : ""));
    location.href = L.pages[child] + `#from=${encodeURIComponent(L.folder + "@" + st.i)}`;
  };
  L.goUp = () => {
    if (L.from && L.from.split("@")[0] === L.parentFolder && history.length > 1) return history.back();
    location.href = L.upPage;
  };
})(window.LEVEL);
