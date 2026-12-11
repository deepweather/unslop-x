// Unslop X — applies settings and makes sure hidden videos never play audio.
const DEFAULTS = { enabled: true, mode: "post" }; // mode: "post" | "media"

function apply({ enabled, mode }) {
  const root = document.documentElement;
  root.classList.toggle("unslop-off", !enabled);
  root.classList.toggle("unslop-media-only", mode === "media");
}

let settings = { ...DEFAULTS };
chrome.storage.sync.get(DEFAULTS, (s) => { settings = s; apply(s); });
chrome.storage.onChanged.addListener((changes) => {
  for (const [k, { newValue }] of Object.entries(changes)) settings[k] = newValue;
  apply(settings);
});

// Backstop: stop any video from autoplaying, even if X changes its markup.
function silence(v) {
  if (!settings.enabled || v.dataset.unslopped) return;
  v.dataset.unslopped = "1";
  v.autoplay = false;
  v.muted = true;
  v.pause();
  v.addEventListener("play", () => settings.enabled && v.pause());
}

new MutationObserver((muts) => {
  for (const m of muts)
    for (const n of m.addedNodes) {
      if (n.nodeType !== 1) continue;
      if (n.tagName === "VIDEO") silence(n);
      else n.querySelectorAll?.("video").forEach(silence);
    }
}).observe(document, { childList: true, subtree: true });
