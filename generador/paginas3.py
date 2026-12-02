"""Casos de éxito en URLs propias (borradores). Fuente: la sección «Casos de éxito» del home
(antes / después y video de cada cliente). Lo que no está publicado va en recuadros amarillos para Carlos.
Publicar solo con la autorización escrita de cada cliente (tarea de Soporte a9aa0fe2).
"""

DATOS_CASO = ("Carlos: autorización escrita del cliente para nombrarlo (tarea «Conseguir autorización escrita…») y estos "
              "datos para completar la página: sector, ciudad o país, número de asesores, mes y año de la implementación, "
              "qué se configuró en Kommo (embudos, canales, bots o agentes de IA) y una cifra medida antes y después.")

CASOS = [
    {"slug": "pink-rose", "cliente": "Pink Rose", "video": "1163762364", "img": "/images/Pinkrose.webp",
     "antes": "perdían conversaciones entre varias líneas de WhatsApp y respondían con demora.",
     "despues": "gestionan más de 10.000 chats al mes desde Kommo, con IA que responde en 5 segundos.",
     "dato": "más de 10.000 chats al mes"},
    {"slug": "tryp-zahir", "cliente": "Tryp by Wyndham Zahir", "video": "1163761711", "img": "/images/zahir.webp",
     "antes": "la recepción colapsaba con las solicitudes de cotización de habitaciones.",
     "despues": "automatizaron el 80% de las consultas frecuentes y aumentaron las reservas directas, sin depender de agencias de viajes en línea.",
     "dato": "80% de consultas frecuentes automatizadas"},
    {"slug": "move-training", "cliente": "Move Training", "video": "1163761528", "img": "/images/move.webp",
     "antes": "no había seguimiento y los clientes potenciales quedaban olvidados.",
     "despues": "embudos con retargeting automático recuperan el 20% de los leads antiguos.",
     "dato": "20% de leads antiguos recuperados"},
    {"slug": "inversiones-transmundo", "cliente": "Inversiones Transmundo", "video": "1163762229", "img": "/images/Transmundo.webp",
     "antes": "la dirección no tenía control ni métricas del trabajo de los asesores.",
     "despues": "tienen un tablero en tiempo real con indicadores de conversión y tiempos de respuesta por asesor.",
     "dato": "tablero en tiempo real por asesor"},
    {"slug": "impacto-solar", "cliente": "Impacto Solar", "video": "1163762019", "img": "/images/impacto.webp",
     "antes": "los leads de campañas pagadas eran costosos y se enfriaban por la demora en contestar.",
     "despues": "la IA conectada a Kommo asigna el lead y le escribe en menos de 2 segundos.",
     "dato": "primer mensaje en menos de 2 segundos"},
    {"slug": "gestion-documental", "cliente": "Proceso de Gestión Documental", "video": "1163762123", "img": "/images/pgd.webp",
     "antes": "el trabajo comercial dependía de hojas de cálculo y de la memoria de cada asesor.",
     "despues": "el proceso comercial quedó estandarizado en Kommo: predecible y listo para crecer.",
     "dato": "proceso comercial estandarizado"},
]

