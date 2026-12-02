"""Publica borradores aprobados por Carlos.

Uso:
  python3 herramientas/publicar.py /kommo-crm/ /tracking-whatsapp/          # prepara los archivos
  HOSTINGER_API_TOKEN=xxxx python3 herramientas/publicar.py /kommo-crm/ --subir   # prepara, sube y avisa a Bing

Qué hace con cada página:
1. Revisa que no tenga recuadros amarillos (pend / pend_top). Si tiene, no la publica:
   esas notas son internas y quedarían a la vista de todos.
2. La anota en generador/aprobadas.txt; build.py la genera sin noindex y sin franja de BORRADOR.
3. Regenera todas las páginas del generador.
4. La agrega a publicado/sitemap.xml (lastmod de hoy) y a publicado/llms.txt (sección «Guías y comparativas»).
5. Con --subir: sube la página, sitemap.xml y llms.txt con subir.sh y avisa a IndexNow.

Después de publicar: pedir la indexación en Search Console y enlazar la página desde el home si corresponde.
"""
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GEN = os.path.join(RAIZ, "generador")
PUB = os.path.join(RAIZ, "publicado")
APROBADAS = os.path.join(GEN, "aprobadas.txt")
DOMINIO = "https://crmformeta.com"
INDEXNOW_KEY = "ccc854a102d5781b78e5ad4a162a96b0"
HOY = datetime.date.today().isoformat()

sys.path.insert(0, GEN)
from paginas import PAGINAS  # noqa: E402
from paginas2 import PAGINAS2  # noqa: E402
from paginas3 import PAGINAS3  # noqa: E402
from paginas4 import PAGINAS4  # noqa: E402

TODAS = {p["slug"]: p for p in PAGINAS + PAGINAS2 + PAGINAS3 + PAGINAS4}


def pendientes(p):
    n = len(p.get("pend_top") or [])
    for s in p["sections"]:
        n += len(s.get("pend") or [])
    return n


def leer_aprobadas():
    if not os.path.exists(APROBADAS):
        return []
    return [l.strip() for l in open(APROBADAS) if l.strip() and not l.startswith("#")]


def agregar_sitemap(slug):
    fp = os.path.join(PUB, "sitemap.xml")
    s = open(fp).read()
    loc = f"<loc>{DOMINIO}{slug}</loc>"
    if loc in s:
        s = re.sub(re.escape(loc) + r"<lastmod>[^<]*", loc + f"<lastmod>{HOY}", s)
    else:
        s = s.replace("</urlset>", f"  <url>{loc}<lastmod>{HOY}</lastmod><priority>0.7</priority></url>\n</urlset>")
    open(fp, "w").write(s)


def agregar_llms(p):
    fp = os.path.join(PUB, "llms.txt")
    s = open(fp).read()
    url = DOMINIO + p["slug"]
    if url in s:
        return
    linea = f"- [{p['crumb']}]({url}): {p['desc']}"
    titulo = "## Guías y comparativas"
    if titulo not in s:
        s = s.replace("## Políticas", f"{titulo}\n\n{linea}\n\n## Políticas")
    else:
        i = s.index(titulo) + len(titulo)
        j = s.find("\n## ", i)
        j = len(s) if j < 0 else j
        s = s[:j].rstrip("\n") + "\n" + linea + "\n" + s[j:]
    open(fp, "w").write(s)


def actualizar_home(aprobadas):
    """Columna «Guías» del pie del home con las páginas aprobadas (entre marcadores)."""
    fp = os.path.join(PUB, "index.html")
    s = open(fp).read()
    ini, fin = "<!-- GUIAS-HOME:INICIO", "<!-- GUIAS-HOME:FIN -->"
    if ini not in s:
        print("  aviso: el home no tiene los marcadores GUIAS-HOME; no se agregaron enlaces")
        return False
    a = s.index(ini); a = s.index("-->", a) + 3
    b = s.index(fin)
    enlaces = "".join(f'\n                    <a href="{DOMINIO}{x}" class="hover-button">{TODAS[x]["crumb"]}</a>'
                      for x in sorted(aprobadas) if x in TODAS)
    bloque = (f'\n                <div class="footer-column">{enlaces}\n                </div>\n                ' if enlaces else "\n                ")
    s = s[:a] + bloque + s[b:]
    open(fp, "w").write(s)
    return True


