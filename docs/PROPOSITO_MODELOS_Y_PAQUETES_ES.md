# Para qué se descargó cada familia de modelos

Reconstrucción desde los manifiestos originales `docs/models/*.json`, notas de inventario y planes, adaptadores de `lib/model_adapters.py`, plantillas de `tools/_comfyui/` y workflows locales. No deduzco el uso solo por nombre ni equiparo pesos parecidos.

Los cuatro manifiestos contienen **49 entradas de grupo** (26 complementarias, 20 base, 1 traducción MADLAD y 2 variantes Qwen TTS 1.7B), con **48 claves distintas** porque `voice-design` aparece en dos manifiestos. La familia sigue siendo la misma, pero la variante 1.7B tiene paquete/runtime y evidencia separados. El plan contiene **110 filas de paquetes/carpetas**. En la raíz física de Descargas hay 111 directorios inmediatos: esas 110 carpetas más `merges.txt`, que no figura como paquete y queda por identificar como recurso.

Las cifras históricas usan unidades distintas: `ADAPTADORES_MODELOS_ES.md` cuenta **46 familias de integración** (31 rutas nativas y 15 ComfyUI); `DESCARGAS_COMPLETAS_CONJUNTOS_20261126.md` informa que **46 de 49 grupos** tenían referencias en alguna candidata local. Ninguna cifra quiere decir que haya 46 modelos funcionales: los grupos de manifiesto, las filas de paquetes y las familias de adaptadores no son conjuntos equivalentes.

## Inventario de propósito

