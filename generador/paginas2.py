"""Borradores de prioridad 2 y 3 (pestaña 'Google orgánico (SEO)' del estudio) y /quienes-somos/.

Fuente principal: banco de 80 preguntas de Carlos (Google Doc «FAQ 2027 crmformeta.com»,
actualizado el 30-nov-2026) y la ficha oficial de Gmarketing. Cada respuesta cita la fuente
que Carlos puso en el banco. Lo que el banco no cubre va en 'pend'.
"""
from paginas import LICENCIAS_TABLA, CALC_ASESORES, COMBOS_TABLA, PAISES


def SRC(*items):
    links = ", ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in items)
    return f'<p class="gm-src">Fuentes: {links}.</p>'


# Fuentes del banco de Carlos
K_CAPI = ("Kommo · API de Conversiones de Meta", "https://support.kommo.com/docs/meta-conversions-api-capi-overview")
K_UTM = ("Kommo · Seguir campañas de WhatsApp con UTM", "https://support.kommo.com/docs/track-whatsapp-ad-campaigns-with-utms")
K_ADS = ("Kommo · Seguimiento de anuncios de Meta", "https://support.kommo.com/docs/meta-ads-tracking-overview")
K_ADS_USO = ("Kommo · Usar los datos del anuncio de Meta", "https://support.kommo.com/docs/meta-ads-tracking-usage")
K_SB = ("Kommo · Salesbot", "https://support.kommo.com/docs/salesbot-overview")
K_RR = ("Kommo · Round Robin en Salesbot", "https://support.kommo.com/docs/round-robin-in-salesbot-overview")
K_TPL_SEND = ("Kommo · Enviar plantillas con WhatsApp Business", "https://support.kommo.com/docs/send-templates-with-whatsapp-business")
K_TAREAS = ("Kommo · Tareas y calendario", "https://support.kommo.com/docs/tasks-calendar-overview")
K_AUTO = ("Kommo · Automatizar acciones del embudo", "https://support.kommo.com/docs/automate-pipeline-actions")
K_CAMPOS = ("Kommo · Campos personalizados", "https://support.kommo.com/docs/customize-fields-in-lead-profiles")
K_API = ("Kommo · Documentación para desarrolladores", "https://developers.kommo.com/")
K_WH = ("Kommo · Webhooks", "https://support.kommo.com/docs/manage-webhooks-in-kommo")
N8N_WA = ("n8n · Nodo WhatsApp Business Cloud", "https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.whatsapp/")
K_AGENTE = ("Kommo · Agente de IA de Kommo", "https://support.kommo.com/docs/kommo-ai-agent")
K_IA_LIM = ("Kommo · Límites y créditos de Kommo IA", "https://support.kommo.com/docs/ai-agent-packages")
K_IA = ("Kommo · Kommo IA", "https://support.kommo.com/docs/kommo-ai-overview")
K_PRECIOS = ("Kommo · Precios y comparación de planes", "https://www.kommo.com/es/precios/comparar-planes/")
K_PRECIOS_SEP = ("Kommo · Actualización de precios de septiembre de 2026", "https://www.kommo.com/es/blog/actualizacion-precios-kommo/")
K_PLANES = ("Kommo · Comparar planes", "https://support.kommo.com/docs/kommo-subscription-plans-overview")
K_BILLING = ("Kommo · Planes y facturación", "https://support.kommo.com/docs/billing-overview")
K_PRO_TEST = ("Kommo · Probar funciones del plan Pro", "https://support.kommo.com/docs/pro-test")
K_WA_PRICING = ("Kommo · Reglas de precios de WhatsApp Business", "https://support.kommo.com/docs/whatsapp-business-pricing-rules")
K_LIMITES = ("Kommo · Límites de los planes", "https://support.kommo.com/docs/plans-limits")
K_WA_OV = ("Kommo · WhatsApp Business: visión general", "https://support.kommo.com/docs/whatsapp-business-overview")
K_WA_CON = ("Kommo · Conectar WhatsApp Business a Kommo", "https://support.kommo.com/docs/connect-whatsapp-business-to-kommo")
K_COEX = ("Kommo · Conectar WhatsApp Business app (coexistencia)", "https://support.kommo.com/docs/whatsapp-business-app-connect")
K_MIGRAR = ("Kommo · Migrar tus números a WhatsApp Business", "https://support.kommo.com/docs/migrate-your-numbers-to-whatsapp-business")
K_BROAD = ("Kommo · Difusiones", "https://support.kommo.com/docs/broadcasting-overview")
K_BROAD_OK = ("Kommo · Difusiones que cumplen las reglas de WhatsApp", "https://support.kommo.com/docs/ensure-your-broadcasts-comply-with-whatsapp-guidelines")
K_HEALTH = ("Kommo · Salud de la cuenta de WhatsApp", "https://support.kommo.com/docs/whatsapp-health-overview")
K_DUP = ("Kommo · Control de duplicados", "https://support.kommo.com/docs/set-up-duplicate-control")
K_DUP_MERGE = ("Kommo · Fusionar duplicados", "https://support.kommo.com/docs/find-and-merge-duplicates")
K_PERFIL = ("Kommo · Perfil de partner de Gmarketing", "https://www.kommo.com/es/socios/encontrar-socio/gmarketing-s-a-s-gmarketing-usa-llc/")
M_ABOUT = ("Meta · Sobre WhatsApp Business Platform", "https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform")
M_START = ("Meta · Primeros pasos", "https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started")
M_BSP = ("Meta · Proveedores de soluciones", "https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/get-started-for-tech-providers")
M_COEX = ("Meta · Coexistencia con WhatsApp Business app", "https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users")
M_PRICING = ("Meta · Precios de WhatsApp Business Platform", "https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing")
M_FEP = ("Meta · Ventana gratuita de anuncios Click-to-WhatsApp", "https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing#free-entry-point-window-fep")
M_NONTPL = ("Meta · Precios de servicio, utilidad y Meta Business Agent", "https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages/")
M_LIMITS = ("Meta · Límites de mensajería", "https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits")
M_LIMITS_PORT = ("Meta · Límites por portafolio", "https://developers.facebook.com/documentation/business-messaging/whatsapp/upcoming-messaging-limits-changes/")
M_PHONES = ("Meta · Números de teléfono comerciales", "https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/phone-numbers")
M_OPTIN = ("Meta · Consentimiento (opt-in)", "https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in")
M_CATEG = ("Meta · Categorización de plantillas", "https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization")
M_FLOWS = ("Meta · WhatsApp Flows", "https://developers.facebook.com/documentation/business-messaging/whatsapp/flows")
M_BSUID = ("Meta · Usernames y BSUID", "https://developers.facebook.com/documentation/business-messaging/whatsapp/business-scoped-user-ids")
M_24H = ("Meta · Ventana de atención de 24 horas", "https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/send-messages#customer-service-windows")
M_TERMS = ("Meta Terms for WhatsApp Business Platform", "https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform")
M_AIPROV = ("Meta · Proveedores de IA", "https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers")
M_MBA = ("Meta · Meta Business Agent", "https://developers.facebook.com/documentation/meta-business-agent/overview")
WA_FAQ_MBA = ("WhatsApp · Preguntas sobre Meta Business Agent", "https://faq.whatsapp.com/2112106596314330")
WA_POLICY = ("WhatsApp · Política de mensajería comercial", "https://whatsappbusiness.com/policy/")
GM_SOL = ("Gmarketing · Soluciones agénticas", "https://crmformeta.com/soluciones_agenticas/")

