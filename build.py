#!/usr/bin/env python3
"""Turns index.html (the one source) into docs/, the copy GitHub Pages serves.
Run from the repository root: python3 build.py"""
import base64, hashlib, json, pathlib, re, shutil
root = pathlib.Path(__file__).resolve().parent
out, assets = root / "docs", root / "assets"
s = (root / "index.html").read_text()
shutil.rmtree(out, ignore_errors=True); shutil.copytree(assets, out)

def once(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)

s, n = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>', "", s); assert n == 1
s, n = re.subn(r'<meta name="claude:search"[^>]*>', '<meta name="robots" content="noindex">', s); assert n == 1
once('<html lang="en">', '<html lang="en" data-app="phone">')
once("width=device-width,initial-scale=1", "width=device-width,initial-scale=1,viewport-fit=cover")
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212"
EXT = "U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0"
face = "".join(f'@font-face{{font-family:"{fam}";src:url({f}{sub}.woff2) format("woff2");font-weight:{w};font-display:swap;unicode-range:{u}}}'
    for fam, f, w in (("Fredoka", "fredoka", "300 700"), ("Nunito Sans", "nunito-sans", "200 1000")) for sub, u in (("", LATIN), ("-ext", EXT)))
# "html" in front keeps these stronger than the page's own rules, which come later in the file
css = face + "body{padding:env(safe-area-inset-top) env(safe-area-inset-right) 0 env(safe-area-inset-left)}html #hud{margin-top:calc(-1*env(safe-area-inset-top));padding-top:calc(6px + env(safe-area-inset-top))}html .den{padding-top:calc(14px + env(safe-area-inset-top));padding-bottom:calc(24px + env(safe-area-inset-bottom))}html{background:#072860;-webkit-text-size-adjust:100%}"
body = s[s.rindex("<script>") + 8:s.rindex("</script>")]
h = base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
# The browser enforces this list: no script but this one, and no request to any other site.
csp = f"default-src 'none'; script-src 'sha256-{h}'; style-src 'unsafe-inline'; font-src 'self'; img-src 'self' data:; manifest-src 'self'; worker-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'"
head = f'''<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="no-referrer">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Accountability Fish"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="theme-color" content="#1f7ae0">
<style>{css}</style>
'''
once('<meta charset="utf-8">', '<meta charset="utf-8">\n' + head)
(out / "index.html").write_text(s)
(out / "manifest.webmanifest").write_text(json.dumps({"name": "Accountability Fish", "short_name": "Accountability Fish", "id": "./", "start_url": "./", "scope": "./", "display": "standalone", "background_color": "#1f7ae0", "theme_color": "#1f7ae0",
    "icons": [{"src": f"icon-{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)]}, indent=1))
files = sorted(p.name for p in out.iterdir())
ver = hashlib.sha256(b"".join((out / f).read_bytes() for f in files)).hexdigest()[:12]
(out / "sw.js").write_text('''/* Offline support. Tries the site first, so updates arrive, and falls back to the saved copy. */
const C="budget-%s",F=%s;
addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{cache:"reload"})))).then(()=>skipWaiting())));
addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith("budget-")&&n!==C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||new URL(r.url).origin!==location.origin)return;
 const saved=()=>caches.open(C).then(c=>c.match(r.mode==="navigate"?"./":r,{ignoreSearch:true}));
 if(r.mode!=="navigate"){e.respondWith(saved().then(x=>x||fetch(r)));return}
 const slow=new Promise(ok=>setTimeout(ok,3000)).then(saved);
 e.respondWith(Promise.race([fetch(r).then(x=>x.ok?x:saved().then(y=>y||x)),slow.then(x=>x||fetch(r))]).catch(()=>saved().then(x=>x||Response.error())))});
''' % (ver, json.dumps(["./"] + [f for f in files if f != "index.html"])))
(out / ".nojekyll").write_text("")
print("built", ver, sorted(p.name for p in out.iterdir()))