VIDEO_JS = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.gm-video');if(!a)return;e.preventDefault();
var f=document.createElement('iframe');f.src='https://player.vimeo.com/video/'+a.getAttribute('data-gm-video')+'?autoplay=1&title=0&byline=0&portrait=0';
f.allow='autoplay; fullscreen; picture-in-picture';f.style.cssText='width:100%;aspect-ratio:9/16;max-width:360px;border:0;border-radius:16px;display:block;margin:0 auto';a.replaceWith(f)});</script>"""


def video(c):
    return (f'<a class="gm-video" href="https://vimeo.com/{c["video"]}" data-gm-video="{c["video"]}" '
            f'style="display:block;max-width:360px;margin:0 auto 14px;position:relative">'
            f'<img src="{c["img"]}" alt="Testimonio de {c["cliente"]} sobre Kommo CRM" loading="lazy" decoding="async" '
            f'style="width:100%;border-radius:16px;display:block">'
            f'<span style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:3rem;color:#fff;text-shadow:0 2px 12px #000">▶</span></a>'
            f'<p style="text-align:center">Video del testimonio. Se carga al tocarlo.</p>' + VIDEO_JS)


KOMMO10X = ("La implementación Kommo10X dura 35 días: diagnóstico comercial, embudos en Kommo, conexión de WhatsApp API, "
            "Instagram y Facebook, agentes de IA en n8n, capacitación del equipo y acompañamiento semanal. Tiene garantía: "
            "si a los 35 días no se cumplen las métricas acordadas, Gmarketing devuelve el valor de la implementación.")

PAGINAS3 = []
for c in CASOS:
    PAGINAS3.append({
        "slug": f"/casos/{c['slug']}/", "hl": c["cliente"], "crumb": c["cliente"],
        "crumbs": [("Casos de éxito", "/casos/")], "kind": "article",
        "title": f"Caso {c['cliente']} con Kommo CRM | Gmarketing",
        "desc": f"{c['cliente']} con Kommo CRM y Gmarketing: {c['dato']}. El problema que tenía, el resultado y el video del testimonio.",
        "h1": f"Caso de éxito: {c['cliente']} con Kommo CRM",
        "lead": f"Antes de Kommo, en {c['cliente']} {c['antes']} Después de la implementación con Gmarketing, {c['despues']}",
        "pend_top": [DATOS_CASO],
        "sections": [
            {"q": f"¿Qué problema tenía {c['cliente']}?",
             "a": f"Antes de implementar Kommo CRM con Gmarketing, en {c['cliente']} {c['antes']}"},
            {"q": f"¿Qué resultado obtuvo {c['cliente']} con Kommo?",
             "a": f"Después de la implementación, {c['despues']}",
             "more": video(c)},
            {"q": "¿Qué incluye una implementación como esta?", "faq": False,
             "a": KOMMO10X,
             "more": '<p>Ver <a href="/kommo10x/">Kommo10X</a> y la <a href="/garantia/">garantía</a>.</p>'},
        ],
        "related": [("/casos/", "Todos los casos de éxito"), ("/kommo-crm/", "Implementación de Kommo CRM"),
                    ("/partner-kommo-colombia/", "Partner de Kommo en Colombia")],
    })

_tabla = "".join(f'<tr><td><a href="/casos/{c["slug"]}/">{c["cliente"]}</a></td><td>{c["antes"][0].upper() + c["antes"][1:]}</td>'
                 f'<td>{c["despues"][0].upper() + c["despues"][1:]}</td></tr>' for c in CASOS)
PAGINAS3.insert(0, {
    "slug": "/casos/", "hl": "Casos de éxito", "crumb": "Casos de éxito", "kind": "page",
    "title": "Casos de éxito con Kommo CRM | Gmarketing, Gold Partner de Kommo",
    "desc": "Seis empresas que implementaron Kommo CRM con Gmarketing: el problema que tenían, el resultado y el video de cada testimonio.",
    "h1": "Casos de éxito con Kommo CRM",
    "lead": "Gmarketing ha acompañado a más de 530 empresas desde 2014, y 265 implementaron Kommo con el equipo. Estos son seis casos con su problema, su resultado y el video del testimonio.",
    "pend_top": ["Carlos: publicar solo los casos con autorización escrita del cliente (tarea «Conseguir autorización escrita…»)."],
    "sections": [
        {"q": "¿Qué resultados han logrado las empresas con Kommo y Gmarketing?", "faq": False,
         "a": "Seis clientes con testimonio en video: Pink Rose, Tryp by Wyndham Zahir, Move Training, Inversiones Transmundo, Impacto Solar y un proceso de gestión documental. La tabla resume el antes y el después de cada uno; cada nombre lleva a su caso completo.",
         "more": f'<div class="tbl"><table><tr><th>Cliente</th><th>Antes</th><th>Después</th></tr>{_tabla}</table></div>'},
    ],
    "related": [("/kommo-crm/", "Implementación de Kommo CRM"), ("/partner-kommo-colombia/", "Partner de Kommo en Colombia"),
                ("/quienes-somos/", "Quiénes somos")],
})
