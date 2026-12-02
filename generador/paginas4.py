"""Landings por sector (fase 4), borradores. Describen qué hace Kommo en el proceso de venta de cada
sector con funciones documentadas en el banco de preguntas de Carlos (con sus fuentes). No afirman
problemas ni cifras del sector: el caso propio de cada sector va en recuadro amarillo para Carlos.
Los sectores salen del home: turismo, educación, bienes raíces y concesionarios (clínicas está en paginas2.py).
"""
from paginas2 import SRC, K_RR, K_AUTO, K_CAMPOS, K_ADS, K_ADS_USO, K_CAPI, K_BROAD, K_BROAD_OK, K_TPL_SEND, K_SB, K_AGENTE, M_FLOWS, M_FEP, M_CATEG, M_OPTIN, K_WA_OV, K_PLANES, GM_SOL

CASO_SECTOR = "Carlos: un caso de cliente de este sector con autorización escrita (sector, ciudad, número de asesores, qué se configuró y una cifra medida)."


def sector(slug, nombre, hl, title, desc, lead, secciones, related):
    return {"slug": slug, "hl": hl, "crumb": f"Kommo para {nombre}", "kind": "service",
            "title": title, "desc": desc, "h1": f"Kommo CRM para {nombre}", "lead": lead,
            "pend_top": [CASO_SECTOR],
            "service": {"name": f"Implementación de Kommo CRM para {nombre}", "type": "Implementación de CRM",
                        "desc": f"Kommo CRM con WhatsApp API para {nombre}: leads por canal, asignación a asesores, seguimiento automático y reportes."},
            "sections": secciones, "related": related}