| Inventario | Familia/paquete | Qué función se quería habilitar | Ruta de integración | Estado de trabajo |
|---|---|---|---|---|
| Base | `wan` — Wan2.2 14B T2V/I2V y 5B | Incluye ambos pares de difusión, cuatro LoRAs correctas, dos VAEs y el encoder compartido. No repetir archivos ya completos. | ComfyUI/workflow | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Base | `cosmos` — Cosmos 1.0 Video2World | Mantener la descarga anterior. Conversión pendiente de trazabilidad documental; no confundir con Predict2. | ComfyUI/workflow | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `ltx-legacy` — LTX-Video 0.9.8 y T5 compartido | Comparación de familia heredada. Condiciones económicas LTX. El T5 se reutiliza en Mochi; no lo borres. | ComfyUI/workflow | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `mochi` — Mochi 1 Preview | Seleccionada variante BF16 para evaluar calidad. Reutiliza el T5 del grupo anterior. Equipo potente; no certificado en laptop8GB. | ComfyUI/workflow | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Base | `cogvideo` — CogVideoX 2B | Conservar carpeta completa de este conjunto, índices y tokenizer. No colocar las piezas juntas en diffusion_models ni renombrarlas. | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `kandinsky` — Kandinsky 5 Lite SFT 5s | El modelo MIT necesita además VAE Hunyuan, Qwen-VL y CLIP. Sus licencias se revisan aparte. Rutas originales conservadas para preparar el motor oficial. | ComfyUI/workflow | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `longcat` — LongCat-Video | Base y sus dos LoRAs oficiales, encoder, tokenizer y VAE. Preservar toda la estructura. | Nativo | Runtime original Linux/WSL; dependencias y conversión deben verificarse. |
| Base | `longcat-avatar` — LongCat-Video-Avatar | Incluye variantes single/multi y auxiliares publicados en este repo. También requiere el grupo LongCat-Video base. No se ha aprobado toda dependencia para reventa. | Nativo | Runtime y piezas base LongCat compartidas; preparar single/multi explícitamente. |
| Base | `magihuman` — daVinci-MagiHuman | Incluye base, distilled, superresolución540/1080 y TurboVAE. El config oficial exige además T5Gemma y Stable Audio Open: acceso/licencias condicionados. No es aún un stack comercial aprobado sin condiciones. | Nativo | Índice/fragmentos y dependencias; acceso/licencias/stack por resolver. |
| Base | `ltx23` — LTX-2.3, seis flujos nativos | Checkpoint dev/distilled FP8, LoRAs de aceleración/control/identidad, encoder Gemma y geometría. Términos LTX, Gemma y modelos auxiliares independientes; no aceptar licencias automáticamente. | ComfyUI/workflow | Workflows descargados; faltan VAEs/proyección compatibles. |
| Base | `ltx25` — LTX-2.5 T2V/I2V/FLF y preparación DFR | Repositorio gated: iniciar sesión y aceptar personalmente la licencia. Incluye dos variantes int8 para comparación; encoder Gemma4, duración, VAEs y mejoras. DFR necesita un flujo específico; no basta cargar los pesos. | ComfyUI/workflow | Transformadores BF16/NVFP4 presentes; VAE/upscaler/encoder Comfy faltan o difieren. |
| Base | `hunyuan15` — HunyuanVideo 1.5, preparación480p | Modelos distintos T2V e I2V y aceleración. Tencent Community, restricciones territoriales y otras condiciones. No garantiza rendimiento8GB. | ComfyUI/workflow | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Base | `framepack` — FramePack I2V | Preparar motor original:3piezas del modelo más encoders, tokenizers, VAE y visión. Pesos derivadosHunyuan/LLama y demás licencias pendientes de aprobación comercial. No descargar todo Hunyuan, solo auxiliares listados. | Nativo | Requiere runtime original y varios componentes; no equivale a cargar una plantilla. |
| Base | `h3` — MiniMax H3 FL2VA y Ref2VA | Condicionado por licenciaH3 y territorio; aquí México. INT8convrot compatible con ruta Comfy seleccionada; no se elige difusiónNVFP4 que exige otro perfil de GPU. Context-IR/2K oficial no está incluido localmente. | ComfyUI/workflow | Licencia/territorio y auxiliares; adopción bloqueada en informe H3. |
| Base | `qwen-image` — Qwen-Image y Qwen-Image-Edit | Primeras versiones investigadas, FP8; encoder/VAE compartidos. No son archivos para versiones2512/2511; deben coincidir con las plantillas. | ComfyUI/workflow | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Base | `flux-klein` — FLUX.2 klein4B distilled | 4B Apache; no9B niFLUXdev. Encoder qwen3_4b compartido con Z-Image; VAEflux2 distinto de ae.safetensors. | ComfyUI/workflow | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `z-image` — Z-Image-Turbo | ModeloBF16 del flujo nativo. Comparte el qwen3_4b de klein; el VAEae es diferente del VAEflux2. | ComfyUI/workflow | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `kokoro` — Kokoro82M, voces incluidas | Carpeta completa; incluye voces españolas ef_dora, em_alex y em_santa. Licencias de voces deben acompañar la instalación. | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `qwen-tts` — Qwen3-TTS0.6B Base | Conservar model.safetensors y speech_tokenizer/model.safetensors en sus carpetas distintas. No proporciona por sí solo la función VoiceDesign de otro checkpoint. | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Base | `acestep` — ACE-Step1.5 | Conservar turbo, LM, encoder y VAE en sus respectivas carpetas; no mezclar con ACE-Step v1. | ComfyUI/workflow | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `qwen-edit` — Comfy-Org/Qwen-Image-Edit | Edición de imágenes; comunicado, sin verificar en discos | ComfyUI/workflow | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Complementarios | `faster-whisper` — Systran/faster-whisper-large-v3 | Transcripción multilingüe; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `chatterbox` — ResembleAI/chatterbox | Voz multilingüe, incluido español; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `cosyvoice` — FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | Voz multilingüe, incluido español; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `depth` — depth-anything/Depth-Anything-V2-Small | Mapas de profundidad; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `qwen3` — Qwen/Qwen3-8B | Director y guiones locales; español prioritario; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `qwen-vl` — Qwen/Qwen3-VL-8B-Instruct | Comprensión visual y revisión; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `wan-vace` — alibaba-pai/Wan2.2-VACE-Fun-A14B | Edición y control de vídeo; comunicado, sin verificar en discos | ComfyUI/workflow | High/Low discrepantes en histórico; conservar ambas, falta High correcto. |
| Complementarios | `wan-camera` — alibaba-pai/Wan2.2-Fun-A14B-Control-Camera | Control de cámara; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `aligner` — Qwen/Qwen3-ForcedAligner-0.6B | Tiempos por palabra para subtítulos; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `birefnet` — ZhengPeng7/BiRefNet | Separación de fondo; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `grounding-dino` — IDEA-Research/grounding-dino-base | Detección guiada por texto; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `florence` — microsoft/Florence-2-large | OCR y descripciones de imágenes; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `siglip` — google/siglip2-base-patch16-224 | Correspondencia texto-imagen; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `m2m100` — facebook/m2m100_418M | Traducción, incluido español; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `parakeet` — nvidia/parakeet-tdt-0.6b-v3 | Transcripción alternativa multilingüe; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `smolvlm` — HuggingFaceTB/SmolVLM2-2.2B-Instruct | Comprensión visual alternativa; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `wan-control` — alibaba-pai/Wan2.2-Fun-A14B-Control | Control por pose, contorno y profundidad; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `wan-s2v` — Wan-AI/Wan2.2-S2V-14B | Imagen y audio a vídeo; el adaptador local llama al script original fijado en `runtime_sources.json` | Nativo | El paquete local incluye cuatro shards y Wav2Vec2 English; ruta nativa implementada, runtime e inferencia aún sin probar. La plantilla Comfy espera otro repack y encoder; no duplicar ni renombrar los originales. |
| Complementarios | `voice-design` — Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign | Diseño de voces por descripción; español e inglés; comunicado, sin verificar en discos | Nativo | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Complementarios | `dwpose` — yzd-v/DWPose | Poses de cuerpo, manos y rostro; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `lama` — smartywu/big-lama | Borrado de objetos y relleno de imágenes; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `silero` — onnx-community/silero-vad | Detección de voz y silencios; comunicado, sin verificar en discos | Nativo | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Complementarios | `minilm` — sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Búsqueda semántica y comparación de textos multilingües; comunicado, sin verificar en discos | Nativo | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Complementarios | `ocr-latin` — PaddlePaddle/latin_PP-OCRv5_mobile_rec | Reconocimiento OCR latino, incluido español; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Complementarios | `ocr-det` — PaddlePaddle/PP-OCRv5_mobile_det | Detección de zonas con texto; comunicado, sin verificar en discos | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Traducción | `madlad` — google/madlad400-3b-mt | Adaptador local T5; inferencia real pendiente | Nativo | Propósito inventariado; activación y prueba de esta variante aún por cerrar. |
| Qwen TTS 1.7B | `voice-design` — Qwen3-TTS1.7B VoiceDesign | Apache-2.0; official pinned variant. VoiceDesign designs by description; Base clones authorized voice. Never substitute CustomVoice or0.6B. Offline resources and runtime must be verified before use. | Nativo | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |
| Qwen TTS 1.7B | `qwen-tts-17b-base` — Qwen3-TTS1.7B Base | Apache-2.0; official pinned variant. VoiceDesign designs by description; Base clones authorized voice. Never substitute CustomVoice or0.6B. Offline resources and runtime must be verified before use. | Nativo | Hay prueba funcional registrada (alcance concreto en catálogo o informe). |

