# Catálogo verificado de workflows ComfyUI

Revisión: 2026-12-24. Se encontraron y ordenaron **57 JSON** en `C:\PRISMA_MOTION\workflows\comfyui`, incluido el workflow SCAIL-2 copiado desde I: y las adaptaciones API de Hunyuan 1.5 a 480p. Todos pasan el análisis sintáctico JSON. Esto confirma que los archivos están completos y se pueden leer; los estados de ejecución se indican abajo.

## Estructura local

| Carpeta | Contenido |
|---|---|
| `imagen\` | Qwen Image, Flux.2 Klein y Z-Image |
| `video\wan22\` | Wan 2.2 principal y modos avanzados |
| `video\ltx23\` | Seis modos LTX-2.3 |
| `video\ltx25\` | T2V, I2V y FLF2V de LTX-2.5 |
| `video\minimax-h3\` | H3 local T2V/I2V/R2V y variantes; también un JSON Hailuo API separado |
| `video\hunyuan15\` | Plantillas oficiales 720p y pruebas adaptadas a los pesos 480p instalados |
| `video\experimental\` | Mochi, Cosmos, FramePack, LongCat, CogVideoX, Kandinsky y SCAIL-2 |
| `video\text-to-video\` | Se conserva el workflow local `minimax-h3-t2v-windows.json` |

Los workflows descargados se conservan en sus carpetas. Ya no quedan en este catálogo como tareas pendientes de descarga.

## Listo para la primera prueba

“Listo para probar” significa que el JSON es válido y los pesos principales referenciados aparecen bajo `I:\PESOS\PRISMA_MOTION\ComfyUI\models`. Hace falta ejecutar cada workflow para comprobar sus nodos y salida.

### Wan 2.2

- `video\wan22\video_wan2_2_14B_t2v.json` — texto a vídeo.
- `video\wan22\video_wan2_2_14B_i2v.json` — imagen a vídeo.
- `video\wan22\video_wan2_2_14B_flf2v.json` — primer y último fotograma.
- `video\wan22\video_wan2_2_5B_ti2v.json` — texto/imagen a vídeo, variante 5B.

Los checkpoints high/low de Wan 2.2, TI2V 5B, VAE y encoder correspondientes están en la ruta activa. Son la mejor primera tanda para probar.

**Pruebas de humo completadas en ComfyUI 0.44.0 (API, 512×320, 17 fotogramas):**

- TI2V 5B: `video\wan22\wan22-5b-t2v-api.json` — `success`, 24 fps, 0,71 s. Salida `prisma_motion_wan22_smoke_00001_.mp4`.
- T2V 14B: `video\wan22\wan22-14b-t2v-api-4step.json` — `success`, 16 fps, 1,06 s. Salida `prisma_motion_wan22_14b_smoke_00001_.mp4`.
- I2V 14B: `video\wan22\wan22-14b-i2v-api-4step.json` — `success`, 16 fps, 1,06 s. Salida `prisma_motion_wan22_14b_i2v_smoke_00001_.mp4`; se comprobó visualmente el balón y el estadio.
- FLF2V 14B: `video\wan22\wan22-14b-flf2v-api-4step.json` — `success`, 16 fps, 1,06 s. Salida `prisma_motion_wan22_14b_flf2v_smoke_00001_.mp4`; se comprobó que el inicio y el último fotograma siguen las dos imágenes de entrada.

Estas pruebas verifican los grafos API mínimos y los checkpoints conectados. Los JSON oficiales de interfaz siguen catalogados como plantillas; no se afirma que se haya ejecutado cada plantilla original ni las variantes Animate/S2V/Fun.

**Prueba de duración T2V 14B**: se ejecutó el mismo grafo API de 4 pasos con 640×360 y 49 fotogramas. ComfyUI devolvió `success` en 5 min 18 s. Salida `C:\\PRISMA_MOTION\\ComfyUI_windows_portable\\ComfyUI\\output\\prisma_motion_wan22_t2v_soccer_3s_00001_.mp4`; FFprobe confirmó H.264, 640×360, 16 fps, 49 fotogramas y 3,0625 s. Inspección de 7 fotogramas: el balón rueda y cambia de orientación con el campo/estadio estables; los gráficos impresos del balón se deforman/cambian entre fotogramas. No tiene audio. Es una prueba visual, no un preset de entrega final.

**Prueba de duración I2V 14B**: con el mismo grafo `video\\wan22\\wan22-14b-i2v-api-4step.json`, la imagen de entrada `input\\prisma_flf_start.png`, 640×360 y 49 fotogramas, ComfyUI devolvió `success` en **7 min 28 s**. Salida `C:\\PRISMA_MOTION\\ComfyUI_windows_portable\\ComfyUI\\output\\prisma_motion_wan22_i2v_soccer_16x9_00001_.mp4`; 640×360, 16 fps, 3,062 s y sin audio. En 7 fotogramas inspeccionados, el estadio y el césped permanecen estables y el balón clásico conserva su aspecto general mientras rueda y gira. Los paneles presentan pequeñas variaciones entre fotogramas. Se conserva como prueba funcional I2V; no es un preset de calidad final.

### Qwen Image — T2I

- `imagen\qwen-image-t2i-api.json` es la plantilla reutilizable; `imagen\qwen-image-t2i-api-smoke.json` conserva el grafo exacto de prueba. La prueba API completada (`success`) con `qwen_image_fp8_e4m3fn.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors` y `qwen_image_vae.safetensors`. Salida: `prisma_qwen_image_smoke_00001_.png`, 256×256. El modelo tardó aproximadamente 3 min 37 s en esta configuración de 8 pasos; quedó visualmente comprobado. Es una prueba de humo, no una medición de calidad final.

### Mochi Preview — T2V

- `video\experimental\mochi\mochi-t2v-api-smoke.json` — prueba API completada (`success`) con `mochi_preview_bf16.safetensors`, `t5xxl_fp16.safetensors` y `mochi_vae.safetensors`. Salida `prisma_mochi_smoke_00001_.mp4`, 256×256, 7 fotogramas, 8 fps (0,875 s). El grafo funciona; por sus 4 pasos y tamaño reducido la imagen es solo una comprobación técnica, no una evaluación de calidad.
### Qwen Image Edit

- `imagen\qwen-image-edit-api-smoke.json` — prueba API completada (`success`) usando el checkpoint de edición, encoder Qwen VL y VAE activos. Entrada `prisma_flf_start.png`; salida `prisma_qwen_image_edit_smoke_00001_.png`, 512×320. El grafo de edición funciona. La prueba de 8 pasos salió áspera. La pasada de 16 pasos repitió el resultado casi sin mejora visible. Una edición inequívoca a 20 pasos/CFG 4 sí cambió el balón a una pelota naranja y el césped a rojo, conservando el estadio; resultado visual confirmado, con artefactos aún presentes. Se guardan ambos grafos de configuración. No falta descargar pesos para esta función.
- **Repetición en ComfyUI 0.44.0**: `imagen\qwen-image-edit-api-20step.json` terminó con `success` en **5 min 16 s**, 512×320, usando los mismos pesos locales. Salida `C:\PRISMA_MOTION\ComfyUI_windows_portable\ComfyUI\output\prisma_qwen_image_edit_strong_change_00002_.png`. Confirmé visualmente el balón naranja, césped rojo y estadio conservado; persisten artefactos de detalle. Esta ejecución valida que el servidor actual vuelve a completar el flujo; no cambia la valoración de calidad.
### Hunyuan Video 1.5 — T2V 480p adaptado

- `video\hunyuan15\hunyuan15-480p-t2v-api-smoke.json` — completó con `success` usando el checkpoint 480p, Qwen VL + ByT5, VAE y LoRA LightX2V ya activos. Salida `prisma_hunyuan15_480p_t2v_smoke_00001_.mp4`, 512×320, 13 fotogramas, 8 fps (1,625 s). Fotograma inspeccionado: balón definido, campo y atardecer coherentes. Esta prueba adapta el pipeline al checkpoint 480p disponible; no usa los pesos 720p/SR pendientes.

### Hunyuan Video 1.5 — I2V 480p adaptado

- `video\hunyuan15\hunyuan15-480p-i2v-api-smoke.json` — ComfyUI 0.44.0 devolvió `success` con el checkpoint I2V destilado 480p, Qwen VL + ByT5, VAE y una imagen inicial. Salida `prisma_hunyuan15_480p_i2v_smoke_00001_.mp4` (512×320, 13 fotogramas, 8 fps; 1,625 s). Se extrajo y revisó el primer fotograma: conserva el estadio y el balón de la imagen de entrada. Se usó el checkpoint I2V destilado directamente, sin LoRA separado; la raíz activa no contiene un LightX2V I2V. Es una prueba técnica corta, no una evaluación de calidad final. Las plantillas oficiales 720p y la etapa SR 1080p siguen pendientes de sus pesos específicos.

### Wan Animate 2 — pendiente del checkpoint Comfy

- `video\wan22\wan-animate2-api-smoke.json` conserva el intento API. El nodo nativo `WanAnimate2ToVideo` existe, pero `wan_animate_2_bf16.safetensors` (peso original descargado) no carga con `UNETLoader`: su estructura no corresponde al formato Comfy y falla la detección de arquitectura. El original quedó en su carpeta de paquete, sin duplicado en `models`.
- ComfyUI incluye el blueprint oficial `Motion Transfer (Wan Animate 2 Distilled)`, que pide `wan_animate_2_distill_int8_convrot.safetensors`. El archivo sigue en FDM con extensión `.fdmdownload`; no se toca hasta que FDM termine. `umt5_xxl_fp8_e4m3fn_scaled.safetensors` y `clip_vision_h.safetensors` ya están activos. Comparé los 194 tensores del `Wan2_1_VAE_bf16.safetensors` del paquete SCAIL-2 con el VAE activo `wan_2.1_vae.safetensors`: todos coinciden, por lo que se puede usar el activo sin duplicar el archivo. La prueba queda pendiente del checkpoint destilado.
## Descargados, pero requieren ajustes antes de la prueba

### LTX-2.3 — workflows descargados, falta adaptar componentes de audio/vídeo

- `video\ltx23\video_ltx2_3_t2v.json`
- `video\ltx23\video_ltx2_3_i2v.json`
- `video\ltx23\video_ltx2_3_flf2v.json`
- `video\ltx23\video_ltx2_3_ia2v.json`
- `video\ltx23\video_ltx2_3_ic_lora.json`
- `video\ltx23\video_ltx2_3_id_lora.json`

Los checkpoints, Gemma 3, upscaler e IC/ID-LoRAs sí están. Sin embargo, las plantillas oficiales incluyen una referencia heredada a `ltx-av-step-1751000_vocoder_24K.safetensors`, que no existe en los pesos de I:. Tampoco encontré VAEs actuales LTX-2.3 ni el modelo de proyección en la carpeta activa o en las descargas LTX. Por tanto, los JSON están descargados y organizados, pero **no confirmados para ejecutar tal cual**. No descargues ese nombre antiguo a ciegas: el mantenedor de LTX aclaró que la referencia es obsoleta y que el vocoder viene dentro del VAE de audio actual; hay que adaptar la plantilla o localizar la distribución correcta. ([Guía oficial LTX-2.3](https://github.com/Comfy-Org/docs/blob/main/tutorials/video/ltx/ltx-2-3.mdx), [aclaración del mantenedor](https://github.com/Lightricks/LTX-2/issues/200))

### Imagen — modelos base presentes con dependencias de plantilla por ajustar

- `imagen\image_qwen_image.json` y `imagen\image_qwen_image_edit.json` — checkpoint/VAE base presentes; las plantillas también nombran LoRAs Lightning que no están en la ruta activa. Revisar si son opcionales o desactivar ese nodo al abrir.
- `imagen\image_flux2_klein_text_to_image.json` — el peso activo tiene otro nombre y la plantilla menciona variantes base/encoder no encontradas exactamente; adaptar loaders antes de ejecutar.
- `imagen\image_z_image_turbo.json` — checkpoint activo, pero faltan en la raíz activa `ae.safetensors` y `qwen_3_4b.safetensors` que espera la plantilla.
- `imagen\image_flux2_klein_image_edit_4b_base.json` — **requiere ajuste**: pide `flux-2-klein-base-4b-fp8.safetensors`, `full_encoder_small_decoder.safetensors` y `qwen_3_4b.safetensors`, nombres no encontrados en el árbol de pesos. No asumir equivalencia con el Flux.2 Klein 4B activo sin validar loader/arquitectura.

### Mochi y Cosmos — experimentales, modelos base encontrados

- `video\experimental\mochi\mochi_text_to_video_example.json` — checkpoint Mochi, VAE y T5 presentes.
- `video\experimental\cosmos\image_to_video_cosmos_7B.json` — Video2World, VAE y T5 presentes. Es I2V, no T2V. Ambos son secundarios/experimentales. (Fuentes: [Mochi](https://github.com/Comfy-Org/workflow_templates/blob/main/archived/mochi_text_to_video_example.json), [Cosmos](https://github.com/comfyanonymous/ComfyUI_examples/tree/master/cosmos))

## JSON válidos que aún no son ejecutables tal cual

### Hunyuan Video 1.5

Los dos archivos de `video\hunyuan15\` son plantillas oficiales **720p**. Piden checkpoints 720p, un upscaler latente y una etapa SR 1080p que no aparecen bajo la raíz activa. Allí sí están los modelos T2V/I2V destilados **480p**. Hay que adaptar las plantillas a esa variante; no hace falta volver a bajar los 480p. [Referencia oficial](https://huggingface.co/Comfy-Org/Hunyuan-Video-1.5).

### MiniMax H3

Los JSON de `video\minimax-h3\` son válidos. Se compiló `video\text-to-video\minimax-h3-t2v-windows.json` contra `/object_info` de ComfyUI y se ejecutó el grafo API en `video\minimax-h3\minimax-h3-t2v-api-smoke.json` con los modelos H3 FL2VA INT8, Qwen3-VL NVFP4/AWQ y VAE de vídeo/audio FP16/FP32 ya presentes en I:. La prueba generó `prisma_motion_minimax_h3_t2v_audio_smoke_00001_.mp4`: ComfyUI `success`, 640×384, 24 fps, 22 fotogramas (0,917 s) y audio presente. Confirma el camino T2V local con audio; es una prueba de humo, no un clip de entrega ni una medida de calidad final.

**Prueba R2V local:** `video\minimax-h3\video_minimax_h3_r2v.json` usa el modelo `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, disponible en I:. Se preparó `minimax-h3-r2v-api-smoke.json` con `prisma_motion_i2v_reference.png` como imagen de referencia. ComfyUI terminó con `success` y guardó `prisma_motion_minimax_h3_r2v_smoke_00001_.mp4` (320×192, 24 fps, 22 fotogramas, 0,917 s). Queda confirmada la ruta mínima R2V; falta revisión visual antes de marcarla como calidad aceptada.

