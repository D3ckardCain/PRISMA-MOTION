# EvaluaciÃ³n de motores de vÃ­deo #187

Fecha: 2026-11-27. RevisiÃ³n documental de fuentes oficiales y del catÃ¡logo remoto de PRISMA_MOTION. No se instalaron aplicaciones/dependencias, no se descargaron ni inspeccionaron pesos locales y no se ejecutaron inferencias.

## Resultado

No se justifica incorporar un segundo orquestador ni otro conjunto de pesos. Reutilizar las rutas locales que PRISMA_MOTION ya registra para Wan, LTX-2.5 y HunyuanVideo 1.5. No certificar ninguno de los resultados de memoria publicados por WanGP como compatibles con esta mÃ¡quina: sus cifras dependen de variantes, resoluciÃ³n, duraciÃ³n y ajustes. No activar servicios en la nube.

| Candidato / revisiÃ³n oficial fijada | Licencia relevante | Windows, offline y requisitos | Solapamiento y decisiÃ³n |
|---|---|---|---|
| [WanGP `f1fcb1e169d86abfcefe6aeb72cd670c25090456`](https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e5__), README v20.20 (2026-11-24) | La implementaciÃ³n propia usa [WanGP Community License 2.0](https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e6__): uso interno gratuito, pero restricciones a redistribuciÃ³n, SaaS/API/OEM y producto de pago sin licencia adicional. Cada modelo y dependencia conserva su licencia. | Tiene modo `--offline` que impide descargar y falla con el nombre del recurso local ausente. El README describe Windows, pero el Manager es experimental; la guÃ­a manual configura Python/PyTorch/Triton propios. El requisito depende de cada modelo; el â€œ6 GBâ€ comunitario no es una garantÃ­a oficial ni una prueba aquÃ­. | Agrupa Wan, LTX y Hunyuan en otra interfaz/cola, duplicando adaptadores, configuraciÃ³n e inventario. Ãštil como referencia documental para manejo de memoria/cola, no integrar ni instalar. |
| [Open-Sora 2.0 `7ad6a96a135feb81f755c84fb391818718f6beb2`](https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e7__), versiÃ³n de proyecto 2.0.0; [pesos oficiales](https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e8__) | CÃ³digo/repositorio Apache-2.0; revisar por separado las licencias de componentes y pesos. | La pila oficial estÃ¡ orientada a Linux/CUDA y entrenamiento/inferencia de investigaciÃ³n. Los ejemplos y benchmark principal requieren hardware NVIDIA de servidor (H100/H800); el paquete de pesos publicado incluye el modelo de 11B y componentes adicionales y ronda 69 GB. No es una ruta realista para RTX 4060 Laptop 8 GB; no se infiere que offload vuelva viable ese equipo. Sin una ruta Windows oficial validada ni prueba offline en esta instalaciÃ³n. | No se encontrÃ³ adaptador Open-Sora en el catÃ¡logo de rutas existente. Dejar como evaluaciÃ³n futura para hardware mayor; no descargar (huella del repositorio de pesos no verificada en esta tarea). |
| [HunyuanVideo original `4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e`](https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e9__) | Tencent Hunyuan Community License para cÃ³digo/pesos publicados; componentes de terceros tienen tÃ©rminos separados. | README oficial: pico mÃ­nimo 45 GB para 544Ã—960Ã—129 y 60 GB para 720Ã—1280Ã—129, GPU NVIDIA/CUDA; recomienda 80 GB. Sistema probado Linux; instrucciones Python 3.10.9. | No hay adaptador especÃ­fico del modelo original registrado. No apto para el hardware actual de 8 GB; sin trabajo de integraciÃ³n. No confundir con la ruta 1.5 existente. |
https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e1__
https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e2__

## Cambios Ãºtiles que no duplican motores

https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e3__
2. Mantener las rutas de generaciÃ³n existentes, pero etiquetar claramente recursos faltantes y bloquear descargas implÃ­citas cuando el usuario eligiÃ³ perfil offline. Este criterio complementa E01 y el contrato de disponibilidad existente; no requiere un nuevo runtime ni una instalaciÃ³n.
3. Excluir explÃ­citamente las rutas de API alojadas de la evaluaciÃ³n de costo $0. No cambiar sus configuraciones ni credenciales.

## VerificaciÃ³n documental y lÃ­mites

- AuditorÃ­a estÃ¡tica de nombres de adaptador/ruta: Wan (`wan_video.py`), LTX (`ltx_video_local.py`), Hunyuan 1.5 (`hunyuan_video.py`), plantilla `ltx25.ui.json` y `hunyuan15.ui.json`; no se encontrÃ³ ruta `open_sora` en el Ã¡rbol del catÃ¡logo consultado.
https://github.com/Tencent-Hunyuan/HunyuanVideo/tree/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e4__
- Prueba focalizada de este informe: fijaciones, licencia, distinciÃ³n entre variantes, umbrales de memoria, decisiÃ³n y lÃ­mites presentes en el texto; sin test de aplicaciÃ³n.
- No se comprobÃ³ presencia fÃ­sica, identidad/hash ni carga de ningÃºn modelo. No se ejecutÃ³ doctor, no se consultaron carpetas de descargas y no se probÃ³ rendimiento, compatibilidad visual, memoria disponible ni calidad de salida.

## AceptaciÃ³n de la evaluaciÃ³n

- [x] Versiones/revisiones y fuentes oficiales fijadas.
- [x] Costo, licencias, limitaciones Windows/offline y hardware documentados.
- [x] Solapamiento con rutas existentes diferenciado de servicios cloud.
- [x] Sin instalaciÃ³n, descarga, carga de modelo, inferencia o modificaciÃ³n de configuraciÃ³n.
- [ ] ValidaciÃ³n de rendimiento y uso real: fuera de alcance y sin autorizaciÃ³n de descarga/instalaciÃ³n en esta evaluaciÃ³n.