## Cómo se agrupan dentro de Prisma Motion

El código de adaptadores confirma que los paquetes no se descargaron todos para ComfyUI:

“Nativo” significa que el proyecto tiene un adaptador/worker local de esa familia. “ComfyUI/workflow” significa que la receta requiere un grafo local; el estado de integración no equivale a una prueba aprobada.

- **Generación/edición de vídeo local:** Wan 2.2 (T2V/I2V/FLF/TI2V), Wan S2V (audio/imagen a vídeo), Wan Camera/Control/VACE (control de cámara, pose, profundidad/contorno e inpaint), Animate/Animate 2 (transferencia de movimiento/personaje), Hunyuan 1.5, LTX 2.3/2.5, MiniMax H3, Cosmos, Mochi, CogVideoX, Kandinsky, LongCat/Avatar, MagiHuman y FramePack. La diferencia entre paquete original, repack Comfy y wrapper nativo define qué workflow sirve.
- **Imagen/edición:** Qwen Image/Edit, Flux.2 Klein, Z-Image, BiRefNet, Lama, Depth, GroundingDINO, Florence, SigLIP, OCR y modelos de pose. Algunos generan; otros preparan, describen, recortan, detectan o corrigen assets.
- **Audio y habla:** ACE-Step/Stable Audio para música; MOSS y otros paquetes SFX para efectos; Kokoro, Qwen TTS, Chatterbox, CosyVoice y Piper para voz; Faster-Whisper, Parakeet y ASR para transcripción; ForcedAligner para sincronizar palabras; Silero para actividad/silencio; DeepFilter/Resemble para limpieza/separación. No son reemplazos directos: cada variante tiene una tarea.
- **Comprensión y coordinación:** Qwen3 para guion/decisiones/texto; Qwen-VL y SmolVLM para imagen/vídeo; MiniLM para búsqueda semántica; MADLAD/M2M100 para traducción. Estos apoyan al agente y los metadatos, no renderizan el vídeo.
- **3D y recursos:** Shap-E, TripoSR/TripoSG y bibliotecas descargadas aportan generación/conversión de geometría o assets para Blender/Remotion; no son checkpoints de vídeo.

