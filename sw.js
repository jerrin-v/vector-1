/* Decrypts the site in the browser. Files under ./s/ do not exist on the server:
   this worker fetches the encrypted file from ./d/, decrypts it with the key the
   visitor unlocked on the front page, and answers with the real file. */
const ROOT = self.registration.scope, SITE = new URL('s/', ROOT);
let key = null, man = null;
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('message', e => { if (e.data === 'lock' || e.data === 'unlock') { key = null; man = null; } });
function db() { return new Promise((ok, no) => { const r = indexedDB.open('v1', 1); r.onupgradeneeded = () => r.result.createObjectStore('k'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); }); }
async function getKey() { if (key) return key; const d = await db(); key = await new Promise(ok => { const q = d.transaction('k').objectStore('k').get('key'); q.onsuccess = () => ok(q.result || null); q.onerror = () => ok(null); }); return key; }
async function open(name, k, mode) { const r = await fetch(new URL('d/' + name, ROOT), { cache: mode || 'force-cache' }); if (!r.ok) throw new Error('missing'); const b = new Uint8Array(await r.arrayBuffer()); return crypto.subtle.decrypt({ name: 'AES-GCM', iv: b.subarray(0, 12) }, k, b.subarray(12)); }
async function serve(url, fresh) {
  const gate = Response.redirect(ROOT, 302);
  try {
    const k = await getKey(); if (!k) return gate;
    // The file list is checked again on every page load, so a new build shows up without clearing anything.
    if (!man || fresh) man = JSON.parse(new TextDecoder().decode(await open('m.bin', k, 'no-cache')));
    let path = decodeURIComponent(url.pathname.slice(SITE.pathname.length)); if (!path || path.endsWith('/')) path += 'index.html';
    const it = man[path]; if (!it) return new Response('Not found', { status: 404 });
    return new Response(await open(it.f, k), { headers: { 'Content-Type': it.t, 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' } });
  } catch (e) { key = null; man = null; return gate; }
}
self.addEventListener('fetch', e => { const u = new URL(e.request.url); if (u.origin === location.origin && u.pathname.startsWith(SITE.pathname)) e.respondWith(serve(u, e.request.mode === 'navigate')); });