PAGINAS4 = [
sector("/kommo-para-turismo/", "turismo y hoteles", "turismo",
  "Kommo CRM para hoteles y turismo: reservas por WhatsApp",
  "Kommo para hoteles y agencias de turismo: cotizaciones por WhatsApp en una bandeja, respuestas automáticas y seguimiento hasta la reserva.",
  "Kommo reúne en una bandeja las solicitudes de cotización que llegan por WhatsApp, Instagram y Facebook, responde las preguntas frecuentes con un bot o un agente de IA y mueve cada solicitud por etapas hasta la reserva. Tryp by Wyndham Zahir automatizó así el 80% de sus consultas frecuentes.",
  [
   {"q": "¿Qué hace Kommo en un hotel o una agencia de turismo?",
    "a": "Kommo convierte cada solicitud de cotización en un lead con su canal de origen, lo asigna a un asesor por turnos o por horario y lo mueve por etapas: cotización enviada, seguimiento, reserva confirmada. La dirección ve en un tablero cuántas solicitudes llegan, cuántas se cotizan y cuántas reservan.",
    "more": SRC(K_WA_OV, K_RR)},
   {"q": "¿Se pueden automatizar las preguntas frecuentes de los huéspedes?",
    "a": "Sí. Un Salesbot o un agente de IA responde las preguntas repetidas, como horarios, servicios o políticas, y pasa la conversación a un asesor cuando el cliente pide cotizar. Tryp by Wyndham Zahir automatizó el 80% de sus consultas frecuentes y aumentó las reservas directas.",
    "more": '<p>Ver el <a href="/casos/tryp-zahir/">caso de Tryp by Wyndham Zahir</a>.</p>' + SRC(K_SB, K_AGENTE)},
   {"q": "¿Cómo se hace seguimiento a una cotización sin respuesta?",
    "a": "Kommo programa una secuencia: un recordatorio al día siguiente, otro a los tres días y uno final a la semana. Si la ventana de 24 horas se cerró, el mensaje sale como plantilla aprobada por Meta. Quien no responde pasa a una etapa de reactivación para una oferta posterior.",
    "more": SRC(K_SB, K_TPL_SEND)},
   {"q": "¿Cómo saber qué anuncio trajo cada reserva?",
    "a": "Cuando el cliente escribe desde un anuncio Click-to-WhatsApp, Meta envía los datos del anuncio y Kommo los guarda en el lead. Con Tracking GM, la reserva confirmada vuelve a Meta como conversión, y la campaña se optimiza hacia personas que reservan y no solo hacia quienes escriben.",
    "more": '<p>Ver <a href="/tracking-whatsapp/">tracking de ventas por WhatsApp</a>.</p>' + SRC(K_ADS, K_CAPI)},
  ],
  [("/casos/tryp-zahir/", "Caso Tryp by Wyndham Zahir"), ("/tracking-whatsapp/", "Tracking de ventas por WhatsApp"), ("/salesbot-kommo/", "Salesbot de Kommo")]),

sector("/kommo-para-educacion/", "educación", "educación",
  "Kommo CRM para educación: matrículas por WhatsApp",
  "Kommo para colegios, universidades y academias: cada interesado de WhatsApp entra como lead y recibe seguimiento automático hasta la matrícula.",
  "Kommo registra a cada interesado que pregunta por un programa por WhatsApp, Instagram, Facebook o el formulario web, lo asigna a un asesor y lo acompaña con mensajes automáticos hasta la inscripción. La dirección ve cuántos interesados llegan por programa y por canal, y cuántos se matriculan.",
  [
   {"q": "¿Qué hace Kommo en un proceso de matrículas?",
    "a": "Kommo convierte cada consulta en un lead con el programa de interés y el canal de origen, y lo mueve por etapas como información enviada, entrevista o visita, documentos y matrícula. Cada asesor ve sus leads y tareas; la dirección mide la conversión por programa y por asesor.",
    "more": SRC(K_WA_OV, K_CAMPOS)},
   {"q": "¿Cómo se agendan entrevistas o visitas al campus?",
    "a": "Con WhatsApp Flows el interesado elige fecha y hora dentro del chat, sin ir a otra página, y los datos llegan a los campos del lead en Kommo. Una plantilla de utilidad le recuerda la cita 24 horas y 2 horas antes, con botones para confirmar o reprogramar.",
    "more": SRC(M_FLOWS, K_AUTO, M_CATEG)},
   {"q": "¿Cómo se reparten los interesados entre asesores?",
    "a": "Kommo asigna los leads por turnos, por programa, por horario o según las respuestas del interesado a un bot. Un agente de IA puede responder primero las preguntas generales, como costos, horarios o modalidad, y pasar al asesor a quien ya está listo para inscribirse.",
    "more": SRC(K_RR, K_AGENTE)},
   {"q": "¿Se puede escribir a quienes no se inscribieron?",
    "a": "Sí, con difusiones segmentadas por etapa o programa, solo a quienes aceptaron recibir mensajes y con plantillas aprobadas por Meta. Conviene empezar con grupos pequeños y medir respuestas y bloqueos antes de escalar. Las difusiones están disponibles desde el plan Avanzado de Kommo.",
    "more": SRC(K_BROAD, K_BROAD_OK, M_OPTIN)},
  ],
  [("/salesbot-kommo/", "Salesbot de Kommo"), ("/agente-ia-whatsapp/", "Agente de IA para WhatsApp"), ("/kommo-crm/", "Implementación de Kommo CRM")]),

sector("/kommo-para-inmobiliarias/", "inmobiliarias", "inmobiliarias",
  "Kommo CRM para inmobiliarias: leads y visitas por WhatsApp",
  "Kommo para inmobiliarias: leads de anuncios, formularios y WhatsApp en una bandeja, asignados por proyecto o zona, con agenda de visitas y seguimiento.",
  "Kommo reúne los leads que llegan por anuncios de Facebook e Instagram, formularios web y WhatsApp, los asigna al asesor del proyecto o la zona, agenda la visita y hace seguimiento hasta el cierre. La dirección ve qué campaña trae los compradores y cuánto tarda cada asesor en responder.",
  [
   {"q": "¿Qué hace Kommo en una inmobiliaria?",
    "a": "Kommo convierte cada contacto en un lead con el inmueble o proyecto de interés y el canal de origen, y lo mueve por etapas como contacto, visita agendada, visita realizada, oferta y cierre. Los asesores trabajan desde el computador o la app móvil, y el historial queda en la empresa.",
    "more": SRC(K_WA_OV, K_CAMPOS)},
   {"q": "¿Cómo se asignan los leads por proyecto o zona?",
    "a": "Un bot pregunta primero qué proyecto, zona o presupuesto busca el cliente, y una regla de Kommo asigna el lead al asesor que corresponde, por turnos dentro de ese grupo. Así ningún lead espera y cada asesor recibe solo los proyectos que maneja.",
    "more": SRC(K_RR, K_SB)},
   {"q": "¿Cómo se agendan y confirman las visitas?",
    "a": "La fecha de la visita se guarda en un campo del lead y una plantilla de utilidad la recuerda 24 horas y 2 horas antes, con botones para confirmar o reprogramar. Según la respuesta, Kommo mueve el lead de etapa o avisa al asesor.",
    "more": SRC(K_AUTO, K_CAMPOS, M_CATEG)},
   {"q": "¿Cómo saber qué campaña trae compradores?",
    "a": "Kommo guarda el anuncio de origen de cada lead que escribe desde un anuncio Click-to-WhatsApp. Con Tracking GM, las etapas de visita y cierre vuelven a Meta como conversiones, y se ve el costo por visita y por venta de cada campaña, no solo el costo por conversación.",
    "more": '<p>Ver <a href="/tracking-whatsapp/">tracking de ventas por WhatsApp</a>.</p>' + SRC(K_ADS_USO, K_CAPI)},
  ],
  [("/tracking-whatsapp/", "Tracking de ventas por WhatsApp"), ("/whatsapp-multiagente/", "WhatsApp multiagente"), ("/kommo-crm/", "Implementación de Kommo CRM")]),

sector("/kommo-para-concesionarios/", "concesionarios", "concesionarios",
  "Kommo CRM para concesionarios: pruebas de manejo y ventas",
  "Kommo para concesionarios: leads por WhatsApp y anuncios asignados al asesor, pruebas de manejo agendadas en el chat y seguimiento hasta la venta del vehículo.",
  "Kommo reúne las consultas por WhatsApp, anuncios y formularios, las asigna al asesor según la marca o la sede, agenda la prueba de manejo dentro del chat y hace seguimiento hasta la venta. La dirección ve los leads por modelo, por campaña y por asesor en un tablero.",
  [
   {"q": "¿Qué hace Kommo en un concesionario?",
    "a": "Kommo convierte cada consulta en un lead con el modelo de interés, la sede y el canal de origen, y lo mueve por etapas como cotización, prueba de manejo, financiación y entrega. Cada asesor ve sus leads y tareas; la gerencia ve conversión y tiempos de respuesta por asesor.",
    "more": SRC(K_WA_OV, K_CAMPOS)},
   {"q": "¿Cómo se agenda una prueba de manejo?",
    "a": "Con WhatsApp Flows el cliente elige sede, fecha y hora dentro del chat, y los datos llegan al lead en Kommo. Una plantilla de utilidad le recuerda la cita 24 horas y 2 horas antes, con botones para confirmar o reprogramar.",
    "more": SRC(M_FLOWS, K_AUTO, M_CATEG)},
   {"q": "¿Cómo se atiende a quien escribe fuera del horario?",
    "a": "Un agente de IA responde en segundos las 24 horas: precios publicados, disponibilidad general, sedes y horarios, y deja el lead con un resumen para que el asesor lo retome al abrir. El cierre y la negociación siguen a cargo del asesor.",
    "more": '<p>Ver <a href="/agente-ia-whatsapp/">agente de IA para WhatsApp</a>.</p>' + SRC(K_AGENTE, GM_SOL)},
   {"q": "¿Cuánto cuesta escribirles a los leads de anuncios?",
    "a": "Cuando el cliente escribe desde un anuncio Click-to-WhatsApp y el concesionario responde dentro de las primeras 24 horas, se abre una ventana de hasta 7 días en la que Meta no cobra los mensajes. Por eso conviene responder rápido y hacer el seguimiento dentro de esa ventana.",
    "more": '<p>Ver <a href="/blog/precios-whatsapp-api-2026/">precios de WhatsApp Business API</a>.</p>' + SRC(M_FEP)},
  ],
  [("/agente-ia-whatsapp/", "Agente de IA para WhatsApp"), ("/blog/precios-whatsapp-api-2026/", "Precios de WhatsApp API 2026"), ("/kommo-crm/", "Implementación de Kommo CRM")]),
]