## Paquetes que el plan dejó como “revisar función”

El nombre de la categoría en el plan no era la función real. Se cotejaron sus model cards locales y el inventario de cantidad; donde hay cero piezas, la función del modelo no significa que los pesos estén presentes.

| Etiqueta de carpeta | Función documentada | Presencia registrada / relación |
|---|---|---|
| `AST-AudioSet` | Clasificación de eventos/escenas acústicas a partir de audio. | Familia Audio Spectrogram Transformer; comparar con el fine-tune MIT de 10 clases antes de tratarlo como copia o sustituto. |
| `MIT--ast-finetuned-audioset-10-10-0.4593` | Clasificar audio en las clases de AudioSet mediante espectrograma. | Modelo fine-tuned concreto; distinto del checkpoint general hasta comparar revisión/config. |
| `ggml-org--Qwen3.6-35B-A3B-GGUF` | Candidato multimodal local para preguntas sobre imagen y texto, ejecutable mediante runtime GGUF compatible. | README identifica image-text-to-text; no confundir con Qwen3.5 9B de Ollama ni asumir que Studio lo integra. |
| `Qwen3-8B-GGUF` / `Qwen--Qwen3-8B` | Modelo de texto local para coordinación, guiones y razonamiento en español. | Los formatos GGUF y Transformers son variantes de distribución, no dos funciones editoriales. Verificar integración y ubicación por separado. |
| `google--t5gemma-9b-9b-ul2` | Encoder/stack de texto multimodal que requiere MagiHuman según la configuración original. | Dependencia de otro modelo, no una herramienta de usuario aislada; acceso gated y licencia separados. |
| `laion--clap-htsat-unfused` | Medir correspondencia entre una descripción y audio, útil para buscar/ordenar candidatos de música o efectos. | Modelo de similitud texto-audio; no genera sonido. |
| `LanguageBind--LanguageBind_Video_V1.5_FT` | Representar vídeo y texto en un espacio semántico común para búsqueda o comparación. | Encoder/análisis, no generador de clips. |
| `MegaDetector-V6-MIT-Compact` | Detectar animales, personas y vehículos en imágenes para revisar material de fauna/cámara trampa. | El inventario marca cero archivos; objetivo identificado, peso ausente en esa carpeta. |
| `MemorySlices--Tartan-C-T-TSKH-spring540x960-S` | Flujo óptico SEA-RAFT: estimar desplazamiento de píxeles entre fotogramas. | Componente de análisis/movimiento; no crea vídeo. |
| `OrbitalLab--mova-hrnet-keypoints-v1` | Detectar 57 puntos de la cancha de fútbol y calibrar homografía entre píxeles y coordenadas reales. | Especializado en análisis táctico/deportivo, no pose humana genérica. |
| `PekingU--rtdetr_v2_r50vd` | Detectar objetos en fotogramas con RT-DETRv2. | Detector general; complementa RF-DETR SoccerNet y Grounding DINO, no sustituye sus etiquetas/contratos automáticamente. |
| `ProGamerGov--qwen-360-diffusion` | LoRA para generar imágenes panorámicas equirectangulares 360° usando Qwen Image. | El inventario registra cero pesos; no se puede activar desde el directorio actual. |
| `Rikorose--DeepFilterNet` | Reducir ruido en voz/audio y conservar componentes de habla. | Mejora de audio, no separación por hablante ni TTS; el inventario requiere localizar el paquete/runtime correcto. |
| `smartywu--big-lama` | Inpainting para rellenar regiones borradas de una imagen. | Su familia también aparece como `lama` en el adaptador; confirmar qué copia/peso está presente. |
| `3DAIGC--LAM_audio2exp` | Convierte audio de voz en coeficientes de expresiones faciales ARKit para animar un avatar 3D LAM. | La carpeta contiene dos archivos TAR (assets y modelo streaming), aún empaquetados; precisa extraerlos y preparar su runtime Python 3.10/CUDA antes de probar. |
| `TMElyralab--MuseTalk` | Sincronización labial en tiempo real mediante inpainting latente de la boca. | Pertenece al grupo de avatar/lip-sync; necesita modelo y runtime compatibles, no solo el peso. |