`api_minimax_h3_flf2v.json` usa el nodo `MinimaxHailuo03FirstLastFrameNode`: es una ruta API, no el workflow local de pesos H3. Queda separado para que no se confunda con generación local.

### LTX-2.5

Los tres JSON están en `video\ltx25\`. En `DESCARGAS_MODELOS\LTX-2.5` hay transformadores BF16/NVFP4, LoRA y encoder Gemma4 con nombres de otra distribución. La plantilla Comfy espera variantes Comfy int8, Gemma4 E2B y VAEs de audio/vídeo; la búsqueda de archivos no encontró los VAEs ni el upscaler LTX-2.5. Los transformadores existentes no deben volver a descargarse: primero hay que revisar conversión/compatibilidad y localizar solo componentes realmente ausentes.

### Wan 2.2 avanzado

- `video\wan22\video_wan2_2_14B_animate.json`: le faltan en la raíz activa componentes de Animate y preprocesamiento. Hay un bundle Animate en `DESCARGAS_MODELOS`, pero requiere mapearlo y comprobar nodos.
- `video\wan22\video_wan2_2_14B_s2v.json`: requiere checkpoint S2V y `wav2vec2_large_english`; hay un bundle S2V en descargas, todavía no integrado a la ruta activa.
- **Ruta nativa separada**: `lib/original_model_engines.py` y `lib/model_adapter_worker.py` ya llaman al `generate.py` original de Wan S2V, fijado por hash en `docs/runtime_sources.json`. En I: están los cuatro shards del checkpoint y el paquete `wav2vec2-large-xlsr-53-english`. Esta ruta sigue sin ejecutar una inferencia; no se debe confundir con el JSON Comfy, que pide un repack fp8 y otro encoder.
- `video\wan22\video_wan2_2_14B_fun_camera.json`, `...fun_control.json` y `...fun_inpaint.json`: requieren los checkpoints Fun correspondientes; existen bundles VACE/Fun en descargas, pero no sus archivos Comfy repaquetados en la raíz activa.

### Otros workflows experimentales

- `video\experimental\framepack\framepack_hv_example.json`: requiere el wrapper FramePack y nombres de modelos que no están en `models` con esa disposición.
- `video\experimental\longcat\*.json`: requieren `ComfyUI-WanVideoWrapper` y sus modelos/encoder específicos. Los repositorios LongCat descargados aún no equivalen a los archivos que esperan estos loaders.
- `video\experimental\cogvideox\cogvideox-2b-img2vid-workflow.json`: requiere nodos `ComfyUI-CogVideoXWrapper` y un encoder cuyo nombre no está en la ruta activa.
- `video\experimental\kandinsky5\*.json`: el T2V está en descargas; I2V y los nodos Kandinsky no están listos en la instancia activa.
- SCAIL-2: copia organizada en `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json`; el original permanece en I:. Falta comprobar nodos y pesos requeridos.

## Descargas necesarias (verificadas contra I:)

Destino base: `I:\PESOS\PRISMA_MOTION\ComfyUI\models\`. Estos son los archivos que los JSON piden y que no aparecen ni en `models` ni en `DESCARGAS_MODELOS` con ese nombre. No se vuelven a descargar los elementos marcados como ya guardados.

| Prioridad / workflow | Archivos que faltan | Carpeta de destino | Fuente de referencia |
|---|---|---|---|
| Wan 2.2 S2V | `wan2.2_s2v_14B_fp8_scaled.safetensors` | `diffusion_models` | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2) |
| Wan 2.2 S2V | `wav2vec2_large_english_fp16.safetensors` | `audio_encoders` | [archivo en Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2/blob/main/split_files/audio_encoders/wav2vec2_large_english_fp16.safetensors) |
| Wan 2.2 Fun Camera / Control / Inpaint | `wan2.2_fun_camera_high_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_camera_low_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_control_high_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_control_low_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_inpaint_high_noise_14B_fp8_scaled.safetensors`, `wan2.2_fun_inpaint_low_noise_14B_fp8_scaled.safetensors` | `diffusion_models` | [Comfy-Org/Wan-2.2](https://huggingface.co/Comfy-Org/Wan-2.2) |
| Hunyuan 1.5 720p | `hunyuanvideo1.5_720p_t2v_fp16.safetensors`, `hunyuanvideo1.5_720p_i2v_fp16.safetensors` | `diffusion_models` | [Comfy-Org/Hunyuan-Video-1.5](https://huggingface.co/Comfy-Org/Hunyuan-Video-1.5) |
| Hunyuan 1.5 1080p upscale | `hunyuanvideo15_latent_upsampler_1080p.safetensors` | `latent_upscale_models` | [Comfy-Org/Hunyuan-Video-1.5](https://huggingface.co/Comfy-Org/Hunyuan-Video-1.5/tree/main/split_files/latent_upscale_models) |
| Hunyuan 1.5 1080p upscale | `hunyuanvideo1.5_1080p_sr_distilled_fp16.safetensors` | `diffusion_models` | [Comfy-Org/Hunyuan-Video-1.5](https://huggingface.co/Comfy-Org/Hunyuan-Video-1.5) |
| Hunyuan 1.5 720p | `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `byt5_small_glyphxl_fp16.safetensors` | `text_encoders` | [Comfy-Org/Hunyuan-Video-1.5](https://huggingface.co/Comfy-Org/Hunyuan-Video-1.5) |
| LTX-2.5 local | `ltx-2.5-audio-vae-bf16.safetensors`, `ltx-2.5-video-vae-bf16.safetensors` | `vae` | [LTX-2.5 ComfyUI guide](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) |
| LTX-2.5 T2V / I2V | `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors` | `latent_upscale_models` | [LTX-2.5 ComfyUI guide](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) |
| LTX-2.5 Comfy INT8 path | `gemma4_e2b_it_int8_convrot.safetensors`, `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | `text_encoders` | [LTX-2.5 ComfyUI guide](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) |
| Qwen Image Edit base template | `flux-2-klein-base-4b-fp8.safetensors`, `full_encoder_small_decoder.safetensors`, `qwen_3_4b.safetensors` | `diffusion_models`, `vae`, `text_encoders` respectively | [workflow ComfyUI](https://huggingface.co/Comfy-Org/workflow_templates) |
| Z-Image Turbo | `ae.safetensors`, `qwen_3_4b.safetensors` | `vae`, `text_encoders` | [workflow ComfyUI](https://huggingface.co/Comfy-Org/workflow_templates) |

### Ya guardados; colocar en uso, no descargar de nuevo

Copié a las carpetas de modelos activas los auxiliares que estaban guardados fuera de ellas. Conservé los originales del almacén:

- `clip_vision_h.safetensors` → `models\clip_vision\` (original en el bundle SCAIL-2).
- `lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` → `models\loras\` (original en el bundle SCAIL-2).
- `yolox_l.onnx` → `models\controlnet\` (original en el bundle DWPose).
- El modelo Wan Animate 2 BF16 existe en `DESCARGAS_MODELOS\Wan-AI--Wan2.2-Animate-2-14B\wan_animate_2\`; su nombre/arquitectura no coincide con el loader del JSON Animate clásico. No bajar otra copia ni renombrarlo: primero se adaptará al nodo Animate 2 disponible.

El workflow Animate clásico además pide `WanAnimate_relight_lora_fp16.safetensors`, `sam2_hiera_base_plus.safetensors` y `dw-ll_ucoco_384_bs5.torchscript.pt`, que no aparecen en el inventario local. Estos tres se dejan fuera de descargas hasta convertir/adaptar el JSON al nodo Animate 2 y comprobar cuáles siguen siendo necesarios; así no se bajan dependencias de una plantilla que quizá no usemos.

**No descargar:** el nombre heredado `ltx-av-step-1751000_vocoder_24K.safetensors`. Antes hay que adaptar LTX-2.3 a sus VAEs/componentes actuales y buscar esos archivos por su nombre vigente. Los pesos FP8/NVFP4 de LTX-2.5 almacenados en otra distribución no cuentan como equivalentes automáticos a los archivos Comfy INT8 de la tabla.
## Pendientes reales

No falta descargar ningún JSON de los que acabamos de catalogar. Wan 2.2 principal ya tiene pruebas API de TI2V 5B y T2V/I2V/FLF2V 14B. El siguiente trabajo es seguir con las dependencias de Wan avanzado y adaptar/ejecutar LTX-2.3, MiniMax H3, LTX-2.5 y los modelos de imagen. Algunos pesos de los bundles avanzados están guardados con formato o nombres distintos a los pedidos por ComfyUI. No descargar archivos grandes hasta cerrar ese cruce.

La referencia oficial de Wan confirma los modos T2V, I2V, FLF2V y TI2V y sus archivos base: [Wan 2.2 en ComfyUI](https://docs.comfy.org/tutorials/video/wan/wan2_2). MiniMax tiene una guía separada para workflows locales y API: [MiniMax H3 en ComfyUI](https://docs.comfy.org/tutorials/video/minimax/minimax-h3).








