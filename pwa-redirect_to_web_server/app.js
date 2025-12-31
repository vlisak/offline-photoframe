// registrace Service Workeru
if ("serviceWorker" in navigator) {
  navigator.serviceWorker
    .register("./service-worker.js")
    .catch((err) => console.error("SW error:", err));
}

// okamžité přesměrování
window.location.replace("http://10.42.0.1:8000");
