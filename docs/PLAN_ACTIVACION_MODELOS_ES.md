# Plan maestro de activación de modelos y pesos

Revisión: 2026-12-24. Base: inventarios de `I:\PESOS\PRISMA_MOTION`, workflows organizados en `workflows\comfyui` e informes históricos del proyecto: `DESCARGAS_COMPLETAS_CONJUNTOS_20261126.md`, `ADAPTADORES_MODELOS_ES.md`, informes de Wan/VACE, LongCat, audio y evaluaciones. El histórico reportó 46/49 grupos con referencias presentes en alguna candidata local; eso no prueba que fueran autocontenidos ni funcionales. Este plan trata cada carpeta de descarga como un paquete funcional con varios componentes; los nombres de archivo repetidos no se usan para deduplicar modelos.

## Regla de cierre por paquete

La finalidad registrada para las familias y las rutas que las conectan con Prisma Motion está consolidada en [`PROPOSITO_MODELOS_Y_PAQUETES_ES.md`](PROPOSITO_MODELOS_Y_PAQUETES_ES.md). Ese documento distingue los 49 grupos de los manifiestos de las 110 etiquetas de carpeta del inventario.

Un paquete solo pasa a **ACTIVO** cuando: (1) se identifica para qué función se descargó; (2) se mapean todos sus componentes y sus carpetas; (3) se instalan o adaptan los nodos requeridos; (4) un workflow mínimo termina sin errores; (5) se inspecciona la salida; (6) se registra la ruta y el resultado. Si ya está instalado pero no probado, su estado es **PENDIENTE DE PRUEBA**, no activo.

### Studio — límites de Ollama

Studio permite ideas de hasta 30.000 caracteres y usa contexto de 32.768 tokens. Cada interpretación tiene un máximo inicial de 6.144 tokens de salida; la síntesis, 8.192. Si Ollama indica que llegó al límite o devuelve JSON incompleto, Studio reintenta hasta dos veces más, ampliando la salida hasta 12.288 tokens. El límite aplica por igual a Gemma4, Qwen3.5:9B y Qwen3.8B:Q4 según el modelo seleccionado.

## Orden de trabajo

### 0. Base de control — primero

- [x] Preservar inventarios originales de I:.
- [x] Catalogar los 57 JSON de workflows ComfyUI.
- [x] Crear pruebas API mínimas de Wan TI2V 5B y Wan T2V/I2V/FLF2V 14B. Las cuatro terminaron correctamente.
- [ ] Convertir el inventario de archivos en manifiesto por paquete: repositorio, función, piezas, origen, destino, dependencias, tamaño, estado y prueba.
- [ ] Revisar y actualizar `extra_model_paths.yaml` para que cada almacén que deba permanecer fuera de `models` esté visible.

**Incidencia CUDA de Studio (24-12-2026):** Ollama 0.40.25 registró el cierre de `llama-server` de Qwen3.5:9B durante el arranque (`CUDA error: shared object initialization failed`, salida `0xc0000409`), que la interfaz mostró como HTTP 500. Se configuró `CUDA_MODULE_LOADING=EAGER` en las variables de usuario y se reinició Ollama. La API volvió a listar los tres modelos. Se completó una fusión sintética de dos fichas en Studio con HTTP 200; la novela del usuario no se modificó ni se volvió a fusionar. Este ajuste puede añadir algo de tiempo y memoria al cargar modelos.

### 1. Vídeo principal — prioridad inmediata

