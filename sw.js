/* Family Brawl art cache (Dec 2026, Alex: the game was glitchy on bad Wi-Fi, even in solo).
   Keeps every fighter's and arena's pictures on the phone, so once a picture has been downloaded the game never waits
   on the connection for it again. Only pictures under fighters/ and arenas/ with a ?v= content hash are touched: their
   address changes whenever the picture does, so a kept copy is never out of date. Everything else (the page itself,
   version.json for updates, online play) goes to the network exactly as before. */
const CACHE = 'fb-art-1';
const isArt = u => u.origin === location.origin && /\/(fighters|arenas)\//.test(u.pathname) && u.searchParams.has('v');
const keyOf = u => { const k = new URL(u.href); k.searchParams.delete('r'); return k.href; };   // r = the game's retry count

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || !isArt(u)) return;
  const key = keyOf(u);
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(key);
    if (hit) return hit;
    const r = await fetch(key);
    if (r.ok) await c.put(key, r.clone());
    return r;
  }));
});

// The game sends the addresses of the current pictures: drop kept copies of pictures that have since been replaced.
self.addEventListener('message', e => {
  const keep = e.data && e.data.keep; if (!Array.isArray(keep)) return;
  const want = new Set(keep.map(a => keyOf(new URL(a, self.registration.scope))));
  e.waitUntil(caches.open(CACHE).then(async c => {
    for (const req of await c.keys()) if (!want.has(req.url)) await c.delete(req);
  }));
});