TRACKING_OFFER = [("Tracking GM mensual", "100", "Pago mes a mes."), ("Tracking GM semestral", "450", "Pago anticipado por 6 meses."), ("Tracking GM anual", "600", "Pago anticipado por 12 meses.")]

PAGINAS2 = [
# ------------------------------------------------------------------ 9
{
 "slug": "/tracking-whatsapp/", "hl": "anuncio", "crumb": "Tracking de ventas por WhatsApp", "kind": "service",
 "title": "Tracking de WhatsApp: qué anuncio generó cada venta | Tracking GM",
 "desc": "Tracking GM une el anuncio de Meta, el lead en Kommo y la venta cerrada, y devuelve la venta a Meta por la API de Conversiones. USD 100 al mes.",
 "h1": "Tracking de WhatsApp: qué anuncio generó cada venta",
 "lead": "Tracking GM es el servicio de Gmarketing que conecta cada venta cerrada en Kommo con el anuncio de Facebook o Instagram que trajo al cliente por WhatsApp. Envía las etapas y las ventas a Meta por la API de Conversiones y cuesta USD 100 al mes.",
 "service": {"name": "Tracking GM: atribución de ventas de WhatsApp en Kommo", "type": "Medición de conversiones",
             "desc": "Registro del anuncio de origen de cada lead de WhatsApp en Kommo y envío de etapas y ventas a Meta por la API de Conversiones.",
             "offers": TRACKING_OFFER},
 "sections": [
  {"q": "¿Cómo saber qué anuncio generó una venta por WhatsApp?",
   "a": "Hay que unir tres piezas: los datos del anuncio que llegan con el primer mensaje, el lead en el CRM con su etapa y valor de venta, y un envío de vuelta a Meta cuando se cierra la venta. Con esa conexión ves el costo por venta real de cada campaña y no solo el costo por conversación.",
   "more": SRC(K_CAPI, K_UTM)},
  {"q": "¿Kommo muestra de qué anuncio llegó un lead de WhatsApp?",
   "a": "Sí. Cuando un cliente escribe desde un anuncio Click-to-WhatsApp, Meta envía datos de referencia del anuncio y Kommo los registra en el lead. Para ver campaña, conjunto, anuncio, UTM y venta final en un solo reporte se necesita una solución de seguimiento como Tracking GM.",
   "more": SRC(K_ADS, K_ADS_USO)},
  {"q": "¿Qué hace Tracking GM y cuánto cuesta?", "id": "precio",
   "a": "Tracking GM guarda en Kommo el anuncio de origen de cada lead y envía a Meta las etapas y ventas por la API de Conversiones. Meta usa esos datos para buscar personas parecidas a tus compradores. Cuesta USD 100 al mes, USD 450 por 6 meses o USD 600 por 12 meses.",
   "more": "<h3>Combos con N8X y KommoPower GM</h3>" + COMBOS_TABLA + SRC(GM_SOL)},
  {"q": "¿Qué son los anuncios Click-to-WhatsApp?",
   "a": "Son anuncios de Facebook e Instagram que, al tocarlos, abren un chat de WhatsApp con la empresa. Generan conversaciones con intención de compra y abren una ventana de hasta 7 días en la que Meta no cobra los mensajes. Conectados a Kommo, cada chat entra como lead con el dato del anuncio.",
   "more": SRC(K_ADS, M_FEP)},
 ],
 "related": [("/conversiones-offline-kommo/", "Conversiones offline con Kommo"), ("/agente-ia-whatsapp/", "Agente de IA para WhatsApp"), ("/kommo-crm/", "Implementación de Kommo CRM")],
},
# ------------------------------------------------------------------ 10
{
 "slug": "/salesbot-kommo/", "hl": "Salesbot", "crumb": "Salesbot de Kommo", "kind": "article",
 "title": "Salesbot de Kommo: qué es, qué automatiza y cómo usarlo",
 "desc": "Salesbot es el constructor de bots sin código de Kommo: califica leads, envía plantillas de WhatsApp, reparte chats y agenda recordatorios. Desde Avanzado.",
 "h1": "Salesbot de Kommo: qué es y qué automatiza",
 "lead": "Salesbot es el constructor de bots sin código de Kommo. Responde preguntas frecuentes, califica leads con botones, envía plantillas de WhatsApp, mueve leads de etapa, crea tareas y asigna responsables. Está disponible desde el plan Avanzado, que cuesta USD 30 por usuario al mes.",
 "sections": [
  {"q": "¿Qué es Salesbot en Kommo?",
   "a": "Salesbot es el constructor de bots sin código de Kommo. Crea flujos que responden preguntas frecuentes, califican con botones, envían plantillas, mueven leads de etapa, crean tareas, asignan responsables y llaman a otros sistemas por webhook. Está disponible desde el plan Avanzado y automatiza el primer contacto y los seguimientos.",
   "more": SRC(K_SB)},
  {"q": "¿Cómo reparte Salesbot los leads entre vendedores?",
   "a": "Kommo asigna leads por turnos (round robin), por carga de trabajo, por origen, por horario o según las respuestas del cliente al bot. Lo recomendable es que un bot o agente de IA califique primero y una regla asigne al vendedor adecuado. Así ningún lead espera y cada vendedor recibe oportunidades de su especialidad.",
   "more": SRC(K_RR, K_SB)},
  {"q": "¿Cómo usar plantillas de WhatsApp dentro de un Salesbot?",
   "a": "En el Salesbot se agrega el paso de enviar mensaje, se elige la plantilla aprobada y se mapean sus variables con campos del lead: nombre, fecha, producto. Con condiciones, si el cliente toca un botón el bot lo mueve de etapa y, si no responde, programa otro seguimiento.",
   "more": SRC(K_SB, K_TPL_SEND)},
  {"q": "¿Cómo hacer seguimiento a los leads que no responden?",
   "a": "Se configura una secuencia: un recordatorio al día siguiente, otro a los tres días con información útil y uno final a la semana. Si la ventana de 24 horas se cerró, se usan plantillas aprobadas. Quien no responde pasa a una etapa de reactivación para escribirle más adelante con otra oferta.",
   "more": SRC(K_SB, K_TAREAS, K_TPL_SEND)},
  {"q": "¿Cómo automatizar recordatorios de citas por WhatsApp?",
   "a": "La fecha de la cita se guarda en un campo del lead, se crea una plantilla de utilidad con fecha y hora y un disparador del embudo la envía 24 horas y 2 horas antes. Los botones permiten confirmar o reprogramar, y una regla mueve el lead o avisa al asesor según la respuesta.",
   "more": SRC(K_AUTO, K_CAMPOS, M_CATEG)},
 ],
 "related": [("/kommo-precios/", "Precios de Kommo CRM"), ("/whatsapp-api-kommo/", "WhatsApp API en Kommo"), ("/agente-ia-vs-chatbot/", "Agente de IA vs chatbot")],
},
# ------------------------------------------------------------------ 11
{
 "slug": "/n8n-whatsapp-kommo/", "hl": "n8n", "crumb": "n8n con WhatsApp y Kommo", "kind": "article",
 "title": "n8n con WhatsApp y Kommo: qué se puede automatizar",
 "desc": "Cómo se conecta n8n a Kommo por API y webhooks y a WhatsApp por la Cloud API: agentes de IA, formularios web y envío de ventas a Meta.",
 "h1": "Cómo conectar n8n con WhatsApp y Kommo",
 "lead": "n8n es una plataforma de automatización que se conecta a Kommo por su API y sus webhooks, y a WhatsApp por la Cloud API o por el propio CRM. Gmarketing la usa para construir agentes de IA, unir formularios con Kommo y enviar ventas a Meta con el servicio N8X.",
 "sections": [
  {"q": "¿Cómo se conecta n8n con WhatsApp y Kommo?",
   "a": "n8n se conecta a Kommo por su API REST y sus webhooks, y a WhatsApp por la Cloud API o a través del CRM. Con esa conexión un agente de IA lee la conversación, consulta inventario o agenda, responde y actualiza el lead. También une formularios web con Kommo y envía ventas a Meta.",
   "more": SRC(K_API, K_WH, N8N_WA)},
  {"q": "¿Kommo tiene API y webhooks?",
   "a": "Sí. La API REST de Kommo crea y actualiza leads, contactos, tareas y campos desde otros sistemas, y los webhooks avisan a otras herramientas cuando algo cambia en el CRM. Con ellos Kommo se conecta a n8n, formularios, un ERP, la API de Conversiones de Meta o agentes de IA externos. Webhooks y widgets van desde Avanzado.",
   "more": SRC(K_API, K_WH)},
  {"q": "¿Qué cambia con los usernames de WhatsApp y el BSUID?",
   "a": "En 2026 WhatsApp lanzó los nombres de usuario: una persona puede escribir sin mostrar su número. En ese caso la empresa recibe un BSUID, un identificador único por usuario dentro del portafolio. Las integraciones propias en n8n o por webhook deben guardar ese ID además del teléfono.",
   "more": SRC(M_BSUID)},
  {"q": "¿Cuánto cuesta un agente en n8n con Gmarketing?",
   "a": "N8X, el servicio de Gmarketing sobre n8n, cuesta USD 200 al mes, USD 900 por 6 meses o USD 1.200 por 12 meses, con 2 horas de soporte al mes. El consumo de IA lo paga el cliente según su uso, y Meta cobra cada respuesta del agente como mensaje de servicio.",
   "more": '<p>Ver <a href="/agente-ia-whatsapp/">N8X, agente de IA para WhatsApp</a>.</p>' + SRC(GM_SOL, M_NONTPL)},
 ],
 "related": [("/agente-ia-whatsapp/", "Agente de IA para WhatsApp"), ("/agente-ia-vs-chatbot/", "Agente de IA vs chatbot"), ("/conversiones-offline-kommo/", "Conversiones offline con Kommo")],
},
# ------------------------------------------------------------------ 12
{
 "slug": "/agente-ia-vs-chatbot/", "hl": "chatbot", "crumb": "Agente de IA vs chatbot", "kind": "article",
 "title": "Agente de IA vs chatbot en WhatsApp: diferencias y costos",
 "desc": "Un chatbot sigue un árbol fijo de opciones; un agente de IA entiende, decide la siguiente pregunta y actúa en el CRM. Diferencias y costos.",
 "h1": "Agente de IA vs chatbot en WhatsApp",
 "lead": "Un chatbot sigue un árbol fijo de opciones. Un agente de IA entiende lo que el cliente escribe, decide la siguiente pregunta, califica, agenda y actualiza el lead en el CRM. El agente atiende el primer contacto y los seguimientos; el vendedor cierra.",
 "sections": [
  {"q": "¿Qué diferencia hay entre un chatbot y un agente de IA?",
   "a": "Un chatbot sigue un árbol de opciones fijo y solo entiende los botones o palabras que tiene programados. Un agente de IA entiende el texto libre del cliente, usa la información del negocio para responder, decide la siguiente pregunta y actúa en el CRM: califica, agenda, mueve la etapa y avisa al asesor.",
   "more": SRC(K_SB, K_AGENTE),
   "pend": ["Carlos: agregar dos ejemplos de conversación reales (sin datos del cliente) chatbot vs agente."]},
  {"q": "¿Un agente de IA puede reemplazar a los vendedores?",
   "a": "No. Un agente de IA responde en segundos las 24 horas, resuelve preguntas frecuentes, califica, agenda y deja el lead con un resumen listo para el vendedor. El cierre, la negociación y los casos complejos siguen en manos de personas. La IA atiende el primer contacto y los vendedores, los leads calificados.",
   "more": SRC(K_AGENTE, GM_SOL)},
  {"q": "¿Cuántos agentes de IA permite Kommo?",
   "a": "El plan Avanzado de Kommo permite hasta 3 agentes de IA activos y el Pro hasta 50. Cada agente responde con la base de conocimiento del negocio y consume créditos de IA del plan. Para flujos que consultan inventario, agenda u otros sistemas, se conecta un agente externo construido en n8n.",
   "more": SRC(K_AGENTE, K_IA_LIM)},
  {"q": "¿Cuánto cuesta un agente de IA en WhatsApp?",
   "a": "Hay tres costos: el mensaje que cobra Meta, los tokens del modelo de IA y la implementación o el mantenimiento. Meta Business Agent cobra unos 4 a 5 centavos de dólar por mensaje. Con un agente propio, Meta cobra el mensaje como servicio y los tokens se pagan al proveedor de IA. N8X cuesta desde USD 200 al mes.",
   "more": SRC(M_NONTPL, K_AGENTE, GM_SOL)},
 ],
 "related": [("/agente-ia-whatsapp/", "Agente de IA para WhatsApp"), ("/blog/meta-business-agent/", "Meta Business Agent vs agente propio"), ("/salesbot-kommo/", "Salesbot de Kommo")],
},
# ------------------------------------------------------------------ 13
{
 "slug": "/whatsapp-app-vs-api/", "hl": "API", "crumb": "WhatsApp Business app vs API", "kind": "article",
 "title": "WhatsApp Business app vs API: diferencias, costos y cuándo cambiar",
 "desc": "La app de WhatsApp Business es gratis y para una persona; la API es para equipos, CRM y automatización y Meta la cobra por mensaje. Diferencias y requisitos.",
 "h1": "WhatsApp Business app vs API: cuál necesita tu empresa",
 "lead": "La app de WhatsApp Business es gratis y sirve para que una persona atienda desde su celular. La API es para equipos: conecta el número a un CRM como Kommo, reparte chats, automatiza y mide. Meta cobra la API por mensaje entregado, y el número actual se puede conectar sin darlo de baja.",
 "sections": [
  {"q": "¿Qué diferencia hay entre WhatsApp Business app y la API?",
   "a": "La app es gratis y está pensada para que una persona atienda desde su celular, con un teléfono y hasta 4 dispositivos vinculados. La API conecta el número a un CRM: muchos vendedores atienden el mismo número, se envían plantillas a clientes con consentimiento, se conectan bots y se miden tiempos. Meta la cobra por mensaje entregado.",
   "more": SRC(M_ABOUT, K_WA_OV, ("WhatsApp · Dispositivos vinculados", "https://faq.whatsapp.com/647349420360876"))},
  {"q": "¿Puedo usar mi número actual de WhatsApp en la API?",
   "a": "Sí, por dos caminos: conectar el número de WhatsApp Business app por coexistencia, que mantiene la app activa y puede sincronizar el historial, o migrarlo por completo a la API. Si el número está en WhatsApp personal, primero hay que pasarlo a WhatsApp Business o liberarlo.",
   "more": SRC(M_COEX, K_MIGRAR)},
  {"q": "¿Puedo usar la app y Kommo al mismo tiempo?",
   "a": "Sí, con coexistencia. Los mensajes enviados desde la app siguen siendo gratis y los que salen por la API se cobran según las tarifas de Meta. Los dispositivos vinculados adicionales se desconectan, hay que abrir la app en el celular principal al menos cada 13 días y el número envía más despacio por la API.",
   "more": SRC(K_COEX, M_COEX)},
  {"q": "¿Qué necesito para tener la API oficial?",
   "a": "Se necesita un portafolio comercial de Meta, un número que reciba un SMS o una llamada de verificación, un nombre visible que corresponda a la marca y un método de pago para los mensajes. Con Kommo, la conexión se hace desde la integración de WhatsApp del CRM, sin contratar otro proveedor.",
   "more": SRC(M_START, M_BSP, K_WA_CON)},
 ],
 "related": [("/whatsapp-api-kommo/", "WhatsApp API en Kommo"), ("/whatsapp-multiagente/", "WhatsApp multiagente"), ("/blog/precios-whatsapp-api-2026/", "Precios de WhatsApp API 2026")],
},
# ------------------------------------------------------------------ 14
{
 "slug": "/kommo-precios/", "hl": "Kommo", "crumb": "Precios de Kommo CRM", "kind": "article",
 "title": "Precios de Kommo CRM: planes, créditos de IA y meses mínimos",
 "desc": "Kommo cuesta USD 20 (Básico), 30 (Avanzado) y 45 (Pro) por usuario al mes en Latinoamérica, con compra mínima de 6 meses. Qué incluye cada plan.",
 "h1": "Precios de Kommo CRM: cuánto cuesta cada plan",
 "lead": "En la página de Kommo para Latinoamérica, los planes cuestan USD 20 (Básico), USD 30 (Avanzado) y USD 45 (Pro) por usuario al mes, con compra mínima de 6 meses. El plan Empresarial se cotiza. Los mensajes de WhatsApp se pagan aparte a Meta.",
 "sections": [
  {"q": "¿Cuánto cuesta Kommo CRM?", "id": "planes",
   "a": "En la página de Kommo para Latinoamérica, a noviembre de 2026, los planes cuestan USD 20 (Básico), USD 30 (Avanzado) y USD 45 (Pro) por usuario al mes; el Empresarial se cotiza. En la versión en inglés, Básico y Avanzado aparecen a USD 25 y 35, porque desde septiembre de 2026 el precio depende del país de facturación.",
   "more": LICENCIAS_TABLA + SRC(K_PRECIOS, K_PRECIOS_SEP)},
  {"q": "¿Kommo tiene plan mensual o prueba gratis?",
   "a": "Kommo no tiene pago mensual: la suscripción mínima es de 6 meses pagados por adelantado, con descuentos en plazos de 9, 12 y 24 meses. Ofrece una prueba gratuita de 14 días con las funciones del plan Pro, sin tarjeta de crédito. Gmarketing puede configurar la prueba con el WhatsApp real del negocio.",
   "more": SRC(K_BILLING, K_PRO_TEST, K_PRECIOS)},
  {"q": "¿Qué plan de Kommo me conviene?",
   "a": "Básico sirve para bandeja unificada y embudo, sin automatización. Avanzado es el más elegido por equipos de ventas: incluye Salesbot, difusiones, embudo automatizado y hasta 3 agentes de IA. Pro suma hasta 50 agentes, página de reservas y citas agendadas por IA. Empresarial agrega seguridad, SLA y soporte dedicado.",
   "more": CALC_ASESORES + SRC(K_PLANES, K_PRECIOS)},
  {"q": "¿Qué son los créditos de IA de Kommo?",
   "a": "Las funciones de IA de Kommo, como respuestas sugeridas, resúmenes y agentes, consumen créditos que se asignan por usuario cada mes según el plan: 750 en Básico, 1.250 en Avanzado y 2.250 en Pro. Si se agotan, se compran más o se reservan para las tareas de mayor impacto.",
   "more": SRC(K_IA, K_IA_LIM)},
  {"q": "¿La licencia de Kommo incluye los mensajes de WhatsApp?",
   "a": "No. La licencia cubre el CRM: usuarios, embudos, automatización e IA según el plan. Meta factura los mensajes de WhatsApp aparte, con el método de pago de la cuenta de WhatsApp. El presupuesto suma tres cosas: licencias de Kommo, mensajes de Meta y, si aplica, el consumo de IA de los agentes.",
   "more": '<p>Ver <a href="/blog/precios-whatsapp-api-2026/">precios de WhatsApp Business API</a>.</p>' + SRC(K_WA_PRICING, K_BILLING)},
  {"q": "Si ya tengo Kommo, ¿me subieron el precio en septiembre de 2026?",
   "a": "No, si sigues en tu plan. Kommo aplicó el aumento de septiembre de 2026 a clientes nuevos de los planes Básico y Avanzado; los clientes existentes conservan su precio mientras renueven el mismo plan. Antes de cambiar de plan o de cantidad de usuarios conviene consultar al partner cómo cambia la tarifa.",
   "more": SRC(K_PRECIOS_SEP)},
 ],
 "related": [("/kommo-crm/", "Implementación de Kommo CRM"), ("/partner-kommo-colombia/", "Partner de Kommo en Colombia"), ("/salesbot-kommo/", "Salesbot de Kommo")],
},
# ------------------------------------------------------------------ 15
{
 "slug": "/kommo-para-clinicas/", "hl": "clínicas", "crumb": "Kommo para clínicas", "kind": "service",
 "title": "Kommo CRM para clínicas: citas, recordatorios y WhatsApp",
 "desc": "Kommo para clínicas: cada paciente que escribe por WhatsApp entra como lead, agenda con formularios en el chat y recibe recordatorios automáticos de su cita.",
 "h1": "Kommo CRM para clínicas",
 "lead": "Kommo organiza los pacientes que escriben por WhatsApp, Instagram y Facebook: cada chat entra como lead con su origen, un asesor lo atiende, la cita se agenda dentro del chat y WhatsApp envía recordatorios automáticos 24 horas y 2 horas antes. Gmarketing lo implementa en 35 días con Kommo10X.",
 "pend_top": ["Carlos: agregar un caso de cliente del sector salud con autorización escrita para nombrarlo."],
 "service": {"name": "Implementación de Kommo CRM para clínicas", "type": "Implementación de CRM",
             "desc": "Kommo CRM con WhatsApp API para clínicas: registro de pacientes, agendamiento en el chat, recordatorios de citas y reportes por asesor."},
 "sections": [
  {"q": "¿Qué resuelve Kommo en una clínica?",
   "a": "Kommo reúne los chats de WhatsApp, Instagram y Facebook en una bandeja, convierte cada paciente en un lead con su origen, lo asigna a un asesor y lo mueve por etapas como consulta, valoración agendada y procedimiento. La dirección ve en un tablero cuántos pacientes llegan, cuántos agendan y quién los atendió.",
   "more": SRC(K_WA_OV, K_RR)},
  {"q": "¿Cómo se automatizan los recordatorios de citas?",
   "a": "La fecha de la cita se guarda en un campo del lead, una plantilla de utilidad lleva fecha y hora y un disparador del embudo la envía 24 horas y 2 horas antes. El paciente confirma o reprograma con botones, y una regla mueve el lead o avisa al asesor según la respuesta.",
   "more": SRC(K_AUTO, K_CAMPOS, M_CATEG)},
  {"q": "¿Se puede agendar la cita dentro de WhatsApp?",
   "a": "Sí. WhatsApp Flows abre formularios dentro del chat para agendar, calificar o hacer encuestas sin enviar al paciente a una página web. Los datos que completa pueden llegar a Kommo y actualizar los campos del lead. El plan Pro de Kommo agrega una página de reservas y citas agendadas por IA.",
   "more": SRC(M_FLOWS, K_PLANES)},
  {"q": "¿Una clínica puede usar el agente de IA de Meta?",
   "a": "Meta excluye a los negocios de salud de Meta Business Agent, su agente de IA nativo para WhatsApp. Una clínica que quiera responder con IA necesita un agente propio conectado al CRM, como los agentes de IA de Kommo o N8X sobre n8n, que responde, agenda y deja al paciente listo para el asesor.",
   "more": '<p>Ver <a href="/agente-ia-whatsapp/">agente de IA para WhatsApp</a>.</p>' + SRC(WA_FAQ_MBA, K_AGENTE)},
 ],
 "related": [("/kommo-crm/", "Implementación de Kommo CRM"), ("/salesbot-kommo/", "Salesbot de Kommo"), ("/agente-ia-whatsapp/", "Agente de IA para WhatsApp")],
},
# ------------------------------------------------------------------ 16
{
 "slug": "/ia-whatsapp-politicas-meta/", "hl": "políticas de Meta", "crumb": "IA en WhatsApp y políticas de Meta", "kind": "article",
 "title": "IA en WhatsApp Business: qué permiten las políticas de Meta",
 "desc": "Desde febrero de 2026 Meta prohíbe ofrecer asistentes de IA de propósito general por WhatsApp Business API. Qué uso de IA sí está permitido y qué exige.",
 "h1": "IA en WhatsApp: qué permiten las políticas de Meta",
 "lead": "Desde el 16 de febrero de 2026, la sección 4.7 de los términos de Meta para WhatsApp Business Platform prohíbe ofrecer asistentes de IA de propósito general cuando son la función principal. Un agente que atiende a los clientes de una empresa sobre sus productos sí está permitido.",
 "sections": [
  {"q": "¿Meta permite usar IA en WhatsApp Business API?",
   "a": "Sí, cuando la IA apoya la atención o las ventas de una empresa. Desde el 16 de febrero de 2026, la sección 4.7 de los términos de Meta prohíbe a los proveedores de IA ofrecer modelos de lenguaje o asistentes de propósito general por WhatsApp cuando esa es la función principal y no un apoyo.",
   "more": "<p>Texto de la sección 4.7 («AI Providers»), última modificación del 23 de septiembre de 2026:</p><blockquote lang=\"en\">«Providers and developers of artificial intelligence or machine learning technologies, including but not limited to large language models, generative artificial intelligence platforms, general-purpose artificial intelligence assistants, or similar technologies as determined by Meta in its sole discretion (\"AI Providers\"), are strictly prohibited from accessing or using the WhatsApp Business Platform, whether directly or indirectly, for the purposes of providing, delivering, offering, selling, or otherwise making available such technologies when such technologies are the primary (rather than incidental or ancillary) functionality being made available for use, as determined by Meta in its sole discretion».</blockquote><p>En español: los proveedores de IA no pueden usar WhatsApp Business Platform para ofrecer esas tecnologías cuando son la función principal y no un apoyo. Meta decide en cada caso. La misma cláusula permite que Meta las autorice en algunos países.</p>" + SRC(M_TERMS, M_AIPROV)},
  {"q": "¿Qué tipo de agente de IA sí está permitido?",
   "a": "Está permitido el asistente propio de un negocio, donde la IA es secundaria: responde sobre productos y servicios, califica, agenda y pasa la conversación a una persona. Un proveedor de IA puede operar como proveedor de soluciones de Meta, pero no puede usar los datos de las conversaciones para entrenar modelos de terceros.",
   "more": SRC(M_AIPROV, M_TERMS)},
  {"q": "¿Necesito consentimiento para que la IA escriba primero?",
   "a": "Sí. Las políticas de WhatsApp exigen que la persona acepte recibir mensajes de la empresa antes de que la empresa escriba primero, sea un asesor o un agente de IA. El consentimiento se obtiene en un formulario, el sitio web, una conversación previa o el punto de venta, y conviene guardarlo en el CRM.",
   "more": SRC(M_OPTIN, WA_POLICY)},
  {"q": "¿Qué negocios no pueden usar Meta Business Agent?",
   "a": "Meta excluye de Meta Business Agent a los negocios de finanzas, gobierno y salud, y revisa la elegibilidad número por número. Tampoco publica la lista de países donde está disponible. Esos negocios pueden usar un agente propio conectado al CRM, que cumple la sección 4.7 si la IA es un apoyo a la atención.",
   "more": SRC(WA_FAQ_MBA, M_MBA)},
 ],
 "related": [("/blog/meta-business-agent/", "Meta Business Agent vs agente propio"), ("/agente-ia-vs-chatbot/", "Agente de IA vs chatbot"), ("/bloqueos-whatsapp-api/", "Bloqueos de WhatsApp API")],
},
# ------------------------------------------------------------------ 17
{
 "slug": "/bloqueos-whatsapp-api/", "hl": "bloqueos", "crumb": "Bloqueos de WhatsApp API", "kind": "article",
 "title": "Bloqueos de WhatsApp API: causas, límites y qué hacer",
 "desc": "Por qué Meta bloquea o restringe un número de WhatsApp API, cómo funcionan los límites de mensajería y la calidad, y qué hacer si te bloquearon.",
 "h1": "Bloqueos de WhatsApp API: causas y cómo evitarlos",
 "lead": "Meta bloquea o restringe un número de WhatsApp API cuando escribe a personas sin consentimiento, envía a bases compradas o viejas, acumula bloqueos y reportes o vende productos prohibidos. Un portafolio nuevo arranca con 250 clientes únicos al día y sube de nivel si mantiene buena calidad.",
 "sections": [
  {"q": "¿Por qué Meta bloquea una cuenta de WhatsApp API?",
   "a": "Las causas más comunes son escribir a personas sin consentimiento, enviar campañas a bases compradas o viejas, acumular bloqueos y reportes en poco tiempo, vender productos prohibidos por las políticas de WhatsApp, usar herramientas no oficiales que imitan WhatsApp Web y suplantar otra marca.",
   "more": SRC(WA_POLICY, M_OPTIN)},
  {"q": "¿Qué hago si Meta bloqueó mi número?",
   "a": "Primero hay que revisar en WhatsApp Manager el motivo y la política incumplida. Si fue un error, se pide una revisión desde ahí explicando el modelo de negocio. Mientras tanto se pausan las difusiones, se depura la base y se corrige el origen. Abrir números nuevos en el mismo portafolio para esquivar la restricción puede ampliar la sanción.",
   "more": SRC(WA_POLICY, K_HEALTH)},
  {"q": "¿Qué son los límites de mensajería?",
   "a": "Es el número máximo de clientes únicos a los que la empresa puede escribir con plantillas en 24 horas. Un portafolio nuevo arranca con 250 y puede subir a 2.000, 10.000, 100.000 o ilimitado. Desde el 7 de octubre de 2025 el límite es por portafolio y lo comparten todos sus números.",
   "more": SRC(M_LIMITS, M_LIMITS_PORT)},
  {"q": "¿Qué es la calificación de calidad del número?",
   "a": "Es la medida que Meta asigna según cómo reaccionan los clientes a los mensajes: verde, amarilla o roja. Los bloqueos, reportes y mensajes ignorados la bajan; las respuestas y lecturas la sostienen. Una calidad baja frena el aumento del límite, pausa plantillas o restringe la cuenta.",
   "more": SRC(M_PHONES, K_HEALTH)},
  {"q": "¿Cómo evito que mis difusiones se marquen como spam?",
   "a": "Se escribe solo a quien aceptó recibir mensajes, se personaliza con el nombre y el contexto del lead, se incluye una opción para dejar de recibir mensajes y se segmenta por etapa del embudo. Conviene empezar con grupos pequeños, medir lecturas, respuestas y bloqueos, y escalar después.",
   "more": SRC(M_OPTIN, K_BROAD_OK)},
 ],
 "related": [("/whatsapp-api-kommo/", "WhatsApp API en Kommo"), ("/ia-whatsapp-politicas-meta/", "IA en WhatsApp y políticas de Meta"), ("/whatsapp-multiagente/", "WhatsApp multiagente")],
},
# ------------------------------------------------------------------ 18
{
 "slug": "/conversiones-offline-kommo/", "hl": "conversiones", "crumb": "Conversiones offline con Kommo", "kind": "article",
 "title": "Conversiones offline con Kommo y la API de Conversiones de Meta",
 "desc": "Cómo enviar a Meta las ventas cerradas en Kommo por la API de Conversiones para que las campañas de WhatsApp busquen compradores y no solo conversaciones.",
 "h1": "Conversiones offline con Kommo y la API de Conversiones de Meta",
 "lead": "La API de Conversiones es la vía por la que Kommo le informa a Meta qué pasó después del chat: si el lead se calificó, agendó o compró. Meta usa ese dato para mostrar los anuncios a personas parecidas a los compradores. Gmarketing lo conecta con Tracking GM por USD 100 al mes.",
 "sections": [
  {"q": "¿Qué es la API de Conversiones para mensajes?",
   "a": "Es la vía por la que el CRM le informa a Meta qué pasó después del chat: si el lead se calificó, agendó o compró. Meta usa esa información para mostrar los anuncios a personas parecidas a los compradores y no solo a quienes escriben. Conectada a Kommo, da un reporte del retorno de la pauta.",
   "more": SRC(K_CAPI)},
  {"q": "¿Qué datos se envían de Kommo a Meta?",
   "a": "Se envían los cambios de etapa que importan al negocio, como lead calificado, cita agendada y venta cerrada, con el valor de la venta. Cada evento se une al anuncio de origen gracias a los datos de referencia que Meta envía con el primer mensaje del cliente.",
   "more": SRC(K_CAPI, K_ADS_USO),
   "pend": ["Carlos: confirmar qué etapas envía Tracking GM a Meta por defecto."]},
  {"q": "¿Qué indicadores se miden con esta conexión?",
   "a": "Con la conexión se miden leads nuevos por fuente, costo por lead y por venta de cada campaña, tasa de conversión por etapa del embudo, ventas y ticket promedio por vendedor y motivos de pérdida. Con WhatsApp API se suma el costo de mensajes por venta. Conviene revisarlos cada semana con el equipo comercial.",
   "more": SRC(("Kommo · Analítica y reportes", "https://support.kommo.com/docs/manage-stats-in-kommo"), K_ADS)},
  {"q": "¿Cuánto cuesta conectarlo con Gmarketing?",
   "a": "Tracking GM cuesta USD 100 al mes, USD 450 por 6 meses o USD 600 por 12 meses. Combinado con N8X cuesta USD 270 al mes, y los tres servicios juntos (N8X, Tracking GM y KommoPower GM) cuestan USD 300 al mes, con 25% de descuento.",
   "more": COMBOS_TABLA + SRC(GM_SOL)},
 ],
 "related": [("/tracking-whatsapp/", "Tracking de ventas por WhatsApp"), ("/n8n-whatsapp-kommo/", "n8n con WhatsApp y Kommo"), ("/kommo-crm/", "Implementación de Kommo CRM")],
},
# ------------------------------------------------------------------ 19
{
 "slug": "/whatsapp-api-kommo/", "hl": "WhatsApp API", "crumb": "WhatsApp API en Kommo", "kind": "article",
 "title": "WhatsApp API en Kommo: cómo conectarla y usarla",
 "desc": "Cómo conectar WhatsApp API a Kommo, cuántos números admite cada plan, cómo escribir después de 24 horas, enviar difusiones y evitar leads duplicados.",
 "h1": "WhatsApp API en Kommo: conexión y uso diario",
 "lead": "WhatsApp API se conecta a Kommo desde la integración de chat del CRM con la cuenta de Facebook que administra el portafolio comercial. El plan Básico incluye un número, el Avanzado tres y el Pro ilimitados. Después de 24 horas sin respuesta del cliente, Kommo pide una plantilla aprobada.",
 "sections": [
  {"q": "¿Cómo conectar la API de WhatsApp a Kommo?",
   "a": "En Kommo, en integraciones de chat, se elige WhatsApp, se inicia sesión con la cuenta de Facebook que administra el portafolio comercial, se selecciona o crea la cuenta de WhatsApp Business, se verifica el número y se agrega el método de pago en Meta. En minutos los chats llegan como leads.",
   "more": SRC(K_WA_CON)},
  {"q": "¿Cuántos números de WhatsApp puedo conectar?",
   "a": "Depende del plan: el Básico incluye un número, más uno por cada usuario adicional; el Avanzado incluye tres y el Pro, números ilimitados. Sirve tener líneas separadas para ventas, soporte o sedes, pero todas comparten el límite de mensajería del mismo portafolio comercial de Meta.",
   "more": SRC(K_LIMITES, M_LIMITS_PORT)},
  {"q": "¿Cómo le escribo a un cliente después de 24 horas?",
   "a": "Con la ventana de 24 horas cerrada, Kommo pide una plantilla aprobada por Meta. En el chat del lead se elige la plantilla, se completan las variables y se envía. Si el cliente responde, la ventana se abre de nuevo y se sigue con mensajes libres. Conviene tener una plantilla de seguimiento por etapa del embudo.",
   "more": SRC(K_TPL_SEND, M_24H)},
  {"q": "¿Cómo envío una difusión sin arriesgar el número?",
   "a": "Se filtra en Kommo el segmento exacto por etapa, etiqueta o fecha de último contacto, se elige una plantilla aprobada con variables del lead y se revisan el límite y la calidad en WhatsApp Manager. Se empieza con un grupo pequeño y se amplía después. Las difusiones están disponibles desde el plan Avanzado.",
   "more": SRC(K_BROAD, K_BROAD_OK, K_HEALTH)},
  {"q": "¿Cómo evitar leads duplicados de WhatsApp en Kommo?",
   "a": "Se activa el control de duplicados de Kommo, se guardan los teléfonos siempre con código de país, se busca antes de crear un lead a mano y se revisan las integraciones de formularios para que actualicen en lugar de crear. Kommo fusiona duplicados uno a uno; las limpiezas grandes se automatizan con su API.",
   "more": SRC(K_DUP, K_DUP_MERGE)},
 ],
 "related": [("/whatsapp-app-vs-api/", "WhatsApp Business app vs API"), ("/bloqueos-whatsapp-api/", "Bloqueos de WhatsApp API"), ("/salesbot-kommo/", "Salesbot de Kommo")],
},
# ------------------------------------------------------------------ 20
{
 "slug": "/quienes-somos/", "hl": "Gmarketing", "crumb": "Quiénes somos", "kind": "page",
 "title": "Quiénes somos: Gmarketing, Gold Partner de Kommo en Cali y Miami",
 "desc": "Gmarketing S.A.S. (Cali) y Gmarketing USA LLC (Miami) son Gold Partner de Kommo desde 2020. Equipo, datos legales, alianzas y países donde trabajamos.",
 "h1": "Quiénes somos: Gmarketing",
 "lead": "Gmarketing S.A.S. (Cali, Colombia) y Gmarketing USA LLC (Miami, Estados Unidos) implementan Kommo CRM con WhatsApp API e IA para equipos comerciales. Somos Gold Partner de Kommo desde 2020. Desde 2014 hemos acompañado a más de 530 empresas, y 265 de ellas implementaron Kommo con nosotros.",
 "pend_top": ["Carlos: confirmar que los distintivos de Meta Business Partner y Google Partner siguen activos antes de publicar.", "Carlos: decidir si Juan Manuel aparece en el equipo."],
 "sections": [
  {"q": "¿Qué hace Gmarketing?", "faq": False,
   "a": "Gmarketing vende licencias de Kommo, implementa el CRM con WhatsApp API, Instagram y Facebook en 35 días con la metodología Kommo10X y opera tres servicios mensuales: N8X (agentes de IA en n8n), Tracking GM (ventas de Kommo enviadas a Meta) y KommoPower GM (reportes y auditoría con IA).",
   "more": '<ul><li><a href="/kommo10x/">Kommo10X: implementación de Kommo CRM</a></li><li><a href="/soluciones_agenticas/">Soluciones agénticas: N8X, Tracking GM y KommoPower GM</a></li><li><a href="/partner-kommo-colombia/">Partner de Kommo en Colombia</a></li></ul>'},
  {"q": "¿Quién está detrás de Gmarketing?", "faq": False,
   "a": "Carlos Alberto Chávez Valencia fundó Gmarketing y la dirige. El equipo trabaja desde Cali y atiende por videollamada y WhatsApp a empresas de Colombia, Latinoamérica, España y Estados Unidos.",
   "more": """<div class="tbl"><table><tr><th>Persona</th><th>Rol</th></tr>
<tr><td>Carlos Chávez</td><td>Fundador y director general</td></tr>
<tr><td>Tatiana Muñoz</td><td>Diseño, contenido y soporte</td></tr>
<tr><td>Juan Pablo Acosta</td><td>Soporte técnico y automatizaciones</td></tr>
<tr><td>Miguel Usma</td><td>Implementador de CRM</td></tr>
<tr><td>Karen Delgado</td><td>Ejecutiva de cuenta CRM</td></tr>
<tr><td>Luisa Marmolejo</td><td>Administrativa</td></tr></table></div>"""},
  {"q": "¿Cuáles son los datos legales de Gmarketing?", "faq": False,
   "a": "Gmarketing S.A.S. tiene NIT 901.043.889-3 y matrícula mercantil 973559-16, y se constituyó el 3 de enero de 2017 en Cali. Gmarketing USA LLC es una sociedad de Florida, número L23000280647, registrada el 9 de junio de 2023. Ambas las dirige Carlos Alberto Chávez Valencia.",
   "more": """<div class="tbl"><table><tr><th>Dato</th><th>Gmarketing S.A.S.</th><th>Gmarketing USA LLC</th></tr>
<tr><td>Registro</td><td>NIT 901.043.889-3 · Matrícula 973559-16</td><td>Florida LLC L23000280647</td></tr>
<tr><td>Constitución</td><td>3 de enero de 2017</td><td>9 de junio de 2023</td></tr>
<tr><td>Dirección</td><td>Calle 26 Norte # 5A-50, Cali, Valle del Cauca</td><td>848 Brickell Ave, Suite 950, Miami, FL 33131</td></tr>
<tr><td>Representante</td><td>Carlos Alberto Chávez Valencia</td><td>Carlos A. Chávez Valencia (Manager)</td></tr></table></div>
<p>Correo: <a href="mailto:comercial@gmarketing.co">comercial@gmarketing.co</a> · Teléfono y WhatsApp: +57 321 631 9137.</p>"""},
  {"q": "¿Con qué empresas tiene alianza Gmarketing?", "faq": False,
   "a": "Gmarketing es Gold Partner de Kommo desde 2020, Meta Business Partner y Google Partner para Google Ads. Como partner de Kommo vende las licencias, implementa el CRM y da soporte en español.",
   "more": SRC(K_PERFIL)},
  {"q": "¿En qué países tiene clientes Gmarketing?", "faq": False,
   "a": "Gmarketing tiene clientes con testimonio publicado en 14 países: " + PAISES + ". Las implementaciones, capacitaciones y el soporte se hacen por videollamada y WhatsApp, y se factura desde Colombia o desde Estados Unidos."},
 ],
 "related": [("/partner-kommo-colombia/", "Partner de Kommo en Colombia"), ("/kommo-crm/", "Implementación de Kommo CRM"), ("/privacidad/", "Política de privacidad")],
 "cta": ("¿Quieres saber si Kommo sirve para tu equipo? Agenda una llamada de 20 a 30 minutos.", "Agendar diagnóstico gratuito"),
},
]
