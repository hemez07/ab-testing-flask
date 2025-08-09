// Sends click events to server. Expects window.APP with username and version.
async function track(elementId) {
  const payload = {
    username: (window.APP && window.APP.username) || "anon",
    version: (window.APP && window.APP.version) || "unknown",
    element: elementId
  };

  try {
    // POST JSON to /track
    await fetch("/track", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      credentials: "same-origin"
    });
    // give immediate UI feedback (optional)
    const el = document.getElementById(elementId);
    if (el) {
      el.innerText = "Recorded ✓";
      setTimeout(() => {
        // restore label
        if (payload.version === "A") el.innerText = "Click Me (A)";
        else el.innerText = "Press Here (B)";
      }, 1200);
    }
  } catch (err) {
    console.error("Track error", err);
  }
}
