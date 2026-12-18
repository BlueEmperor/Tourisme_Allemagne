// Hors ligne : sert depuis le cache, puis met à jour en arrière-plan (les changements apparaissent à l'ouverture suivante).
const CACHE = "hagnau-v1";
const CORE = ["v2.html", "data.js", "fiches.js", "ratings.js", "manifest.json", "icon-192.png", "icon-512.png",
  "https://cdn.tailwindcss.com", "https://unpkg.com/leaflet@1.9.4/dist/leaflet.css", "https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"];

self.addEventListener("install", e => e.waitUntil((async () => {
  const c = await caches.open(CACHE);
  // no-cors : la CDN Tailwind n'autorise pas CORS (cache.add refuserait sa réponse opaque, d'où fetch + put).
  const save = u => fetch(new Request(u, { mode: "no-cors" })).then(r => c.put(u, r)).catch(() => {});
  // Toutes les photos aussi, pour que les fiches marchent sans réseau ; un fichier manquant ne bloque pas l'installation.
  const imgs = await fetch("images.json").then(r => r.json()).catch(() => ({}));
  await Promise.all([...CORE, ...Object.values(imgs).map(i => i.file)].map(save));
  self.skipWaiting();
})()));

self.addEventListener("activate", e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())
));

self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  // Les tuiles de carte ne sont pas mises en cache (trop lourdes, et interdit par les conditions d'OSM).
  if (e.request.method !== "GET" || !(url.origin === location.origin || /^(unpkg\.com|cdn\.tailwindcss\.com)$/.test(url.hostname))) return;
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(e.request, { ignoreSearch: true });
    const net = fetch(e.request).then(r => { if (r.ok || r.type === "opaque") c.put(e.request, r.clone()); return r; });
    if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
    return net;
  }));
});