1. **Wan 2.2 principal**: TI2V 5B; T2V 14B; I2V 14B; FLF2V 14B. Los cuatro smoke tests están correctos. T2V e I2V 14B completaron 49 fotogramas a 640×360 (3,06 s, 16 fps). En la prueba I2V el estadio quedó estable y el balón mantuvo su aspecto general, con pequeñas variaciones de paneles. Las pruebas siguen siendo de funcionamiento, no presets de calidad final. Salida y diagnóstico en `COMFYUI_WORKFLOW_CATALOG.md`.
2. **Wan Animate 2 Distilled**: blueprint oficial `Motion Transfer (Wan Animate 2 Distilled)` y nodo nativo `WanAnimate2ToVideo` detectados. UMT5 y CLIP Vision H ya están activos. El VAE incluido en el paquete SCAIL-2 tiene los mismos 194 tensores y valores que el Wan VAE activo, así que no hace falta duplicarlo; al preparar el flujo se usará `wan_2.1_vae.safetensors`. El único peso pendiente es `wan_animate_2_distill_int8_convrot.safetensors`, que FDM sigue descargando con extensión temporal. No tocarlo hasta que FDM cierre la descarga. El checkpoint BF16 original no carga con `UNETLoader` de ComfyUI.
3. **Wan 2.2 S2V**: paquete original HF presente (cuatro shards + encoder de audio), y worker nativo del proyecto implementado; configuración/runtime de ese worker aún ausentes. Para ComfyUI, la plantilla pide el repack FP8 `wan2.2_s2v_14B_fp8_scaled.safetensors` y el encoder `wav2vec2_large_english_fp16.safetensors`, que no aparecen en la raíz activa. No renombrar ni duplicar los pesos HF; conseguir los dos archivos repaquetados solo por la ruta FDM indicada en el catálogo, luego prueba S2V Comfy.
4. **Wan 2.2 VACE/Fun**: `Wan2.2-VACE-Fun-A14B`, `Wan2.2-Fun-A14B-Control` y `Wan2.2-Fun-A14B-Control-Camera`; integrar pesos y controles para camera, control y inpaint. Verificar la diferencia entre nombres del bundle y repack Comfy.
5. **MiniMax H3**: FL2VA, REF2VA, Qwen3-VL, VAEs de audio/vídeo. El T2V local ya completó una prueba API con audio presente (640×384, 22 fotogramas, 24 fps, 0,917 s); el grafo compilado está guardado en `workflows/comfyui/video/minimax-h3/minimax-h3-t2v-api-smoke.json`. Continúan pendientes las pruebas de I2V, continuación, R2V, referencia múltiple, sustitución de personaje y control. Resolver cada auxiliar por tipo/formato antes de pedir otra descarga.
6. **LTX-2.3**: T2V, I2V, FLF2V, IA2V, IC-LoRA e ID-LoRA. Emparejar transformadores, Gemma 3, LoRAs y upscaler presentes; localizar los VAEs/proyección actuales que faltan. No bajar el nombre antiguo del vocoder.
7. **LTX-2.5**: T2V, I2V y FLF2V. Los paquetes BF16/NVFP4 ya almacenados se revisan para compatibilidad; obtener únicamente los VAEs, encoder/proyección y upscaler que falten para el repack Comfy elegido.
8. **Hunyuan Video 1.5**: T2V e I2V 480p adaptados y probados por API. Para I2V se usó directamente el checkpoint destilado, sin LoRA adicional. Quedan las plantillas 720p y la decisión de si 720p/1080p justifica descargar los pesos que faltan.
9. **Vídeo experimental guardado**: Mochi T2V ya tiene smoke técnico correcto con sus tres pesos activos; luego medir configuración de calidad. Quedan Cosmos Video2World, FramePack, LongCat TI2V/Avatar, CogVideoX, Kandinsky 5 y SCAIL-2. En cada paquete, instalar wrapper/nodos y probar un ejemplo mínimo; no se marca como activado por tener solo pesos.

### 2. Imagen

1. Qwen Image T2I: prueba de humo correcta con los tres pesos activos; 256×256, 8 pasos. Qwen Image Edit ya realizó cambios verificables a 20 pasos; checkpoint/encoder/VAE activos. Mejorar artefactos y evaluar perfiles de calidad, sin nueva descarga.
2. Flux.2 Klein T2I y edición base; resolver equivalencias de encoder/VAE por arquitectura, no solo por nombre.
3. Z-Image Turbo.
4. ControlNet Union, Redux y adaptadores de imagen que estén en el inventario.
5. Mejoras auxiliares: Real-ESRGAN/Swin2SR, removedores de fondo (BiRefNet), segmentación SAM2, profundidad y detección. Probar cada uno como nodo o subflujo reutilizable.