Otros aliases que aparecen en el inventario se consolidan por propósito en las filas principales: `ACE-Step--Ace-Step1.5`/`ACE-Step-1.5`, las dos etiquetas BGE-M3, los repositorios repetidos de BiRefNet, Kokoro, Depth Anything, LongCat, Qwen TTS y Wan. Mantener sus rutas originales evita confundir copias, variantes o piezas con el mismo nombre.

## Lectura correcta del estado

“Está en el inventario” significa que hay evidencia de la carpeta/archivos, no que esté cargado. “Coincide el nombre” tampoco prueba formato, arquitectura, licencia o inferencia. Estado activo requiere identificar todos los componentes de la variante, conectar el runtime/nodos y completar una salida comprobable. Las discrepancias y pruebas concretas están en `COMFYUI_WORKFLOW_CATALOG.md`, `COMFYUI_WORKFLOW_ASSET_AUDIT.md`, `PLAN_ACTIVACION_MODELOS_ES.md` y los informes históricos enlazados en el inventario.

## Fuentes leídas

`docs/models/base.json`, `additional.json`, `madlad.json`, `qwen17.json`; `DESCARGAS_COMPLETAS_CONJUNTOS_20261126.md`; `ADAPTADORES_MODELOS_ES.md`; `PLAN_ACTIVACION_MODELOS_ES.md`; `LONGCAT_AVATAR_WAN_PLAN_ES.md`; `CORRECCION_MAGIHUMAN_Y_WAN_VACE_ES.md`; `EVALUACION_H3_WORKFLOW_ES.md`; `QWEN3_TTS_LOCAL_ES.md`; `AUDIO8_175_PREPARACION_ES.md`; adaptadores y preparadores locales en `lib/`; referencias de workflow en `tools/_comfyui/` y `workflows/comfyui/`.