def home_igual_en_vivo():
    """True si el home en vivo es igual al del repo salvo las líneas que reescribe Cloudflare."""
    import difflib
    req = urllib.request.Request(DOMINIO + "/?nc=" + HOY, headers={"User-Agent": "Mozilla/5.0"})
    vivo = urllib.request.urlopen(req, timeout=30).read().decode("utf8", "ignore")
    limpio = lambda t: [l for l in t.splitlines() if not re.search(r"cdn-cgi|cfemail|email-protection", l)]
    base = subprocess.run(["git", "show", "HEAD:publicado/index.html"], capture_output=True, text=True, cwd=RAIZ).stdout
    dif = [l for l in difflib.unified_diff(limpio(base), limpio(vivo), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
    return len(dif) <= 3


def subir(ruta_local, ruta_remota):
    r = subprocess.run(["bash", os.path.join(RAIZ, "subir.sh"), "crmformeta.com", ruta_local, ruta_remota],
                       capture_output=True, text=True, cwd=RAIZ)
    print(f"  subir {ruta_remota}: {r.stdout.strip().replace(chr(10), ' ')} {r.stderr.strip()[:200]}")
    return "201" in r.stdout and "204" in r.stdout


def avisar_indexnow(urls):
    body = json.dumps({"host": "crmformeta.com", "key": INDEXNOW_KEY,
                       "keyLocation": f"{DOMINIO}/{INDEXNOW_KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        print("  IndexNow:", urllib.request.urlopen(req, timeout=30).status)
    except Exception as e:
        print("  IndexNow falló:", e)


def main(args):
    subir_flag = "--subir" in args
    slugs = [a for a in args if a.startswith("/")]
    if not slugs:
        print(__doc__)
        return 1
    malas = []
    for slug in slugs:
        if slug not in TODAS:
            malas.append(f"{slug}: no existe en el generador")
        elif pendientes(TODAS[slug]):
            malas.append(f"{slug}: tiene {pendientes(TODAS[slug])} recuadro(s) amarillo(s); resolverlos o quitarlos en paginas*.py antes de publicar")
    if malas:
        print("No se publicó nada:\n  " + "\n  ".join(malas))
        return 1

    aprobadas = leer_aprobadas()
    with open(APROBADAS, "w") as f:
        f.write("# Páginas aprobadas por Carlos: build.py las genera sin noindex. Una por línea.\n")
        for s in sorted(set(aprobadas + slugs)):
            f.write(s + "\n")
    subprocess.run([sys.executable, os.path.join(GEN, "build.py")], check=True, cwd=GEN, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, os.path.join(GEN, "paginas_legales.py")], check=True, cwd=GEN, stdout=subprocess.DEVNULL)
    todas_aprobadas = sorted(set(aprobadas + slugs))
    home_ok = actualizar_home(todas_aprobadas)

    for slug in slugs:
        html = open(os.path.join(PUB, slug.strip("/"), "index.html")).read()
        assert 'content="noindex' not in html and 'class="gm-draft"' not in html, f"{slug} sigue saliendo como borrador"
        agregar_sitemap(slug)
        agregar_llms(TODAS[slug])
        print(f"{slug}: lista para publicar (sin noindex, en sitemap y llms.txt)")

    if not subir_flag:
        print("\nArchivos preparados. Para subir: HOSTINGER_API_TOKEN=... python3 herramientas/publicar.py "
              + " ".join(slugs) + " --subir")
        return 0
    if not os.environ.get("HOSTINGER_API_TOKEN"):
        print("Falta HOSTINGER_API_TOKEN; no se subió nada.")
        return 1
    ok = True
    # El pie de página cambia en todas las páginas publicadas: se suben todas, más las legales.
    for slug in todas_aprobadas + ["/privacidad/", "/garantia/"]:
        ruta = slug.strip("/") + "/index.html"
        ok &= subir(os.path.join("publicado", ruta), ruta)
    if home_ok:
        if home_igual_en_vivo():
            ok &= subir("publicado/index.html", "index.html")
        else:
            print("  El home en vivo tiene cambios que no están en el repo: NO se subió. Traerlos al repo y repetir.")
            ok = False
    ok &= subir("publicado/sitemap.xml", "sitemap.xml")
    ok &= subir("publicado/llms.txt", "llms.txt")
    if ok:
        avisar_indexnow([DOMINIO + s for s in slugs] + [DOMINIO + "/sitemap.xml"])
        print("\nListo. Falta: pedir la indexación en Search Console y hacer commit.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