### 3. Audio y voz

1. **Música**: ACE-Step 1.5 y Stable Audio Open; probar generación y exportación.
2. **Efectos**: MOSS SoundEffect; probar prompt→SFX.
3. **TTS/voz**: Kokoro-82M, CosyVoice3, Chatterbox base/turbo/multilingüe y Piper; revisar voces/idiomas disponibles y una muestra por paquete.
4. **Audio para vídeo/diálogo**: Qwen3-TTS Base, CustomVoice y VoiceDesign; integrar con Wan S2V, LTX y MiniMax donde corresponda.
5. **Transcripción y alineación**: faster-whisper large-v3, Qwen3-ASR, Qwen3 ForcedAligner, diarización pyannote y VAD Silero; comprobar español y sincronización.
6. **Mejora/separación**: DeepFilterNet, DNS Challenge, HTDemucs y Resemble Enhance; comprobar entradas/salidas antes de conectarlos a la línea de edición.

### 4. Avatar, movimiento y comprensión audiovisual

- MuseTalk y los paquetes LongCat Avatar para sincronización labial.
- DWPose, ViTPose, RT-DETR, GroundingDINO, Florence-2 y SAM2 para pose, detección, texto e interacción con vídeo.
- TransNetV2, Depth Anything, TAPNet/trackers, Optical Flow y modelos de encuadre para análisis y preparación de clips.
- Probar por separado cada familia y después sus combinaciones de avatar/control. Registrar los nodos concretos que se instalen.

### 5. 3D y recursos de escena

- Shap-E, TripoSR y TripoSG para generación/conversión 3D.
- Bibliotecas 3D, audio, geografía y técnicas que sirven de recursos para montaje; clasificar como assets de producción y no confundir con checkpoints de generación.
- Conectar los resultados con Blender/Remotion solo tras verificar el formato exportado.

## Estado confirmado hoy

- **Probado en ComfyUI**: seis flujos de generación: Wan (TI2V 5B, T2V/I2V/FLF2V 14B), Qwen Image T2I y MiniMax H3 T2V con audio. Salidas y detalles en `COMFYUI_WORKFLOW_CATALOG.md`.
- **Ollama**: Qwen3.5:9B, Gemma4 y Qwen3 8B Q4 figuran instalados. El proyecto Studio ya los utilizó para interpretar texto; no son modelos de generación audiovisual.
- **Ollama / fusión de fichas**: configuración EAGER aplicada tras registrar el fallo CUDA descrito arriba. La prueba sintética de fusión pasó con Qwen3.5:9B; falta que la persona vuelva a ejecutar la fusión de su proyecto para confirmar ese caso real.
- **MiniMax H3**: también está presente `minimax_h3_ref2va_pruned_int8_convrot.safetensors` en `I:\PESOS\PRISMA_MOTION\ComfyUI\models\diffusion_models`. R2V ya completó una prueba mínima con una imagen local de referencia (320×192, 22 fotogramas, 0,917 s); está pendiente la inspección visual de la salida. Studio ya tiene un envío inicial de Wan TI2V 5B en ejecución desde su nuevo puente API.
- **Descargado no significa activado**: los modelos en `DESCARGAS_MODELOS` y los paquetes con componentes auxiliares quedan pendientes hasta completar la prueba de paquete.

## Apéndice A — todos los paquetes del inventario de descargas

El CSV fechado 2026-12-21 contiene 110 etiquetas de carpeta para `DescargasModelos`. La cantidad de piezas es la del inventario y puede incluir componentes auxiliares; cada carpeta se conserva como unidad de función, incluso cuando otra carpeta tiene archivos con el mismo nombre. “Pendiente” significa falta completar el registro funcional/prueba, no que todo el paquete necesite descargarse otra vez.

