# Línea base crmformeta.com — 2 de diciembre de 2026

Se repite igual en la semana 12 (enero de 2027) para medir el avance del plan SEO, GEO y AEO.
Los números de velocidad salen de Lighthouse 12.2.1 en modo celular (Moto G Power simulado, 4G lenta), mediana de 2 o 3 corridas.

## 1. Velocidad (Lighthouse, celular)

| Página | Antes (25-30 nov) | Hoy (2 dic) | Qué se hizo |
|---|---|---|---|
| / (home) | 47-48 · LCP 4,7-5,1 s · 12,6 MB al 26-nov | 56-58 local, 67-69 en vivo · LCP 2,3-2,4 s en vivo | Videos y Calendly bajo demanda, estilos sin bloquear, WOFF2 recortadas |
| /kommo10x/ | 35-48 · LCP 10,2-10,7 s · 7,8 MB | 54 · LCP 4,1-4,5 s · 4,2 MB | Sin reCAPTCHA, Calendly y Turnstile bajo demanda, imágenes diferidas |
| /kommo10x/agenda/ | 58 · LCP 9,4 s · 11 MB | 81 · LCP 4,0 s · 9,7 MB | Sin reCAPTCHA, imágenes diferidas (Calendly y video quedan) |
| /documentacion/ | 37-38 · LCP 11,9-13,8 s · 10,6 MB al abrir | 40-42 · LCP 6,1 s · 1,1 MB al abrir | Imágenes de desplegables al abrirlos; quitados scripts sin uso |
| /agenda/ | 51 · 5,6 MB al abrir | 4,8 MB al abrir | Sin reCAPTCHA (2 copias), imágenes diferidas |
| /crm_para_whatsapp/ | 85 · 1,2 MB al abrir | 0,6 MB al abrir | Sin reCAPTCHA, imágenes diferidas, WOFF2 |
| 3 guías | 74-94 · 0,9-1,4 MB al abrir | 0,3-0,8 MB al abrir | Sin reCAPTCHA, imágenes diferidas, WOFF2 |
| /calculadora/ | 93 | 93 | Sin cambios |
| /soluciones_agenticas/ | — | 95 | Sin cambios |
| /costos_api/ | 75 | 75 | Sin cambios (lo frena GTM) |

Pendiente que no depende del código del sitio: Google Tag Manager (GTM-TPMR57QR), las 4 cuentas de Google y el píxel de Meta suman unos 2,2 s de bloqueo en el home. Lo revisa quien administra GTM.

## 2. Coherencia de datos de la entidad

Revisión de 28 páginas en crmformeta.com, gmarketing.co y amocrm.com.co (2-dic): **0 contradicciones** frente a la ficha oficial de Carlos.

| Dato | Valor publicado en los 3 sitios |
|---|---|
| Partner | Gold Partner de Kommo desde 2020 |
| Empresas | Más de 530 desde 2014; 265 implementaron Kommo |
| Países con testimonio | 14 |
| Cali | Calle 26 Norte # 5A-50 |
| Miami | 848 Brickell Ave, Suite 950, Miami, FL 33131 |
| Perfil de partner | kommo.com/es/socios/encontrar-socio/gmarketing-s-a-s-gmarketing-usa-llc/ |

Antes (25-nov): el sitio decía 150, 200, 250, 260, 400 y 500 empresas, y «desde 2014» para la alianza con Kommo.

## 3. Datos estructurados (prueba de resultados enriquecidos, 2-dic)

| Página | Resultado |
|---|---|
| / | 3 elementos válidos: Empresas locales, Organización y Vídeos. Advertencias opcionales: «image» (agregado el 2-dic) y «postalCode» (código postal de Cali pedido a Carlos) |
| /kommo10x/ | 1 elemento válido: Vídeos |
| /documentacion/ | Marcado FAQPage con 80 preguntas, válido. Google dejó de mostrar el resultado de preguntas frecuentes en mayo de 2026, así que la prueba no lo cuenta |
| /kommo10x/agenda/ | La herramienta no pudo leerla en ese intento; Cloudflare registra la lectura de Google con código 200 a la misma hora. Repetir la prueba |

## 4. Contenido

| Concepto | 25-nov | 2-dic |
|---|---|---|
| Páginas indexables con contenido propio | 13 | 13 (los nuevos esperan aprobación) |
| Borradores listos para aprobar | 0 | 31 (8 prioridad 1, 11 prioridad 2-3, /quienes-somos/, 7 de casos, 4 por sector) |
| Preguntas con respuesta y fuente en páginas publicadas | 4 (home) | 87 (80 en /documentacion/, 7 en el home) |
| llms.txt | no existía | publicado |

## 5. Indexación

- Sitemap con 13 URLs (lastmod 1-dic) enviado a Search Console y Bing; aviso a IndexNow el 1-dic (respuesta 200).
- Indexación pedida en Search Console el 2-dic: /, /documentacion/, /kommo10x/, /kommo10x/agenda/. Las cuatro aparecen como «La URL está en Google».

## 6. Search Console (25 al 30 de noviembre de 2026)

La propiedad se verificó el 25-nov, así que hay 6 días de datos. Archivo: `reportes/datos/search-console-2026-11-25_al_30.xlsx`.

| Total | Valor |
|---|---|
| Clics | 3 |
| Impresiones | 526 |
| Posición media | 16 aprox. |
| Dispositivos | computador 384 impresiones (3 clics), celular 140 (0 clics) |
| Países con más impresiones | Colombia 226 (posición 8,2), España 64, México 55 (2 clics), Argentina 36, Estados Unidos 30 |

| Búsqueda | Impresiones | Clics | Posición |
|---|---|---|---|
| kommo crm | 169 | 0 | 6,0 |
| crm whatsapp | 91 | 0 | 31,3 |
| crm para whatsapp | 30 | 0 | 30,3 |
| como crm | 25 | 0 | 7,2 |
| crm kommo | 18 | 0 | 6,4 |
| crm para redes sociales | 17 | 0 | 27,5 |
| que es un crm para whatsapp | 2 | 2 | 48,5 |

| Página | Impresiones | Clics | Posición |
|---|---|---|---|
| / | 302 | 0 | 10,3 |
| /crm_para_whatsapp/ | 160 | 2 | 29,9 |
| /documentacion/ | 31 | 0 | 11,3 |
| /costos_api/ | 15 | 0 | 13,7 |
| /kommo10x/ | 3 | 1 | 4,3 |

Lectura: el home aparece en la posición 6 para «kommo crm» y nadie le da clic. El título y la descripción nuevos del home están propuestos en la tarea de Carlos «Aprobar el texto que sale en Google para 8 páginas». «crm whatsapp» y «crm para whatsapp» están en la posición 30: las cubren los borradores /blog/mejor-crm-whatsapp/ y /whatsapp-multiagente/.

## 7. Pendiente para completar la línea base

| Dato | Quién | Estado |
|---|---|---|
| Visitas del canal «IA» en GA4 (G-R05L91RDJD) en noviembre | Miguel | Pendiente |
| Las 12 preguntas en ChatGPT, Gemini, Perplexity y Google modo IA (columna F de la hoja «Búsquedas en IA (GEO)») | Carlos | Pendiente, vence el 4-dic. Debe hacerse antes de publicar los borradores |
| Reseñas en Google Business de Cali y Miami (cantidad y nota) | Carlos | Pendiente |
