# Fuentes de referencia para la biblioteca de prompts y workflows

Esta lista sirve como punto de partida al crear y ampliar la biblioteca de la app local. Los ejemplos externos se estudian y se adaptan; no se copian en bloque sin registrar su fuente, licencia y requisitos.

## Sitios de prompts, ejemplos y formatos audiovisuales

| Sitio | URL | Uso previsto |
|---|---|---|
| OpenMontage Capabilities | https://openmontage.video/capabilities/ | Ejemplos audiovisuales categorizados, prompts y requisitos |
| Bandicam AI Video Ad Prompts | https://www.bandicam.com/ai-video-prompts/ad-video-prompts/ | Anuncios de producto, ejemplos en video y prompts |
| Renderforest AI Video Prompt Examples | https://www.renderforest.com/blog/ai-video-prompt-examples | Ideas para productos, marketing, YouTube e imagen a video |
| Veedio Product Ad Prompts | https://www.veedio.co/prompts/product-ad-ai-video-prompts | Prompts de anuncios cortos de producto |
| Cut Marketing Image-to-Video Prompts | https://cutmarketing.app/blog/image-to-video-prompts-product-ads | Anuncios desde imágenes de referencia |
| LightX Product Video Prompts | https://www.lightxeditor.com/blog/product-video-prompts/ | Prompts de producto basados en fotos |
| ClipCanva Video Prompts | https://clipcanva.com/blog/ai-video-prompt-ideas-product-ads-shorts-explainers | Anuncios, TikTok, Reels, Shorts y explicadores |

## Catálogos de workflows

| Sitio | URL | Uso previsto |
|---|---|---|
| ComfyUI Hub oficial | https://comfy.org/hub/creators/comfyui/ | Plantillas oficiales de ComfyUI para imagen, video, audio y edición |
| ComfyUI.org Workflows | https://www.comfyui.org/en/workflows | Explorar workflows por modelo y tipo de generación |
| Vidia Open Workflows | https://github.com/Vidia-Tools/Vidia-Open-Workflows | Workflows JSON de ComfyUI para generación y edición de video |
| RunningHub | https://www.runninghub.ai/workflows | Biblioteca comunitaria para descubrir workflows de ComfyUI |

## Cómo debe funcionar nuestra biblioteca de workflows

La biblioteca será un catálogo consultable por el agente, no una carpeta sin clasificación. Para cada workflow se guardará, como mínimo:

- Categoría principal y etiquetas: modalidad, tarea, formato/plataforma y tipo de entrada.
- Nombre, descripción, origen, URL, autor/licencia y fecha de revisión.
- Archivo o referencia del workflow y versión/revisión.
- Modelos, nodos personalizados, paquetes, memoria/VRAM estimada y rutas de medios requeridas.
- Si es local, requiere proveedor/API, usa nube o combina rutas.
- Compatibilidad comprobada con nuestra instalación.
- Calidad observada, fallos conocidos, tiempo de ejecución y resultados de pruebas.
- Parámetros que el agente puede adaptar y límites que debe conservar.

## Selección por el agente

Para cada encargo, el agente debe:

1. Clasificar la tarea y sus entradas (texto, imagen, audio, video o material existente).
2. Filtrar por modalidad, objetivo, duración, relación de aspecto, ejecución local/externa y dependencias disponibles.
3. Comparar los workflows elegibles por compatibilidad y resultados de pruebas, no solo por nombre o popularidad.
4. Explicar cuál eligió y qué dependencias faltan.
5. Conservar la referencia y registrar el resultado para mejorar futuras selecciones.

Las categorías principales de contenido pueden seguir la taxonomía observada en OpenMontage: **Make something new**, **Change the look**, **Sound and music**, **Edit and repurpose** y **Fix what you shot**. Plataforma, formato, modalidad, modelo y estado de verificación son filtros independientes.

## Ingesta y mantenimiento

Al descubrir un candidato nuevo, registrar sus metadatos y fuente primero. Revisar licencia, dependencias, seguridad de nodos, versión y compatibilidad antes de marcarlo como utilizable. Mantener workflows candidatos, probados y obsoletos con estados separados; no presentar un candidato no verificado como probado.