| Área | Carpeta/paquete | Pesos inventariados | Tamaño inventariado | Estado del plan |
|---|---|---:|---:|---|| Revisar función | `3DAIGC--LAM_audio2exp` | 0 | 0.38 GiB | Pendiente de activación/verificación |
| Audio/voz | `ACE-Step--Ace-Step1.5` | 5 | 9.4 GiB | Pendiente de activación/verificación |
| Audio/voz | `ACE-Step-1.5` | 5 | 9.4 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `alibaba-pai--Wan2.2-Fun-A14B-Control` | 2 | 53.23 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `alibaba-pai--Wan2.2-Fun-A14B-Control-Camera` | 2 | 55.11 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `alibaba-pai--Wan2.2-VACE-Fun-A14B` | 4 | 65.08 GiB | Pendiente de activación/verificación |
| Revisar función | `AST-AudioSet` | 1 | 0.32 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `BAAI--bge-m3` | 4 | 2.14 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `BGE-M3` | 2 | 2.14 GiB | Pendiente de activación/verificación |
| Imagen/3D | `BiRefNet` | 1 | 0.41 GiB | Pendiente de activación/verificación |
| Imagen/3D | `caidas--swin2SR-compressed-sr-x4-48` | 1 | 0.05 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `depth-anything--Depth-Anything-V2-Small` | 1 | 0.09 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Depth-Anything-V2-Small` | 1 | 0.09 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `elya5--transnetv2` | 1 | 0.03 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `F-16-Sports` | 2 | 19.83 GiB | Pendiente de activación/verificación |
| Audio/voz | `facebook--m2m100_418M` | 2 | 1.81 GiB | Pendiente de activación/verificación |
| Audio/voz | `facebookresearch--demucs` | 0 | 0.44 GiB | Pendiente de activación/verificación |
| Audio/voz | `facebookresearch--sam2` | 4 | 1.45 GiB | Pendiente de activación/verificación |
| Audio/voz | `faster-whisper-large-v3` | 2 | 3.07 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Florence-2-Base` | 1 | 0.43 GiB | Pendiente de activación/verificación |
| Audio/voz | `FunAudioLLM--Fun-CosyVoice3-0.5B-2512` | 9 | 9.08 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `GAIR--daVinci-MagiHuman` | 47 | 201.26 GiB | Pendiente de activación/verificación |
| Revisar función | `ggml-org--Qwen3.6-35B-A3B-GGUF` | 2 | 35.21 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `google--madlad400-3b-mt` | 2 | 10.97 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `google--siglip2-base-patch16-224` | 1 | 1.43 GiB | Pendiente de activación/verificación |
| Revisar función | `google--t5gemma-9b-9b-ul2` | 10 | 37.91 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `google-deepmind--tapnet` | 1 | 2.36 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Grounding-DINO-Tiny` | 1 | 0.64 GiB | Pendiente de activación/verificación |
| Audio/voz | `hexgrad--Kokoro-82M` | 55 | 0.33 GiB | Pendiente de activación/verificación |
| Audio/voz | `HTDemucs` | 1 | 0.08 GiB | Pendiente de activación/verificación |
| Audio/voz | `HuggingFaceTB--SmolVLM2-2.2B-Instruct` | 2 | 8.37 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `hunyuanvideo-community--HunyuanVideo` | 6 | 15.14 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `IDEA-Research--grounding-dino-base` | 1 | 0.87 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `imageomics--bioclip-2` | 1 | 1.6 GiB | Pendiente de activación/verificación |
| Imagen/3D | `InstantX--Qwen-Image-ControlNet-Union` | 1 | 3.29 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `julianzu9612--RFDETR-Soccernet` | 1 | 1.46 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `kandinskylab--Kandinsky-5.0-T2V-Lite-sft-5s` | 1 | 4.26 GiB | Pendiente de activación/verificación |
| Revisar función | `laion--clap-htsat-unfused` | 1 | 0.58 GiB | Pendiente de activación/verificación |
| Revisar función | `LanguageBind--LanguageBind_Video_V1.5_FT` | 1 | 1.97 GiB | Pendiente de activación/verificación |
| Imagen/3D | `lllyasviel--flux_redux_bfl` | 1 | 0.8 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `lllyasviel--FramePackI2V_HY` | 3 | 23.98 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `LongCat-Avatar-VERIFICAR` | 6 | 79.08 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `LongCat-Video` | 0 | 0 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `LongCat-Video-Avatar` | 0 | 0 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `LTX-2.5` | 5 | 128.45 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `MADLAD400-3B-MT` | 2 | 10.97 GiB | Pendiente de activación/verificación |
| Revisar función | `MegaDetector-V6-MIT-Compact` | 0 | 0.03 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `meituan-longcat--LongCat-Video` | 15 | 77.59 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `meituan-longcat--LongCat-Video-Avatar` | 15 | 119.73 GiB | Pendiente de activación/verificación |
| Revisar función | `MemorySlices--Tartan-C-T-TSKH-spring540x960-S` | 1 | 0.03 GiB | Pendiente de activación/verificación |
| Audio/voz | `microsoft--DNS-Challenge` | 2 | 0 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `microsoft--Florence-2-large` | 1 | 1.45 GiB | Pendiente de activación/verificación |
| Revisar función | `MIT--ast-finetuned-audioset-10-10-0.4593` | 1 | 0.32 GiB | Pendiente de activación/verificación |
| Audio/voz | `nvidia--parakeet-tdt-0.6b-v3` | 1 | 2.34 GiB | Pendiente de activación/verificación |
| Audio/voz | `onnx-community--silero-vad` | 1 | 0 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `openai--clip-vit-large-patch14` | 2 | 3.19 GiB | Pendiente de activación/verificación |
| Audio/voz | `OpenMOSS-Team--MOSS-SoundEffect-v2.0` | 4 | 10.44 GiB | Pendiente de activación/verificación |
| Revisar función | `OrbitalLab--mova-hrnet-keypoints-v1` | 1 | 0.11 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `PaddlePaddle--latin_PP-OCRv5_mobile_rec` | 0 | 0.01 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `PaddlePaddle--PP-OCRv5_mobile_det` | 0 | 0 GiB | Pendiente de activación/verificación |
| Revisar función | `PekingU--rtdetr_v2_r50vd` | 1 | 0.16 GiB | Pendiente de activación/verificación |
| Audio/voz | `Piper` | 4 | 0.23 GiB | Pendiente de activación/verificación |
| Revisar función | `ProGamerGov--qwen-360-diffusion` | 0 | 0 GiB | Pendiente de activación/verificación |
| Audio/voz | `pyannote--speaker-diarization-community-1` | 2 | 0.03 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Qwen--Qwen2.5-VL-7B-Instruct` | 5 | 15.46 GiB | Pendiente de activación/verificación |
| Revisar función | `Qwen--Qwen3-8B` | 5 | 15.27 GiB | Pendiente de activación/verificación |
| Audio/voz | `Qwen--Qwen3-ASR-1.7B` | 2 | 4.38 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Qwen--Qwen3-Embedding-0.6B` | 1 | 1.12 GiB | Pendiente de activación/verificación |
| Revisar función | `Qwen--Qwen3-ForcedAligner-0.6B` | 1 | 1.71 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Qwen--Qwen3-Reranker-0.6B` | 1 | 1.11 GiB | Pendiente de activación/verificación |
| Audio/voz | `Qwen--Qwen3-TTS-12Hz-0.6B-Base` | 2 | 2.34 GiB | Pendiente de activación/verificación |
| Audio/voz | `Qwen--Qwen3-TTS-12Hz-1.7B-Base` | 2 | 4.23 GiB | Pendiente de activación/verificación |
| Audio/voz | `Qwen--Qwen3-TTS-12Hz-1.7B-CustomVoice` | 1 | 3.57 GiB | Pendiente de activación/verificación |
| Audio/voz | `Qwen--Qwen3-TTS-12Hz-1.7B-VoiceDesign` | 2 | 4.21 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Qwen--Qwen3-VL-8B-Instruct` | 4 | 16.34 GiB | Pendiente de activación/verificación |
| Revisar función | `Qwen3-8B-GGUF` | 1 | 4.68 GiB | Pendiente de activación/verificación |
| Audio/voz | `Qwen3-TTS-0.6B-Base` | 2 | 2.34 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `Qwen3-VL-8B-Instruct-GGUF` | 2 | 5.76 GiB | Pendiente de activación/verificación |
| Imagen/3D | `Real-ESRGAN` | 1 | 0.06 GiB | Pendiente de activación/verificación |
| Audio/voz | `Resemble-Enhance` | 1 | 0.66 GiB | Pendiente de activación/verificación |
| Audio/voz | `ResembleAI--chatterbox` | 4 | 2.99 GiB | Pendiente de activación/verificación |
| Audio/voz | `ResembleAI--Chatterbox-Multilingual-es-es` | 1 | 2 GiB | Pendiente de activación/verificación |
| Audio/voz | `ResembleAI--Chatterbox-Multilingual-es-mx-latam` | 2 | 2.98 GiB | Pendiente de activación/verificación |
| Audio/voz | `ResembleAI--chatterbox-turbo` | 4 | 2.78 GiB | Pendiente de activación/verificación |
| Revisar función | `Rikorose--DeepFilterNet` | 0 | 0.05 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `RT-DETRv2-R18` | 1 | 0.08 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `SAM2.1-Small` | 1 | 0.17 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `SCAIL-2` | 8 | 27.8 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2` | 2 | 0.45 GiB | Pendiente de activación/verificación |
| Imagen/3D | `Shap-E` | 4 | 3.32 GiB | Pendiente de activación/verificación |
| Audio/voz | `Silero-VAD` | 1 | 0 GiB | Pendiente de activación/verificación |
| Revisar función | `smartywu--big-lama` | 0 | 0.36 GiB | Pendiente de activación/verificación |
| Audio/voz | `stabilityai--stable-audio-open-1.0` | 8 | 14.6 GiB | Pendiente de activación/verificación |
| Audio/voz | `Systran--faster-whisper-large-v3` | 1 | 2.88 GiB | Pendiente de activación/verificación |
| Revisar función | `TMElyralab--MuseTalk` | 7 | 4.18 GiB | Pendiente de activación/verificación |
| Imagen/3D | `Toon-Tacular-Qwen` | 1 | 0.55 GiB | Pendiente de activación/verificación |
| Audio/voz | `tphakala--Perch-v2` | 1 | 0.38 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `TransNetV2` | 1 | 0.03 GiB | Pendiente de activación/verificación |
| Imagen/3D | `TripoSG` | 3 | 7.4 GiB | Pendiente de activación/verificación |
| Imagen/3D | `TripoSR` | 1 | 1.56 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `usyd-community--vitpose-plus-huge` | 1 | 3.35 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `usyd-community--vitpose-plus-small` | 1 | 0.12 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `Wan-AI--Wan2.2-Animate-2-14B` | 4 | 46.31 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `Wan-AI--Wan2.2-S2V-14B` | 5 | 31.53 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `Wan-AI--Wan2.2-TI2V-5B` | 3 | 13.23 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `Wan-VACE-High-VERIFICAR` | 2 | 42.28 GiB | Pendiente de activación/verificación |
| Visión/idioma/análisis | `yzd-v--DWPose` | 2 | 0.33 GiB | Pendiente de activación/verificación |
| Vídeo/animación | `zai-org--CogVideoX-2b` | 5 | 12.83 GiB | Pendiente de activación/verificación |
| Imagen/3D | `ZhengPeng7--BiRefNet` | 1 | 0.41 GiB | Pendiente de activación/verificación |
| Imagen/3D | `ZhengPeng7--BiRefNet-matting` | 1 | 0.82 GiB | Pendiente de activación/verificación |

## Entregable por cada sesión de activación

Actualizar `COMFYUI_WORKFLOW_CATALOG.md` y el manifiesto de modelos con: archivos que estaban, archivos movidos/copied, descargas nuevas con enlace y destino, nodos instalados, comando/API de prueba, estado, salida generada y fallo resuelto. No dejar un paquete en “listo” si la prueba no pasó.






