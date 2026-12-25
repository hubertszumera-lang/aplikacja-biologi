// Service worker: aplikacja działa offline po pierwszym otwarciu.
// Przy zmianie plików aplikacji podbij numer wersji, żeby stara pamięć podręczna się wyczyściła.
const WERSJA = 'bio-v10';
const PLIKI = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png',
  './icon-maskable-512.png', './apple-touch-icon.png', './favicon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(WERSJA).then(c => c.addAll(PLIKI)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(k => Promise.all(k.filter(n => n !== WERSJA).map(n => caches.delete(n))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const czcionki = url.host === 'fonts.googleapis.com' || url.host === 'fonts.gstatic.com';
  if (url.origin !== location.origin && !czcionki) return;

  // Strona: najpierw sieć (żeby od razu było widać nowe wersje), bez internetu z pamięci.
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => {
      const kopia = r.clone();
      caches.open(WERSJA).then(c => c.put('./index.html', kopia));
      return r;
    }).catch(() => caches.match('./index.html')));
    return;
  }

  // Ikony, manifest, czcionki: z pamięci, w tle odświeżane.
  e.respondWith(caches.match(req).then(zPamieci => {
    const zSieci = fetch(req).then(r => {
      if (r.ok || r.type === 'opaque') { const kopia = r.clone(); caches.open(WERSJA).then(c => c.put(req, kopia)); }
      return r;
    }).catch(() => zPamieci);
    return zPamieci || zSieci;
  }));
});
