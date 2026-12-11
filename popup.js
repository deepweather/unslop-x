const DEFAULTS = { enabled: true, mode: "post" };
const enabled = document.getElementById("enabled");
const mode = document.getElementById("mode");

const sync = () => mode.classList.toggle("disabled", !enabled.checked);

chrome.storage.sync.get(DEFAULTS, (s) => {
  enabled.checked = s.enabled;
  document.querySelector(`input[value="${s.mode}"]`).checked = true;
  sync();
});

enabled.addEventListener("change", () => {
  sync();
  chrome.storage.sync.set({ enabled: enabled.checked });
});
document.querySelectorAll('input[name="mode"]').forEach((r) =>
  r.addEventListener("change", () => chrome.storage.sync.set({ mode: r.value }))
);
