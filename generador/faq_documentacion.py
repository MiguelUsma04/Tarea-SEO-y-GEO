"""Inserta en /documentacion/ el banco de 80 preguntas de Carlos (contenido/banco-preguntas-carlos-2026-11-30.md).

Uso: python3 faq_documentacion.py  -> modifica ../publicado/documentacion/index.html (idempotente).
"""
import html, json, os, re

BASE = os.path.join(os.path.dirname(__file__), "..")
MD = os.path.join(BASE, "contenido", "banco-preguntas-carlos-2026-11-30.md")
HTML = os.path.join(BASE, "publicado", "documentacion", "index.html")
INI, FIN = "<!-- FAQ-BANCO:INICIO -->", "<!-- FAQ-BANCO:FIN -->"
ANCLA = "  <!-- /CONTENIDO 4 SECTION -->"

# Frases que apuntan a secciones de esta misma guía
GUIA = {
    "en la sección Integrar canales: WhatsApp de esta misma guía": 'en la sección <a href="#integrarcanalWhatsApp">Integrar canales: WhatsApp</a> de esta misma guía',
    "en la sección de mensajes masivos de esta guía": 'en la sección de <a href="#comomandarmensajesmasivos">mensajes masivos</a> de esta guía',
}


def links(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)


def parse():
    temas, cur, q = [], None, None
    for line in open(MD).read().split("\n"):
        if line.startswith("## "):
            cur = {"tema": line[3:].strip(), "qs": []}; temas.append(cur)
        elif line.startswith("### "):
            q = {"q": re.sub(r"^\d+\.\s*", "", line[4:].strip()), "a": "", "src": ""}; cur["qs"].append(q)
        elif q and line.startswith("Fuente"):
            q["src"] = line.split(":", 1)[1].strip()
        elif q and line.strip() and not q["a"]:
            q["a"] = line.strip()
    return temas


def build(temas):
    css = """<style>
.gmfaq{background:#f5f6fb;padding:56px 16px;color:#1f1f3a;font-family:monse4,Montserrat,Arial,sans-serif}
.gmfaq .in{max-width:900px;margin:0 auto}
.gmfaq h2{font-family:monse2,Montserrat,Arial,sans-serif;color:rgb(0,19,127);text-align:center;font-size:28px;margin:0 0 8px}
.gmfaq .sub{text-align:center;color:#555;margin:0 0 28px;font-size:15px}
.gmfaq h3{font-family:monse2,Montserrat,Arial,sans-serif;color:rgb(31,31,114);font-size:20px;margin:30px 0 12px}
.gmfaq details{background:#fff;border:1px solid #dfe2f0;border-radius:10px;margin:0 0 10px;padding:0 18px}
.gmfaq summary{cursor:pointer;font-family:monse2,Montserrat,Arial,sans-serif;font-weight:400;padding:14px 0;font-size:16px;line-height:1.4}
.gmfaq details p{margin:0 0 12px;line-height:1.65;font-size:15px;overflow-wrap:anywhere}
.gmfaq .src{font-size:13px;color:#666}
.gmfaq a{color:rgb(0,19,127)}
</style>"""
    out, faq, n = [INI, css, '<section class="gmfaq" id="preguntas-frecuentes"><div class="in">',
                   "<h2>Preguntas frecuentes: WhatsApp API, CRM de WhatsApp y Kommo</h2>",
                   '<p class="sub">80 respuestas del equipo de implementación de Gmarketing, Gold Partner de Kommo desde 2020. Cada respuesta cita su fuente oficial. Actualizado el 30 de noviembre de 2026.</p>'], [], 0
    for t in temas:
        out.append(f"<h3>{html.escape(t['tema'])}</h3>")
        for q in t["qs"]:
            n += 1
            a = links(q["a"])
            for k, v in GUIA.items():
                a = a.replace(html.escape(k, quote=False), v)
            out.append(f'<details id="faq-{n}"><summary>{html.escape(q["q"])}</summary><p>{a}</p>'
                       + (f'<p class="src">Fuentes: {links(q["src"])}</p>' if q["src"] else "") + "</details>")
            faq.append({"@type": "Question", "name": q["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}})
    out.append("</div></section>")
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": "https://crmformeta.com/documentacion/#faq", "mainEntity": faq}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>")
    out.append(FIN)
    return "\n".join(out), n


if __name__ == "__main__":
    bloque, n = build(parse())
    s = open(HTML).read()
    if INI in s:
        s = s[:s.index(INI)] + bloque + s[s.index(FIN) + len(FIN):]
    else:
        assert s.count(ANCLA) == 1
        s = s.replace(ANCLA, bloque + "\n" + ANCLA)
    open(HTML, "w").write(s)
    print("preguntas:", n)
