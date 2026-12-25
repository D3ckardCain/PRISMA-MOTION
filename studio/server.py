"""Local same-origin health bridge for Prisma Motion Studio."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import json
import os
import sys
import uuid
from pathlib import Path

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(ROOT)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from lib.media_profiles import ALL_PROFILES

VIDEO_PROFILE_LABELS = {
    "tiktok": ("TikTok", "tiktok"),
    "instagram_reels": ("Instagram Reels", "instagram_reels"),
    "facebook_reels": ("Facebook Reels", "facebook_reels"),
    "youtube_shorts": ("YouTube Shorts", "youtube_shorts"),
    "youtube_landscape": ("YouTube estándar", "youtube_landscape"),
    "instagram_feed": ("Instagram Feed", "instagram_feed"),
}

VIDEO_WORKFLOWS = [
    {
        "id": "minimax-h3-t2v-windows",
        "name": "MiniMax H3 · UHD 4K · vídeo con audio",
        "task": "Texto a vídeo",
        "file": "workflows/comfyui/video/minimax-h3/minimax-h3-t2v-api-smoke.json",
        "format": "MiniMax H3 · máster UHD 4K con refinado latente",
        "source": "Workflow local Windows",
        "models": {
            "diffusion_models": ["minimax_h3_fl2va_pruned_int8_convrot.safetensors"],
            "text_encoders": ["qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"],
            "vae": ["minimax_h3_video_vae_fp16.safetensors", "minimax_h3_audio_vae_fp32.safetensors"],
            "latent_upscale_models": ["minimax_h3_latent_upscaler_2d_conv_v1_fp16.safetensors"],
        },
    },
    {
        "id": "wan22-5b-t2v",
        "name": "Wan 2.2 · 5B · texto o imagen a vídeo",
        "task": "Texto a vídeo",
        "file": "tools/_comfyui/workflows/wan22-5b-t2v.json",
        "format": "Prompt API ComfyUI",
        "source": "Plantilla local del toolkit",
        "models": {
            "diffusion_models": ["wan2.2_ti2v_5B_fp16.safetensors"],
            "text_encoders": ["umt5_xxl_fp8_e4m3fn_scaled.safetensors"],
            "vae": ["wan2.2_vae.safetensors"],
        },
    },
    {
        "id": "wan22-t2v-4step",
        "name": "Wan 2.2 · 14B · texto a vídeo · 4 pasos",
        "task": "Texto a vídeo",
        "file": "tools/_comfyui/workflows/wan22-t2v-4step.json",
        "format": "Prompt API ComfyUI",
        "source": "Plantilla local del toolkit",
        "models": {
            "diffusion_models": ["wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors", "wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors"],
            "text_encoders": ["umt5_xxl_fp8_e4m3fn_scaled.safetensors"],
            "vae": ["wan_2.1_vae.safetensors"],
            "loras": ["wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors", "wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors"],
        },
    },
    {
        "id": "wan22-i2v-4step",
        "name": "Wan 2.2 · imagen a vídeo · 4 pasos",
        "task": "Imagen a vídeo",
        "file": "tools/_comfyui/workflows/wan22-i2v-4step.json",
        "format": "Prompt API ComfyUI",
        "source": "Plantilla local del toolkit",
        "models": {
            "diffusion_models": ["wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", "wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors"],
            "text_encoders": ["umt5_xxl_fp8_e4m3fn_scaled.safetensors"],
            "vae": ["wan_2.1_vae.safetensors"],
            "loras": ["wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", "wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors"],
        },
    },
]


def get_json(url):
    try:
        with urlopen(url, timeout=4) as response:
            if response.status != 200:
                return None
            return json.loads(response.read().decode("utf-8"))
    except (OSError, URLError, TimeoutError, ValueError):
        return None


def local_models():
    data = get_json("http://127.0.0.1:11434/api/tags") or {}
    return data.get("models", [])


def choose_model(requested, models):
    names = [item.get("name", "") for item in models]
    if requested and requested != "auto":
        if requested not in names:
            raise ValueError("El modelo seleccionado no aparece en Ollama.")
        return requested
    for candidate in ("qwen3.5:9b", "gemma4-local:latest"):
        if candidate in names:
            return candidate
    if names:
        return names[0]
    raise ValueError("Ollama no tiene modelos locales disponibles.")


def call_ollama(model, prompt, num_predict=4096, num_ctx=32768):
    active_prompt = prompt
    active_limit = num_predict
    last_content = ""
    for attempt in range(3):
        options = {"temperature": 0.25, "num_predict": active_limit}
        if num_ctx:
            options["num_ctx"] = num_ctx
        payload_data = {
            "model": model,
            "messages": [{"role": "user", "content": active_prompt}],
            "stream": False,
            "format": "json",
            "think": False,
            "keep_alive": "10m",
            "options": options,
        }
        req = Request(
            "http://127.0.0.1:11434/api/chat",
            data=json.dumps(payload_data).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(req, timeout=900) as response:
            answer = json.loads(response.read().decode("utf-8"))
        content = answer.get("message", {}).get("content", "").strip()
        last_content = content
        if not content:
            raise ValueError(f"Ollama devolvió una respuesta vacía con {model}; prueba otra vez.")
        try:
            result = json.loads(content)
            if answer.get("done_reason") != "length":
                return result
        except json.JSONDecodeError:
            pass
        if attempt < 2:
            active_limit = min(max(active_limit + 2048, int(active_limit * 1.5)), 12288)
            active_prompt += (
                "\n\nIMPORTANTE: la respuesta anterior alcanzó el límite de salida o dejó el JSON incompleto. "
                "Vuelve a generar la ficha entera, conserva todos los detalles útiles y cierra correctamente el JSON."
            )
    raise json.JSONDecodeError("Ollama volvió a cortar el JSON tras ampliar el límite de salida", last_content, max(0, len(last_content) - 1))


def mostly_english(result):
    text = " ".join(value for value in result.values() if isinstance(value, str))
    for key in ("production_steps", "source_contributions", "unresolved_questions"):
        text += " " + json.dumps(result.get(key, []), ensure_ascii=False)
    english = len(__import__("re").findall(
        r"\b(the|and|with|for|from|this|that|should|create|design|add|include|ensure|warm|gentle|animation|storyboard)\b",
        text.lower(),
    ))
    spanish = len(__import__("re").findall(
        r"\b(el|la|los|las|y|de|para|con|desde|este|esta|debe|crear|diseñar|añadir|incluir|mantener|animación|guion)\b",
        text.lower(),
    ))
    return english >= 8 and english > spanish * 1.3


def title_needs_spanish(title):
    title = str(title or "").strip().lower()
    if not title:
        return False
    spanish_markers = {
        "el", "la", "los", "las", "de", "del", "y", "con", "para", "por", "en", "un", "una", "sobre",
        "último", "última", "guerra", "combate", "presentación", "reemplazo", "plátano", "kiwi", "emú", "emúes",
    }
    english_markers = {
        "the", "and", "of", "for", "with", "from", "short", "story", "animated", "showcase", "battle", "war",
        "lonely", "tiny", "banana", "kiwi", "emu", "monk", "tiger", "lip", "gloss", "sunlit", "lanternfall",
    }
    words = set(__import__("re").findall(r"[a-záéíóúñ]+", title))
    return bool(words & english_markers) and len(words & english_markers) > len(words & spanish_markers)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        if self.path.startswith("/api/video/status?"):
            from urllib.parse import parse_qs, urlparse
            prompt_id = parse_qs(urlparse(self.path).query).get("prompt_id", [""])[0]
            if not prompt_id:
                self.send_error(400, "Falta prompt_id")
                return
            history = get_json(f"http://127.0.0.1:8188/history/{prompt_id}") or {}
            item = history.get(prompt_id)
            if not item:
                queue = get_json("http://127.0.0.1:8188/queue") or {}
                queued = any(entry[1] == prompt_id for key in ("queue_running", "queue_pending") for entry in queue.get(key, []))
                payload = {"status": "running" if queued else "waiting", "files": []}
            else:
                status = item.get("status", {})
                files = []
                for node_output in (item.get("outputs") or {}).values():
                    for media_key in ("videos", "gifs", "images"):
                        for media in node_output.get(media_key, []):
                            files.append({"filename": media.get("filename", ""), "subfolder": media.get("subfolder", ""), "type": media.get("type", "output"), "kind": media_key, "metadata": media.get("metadata", {})})
                payload = {"status": "error" if status.get("status_str") == "error" else "done" if status.get("completed") else "running", "files": files}
                if payload["status"] == "error":
                    payload["error"] = next((message[1].get("exception_message", "ComfyUI no completó el workflow.") for message in status.get("messages", []) if message[0] == "execution_error"), "ComfyUI no completó el workflow.")
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/api/video-module":
            comfy_stats = get_json("http://127.0.0.1:8188/system_stats")
            object_info = get_json("http://127.0.0.1:8188/object_info") or {}
            model_inventory = {
                folder: set(get_json(f"http://127.0.0.1:8188/models/{folder}") or [])
                for folder in ("diffusion_models", "text_encoders", "vae", "loras", "latent_upscale_models")
            } if comfy_stats else {}
            workflows = []
            for definition in VIDEO_WORKFLOWS:
                relative_file = definition["file"]
                workflow_path = Path(PROJECT_ROOT, *relative_file.split("/"))
                workflow_data = {}
                file_exists = workflow_path.is_file()
                if file_exists:
                    try:
                        workflow_data = json.loads(workflow_path.read_text(encoding="utf-8"))
                    except (OSError, json.JSONDecodeError):
                        file_exists = False
                if isinstance(workflow_data.get("nodes"), list):
                    node_types = [node.get("type", "") for node in workflow_data["nodes"]]
                    canvas_workflow = True
                else:
                    node_types = [node.get("class_type", "") for node in workflow_data.values() if isinstance(node, dict)]
                    canvas_workflow = False
                if definition["id"] == "minimax-h3-t2v-windows" and not canvas_workflow:
                    node_types.extend(("LTXVSeparateAVLatent", "MinimaxH3LatentUpscalerNode2D", "LTXVConcatAVLatent"))
                node_types = sorted({node for node in node_types if node and node != "MarkdownNote" and not (len(node) == 36 and node.count("-") == 4)})
                missing_nodes = [node for node in node_types if comfy_stats and node not in object_info]
                missing_models = [name for folder, names in definition["models"].items() for name in names if comfy_stats and name not in model_inventory.get(folder, set())]
                workflows.append({
                    "id": definition["id"], "name": definition["name"], "task": definition["task"],
                    "file": relative_file, "file_exists": file_exists, "format": definition["format"], "source": definition["source"],
                    "models": [name for names in definition["models"].values() for name in names],
                    "models_missing": missing_models, "nodes_total": len(node_types), "nodes_missing": missing_nodes,
                    "canvas_workflow": canvas_workflow,
                    "ready_to_test": bool(comfy_stats and file_exists and not missing_models and not missing_nodes),
                    "runnable": definition["id"] == "minimax-h3-t2v-windows" and not canvas_workflow,
                })
            profile_labels = {
                "tiktok": ("TikTok", "tiktok"), "instagram_reels": ("Instagram Reels", "instagram_reels"),
                "facebook_reels": ("Facebook Reels", "facebook_reels"), "youtube_shorts": ("YouTube Shorts", "youtube_shorts"),
                "youtube_landscape": ("YouTube estándar", "youtube_landscape"), "instagram_feed": ("Instagram Feed", "instagram_feed"),
            }
            profiles = []
            for key, (label, profile_name) in profile_labels.items():
                profile = ALL_PROFILES[profile_name]
                profiles.append({"id": key, "label": label, "width": profile.width, "height": profile.height,
                                 "aspect_ratio": profile.aspect_ratio.value, "fps": profile.fps,
                                 "video_codec": profile.codec, "audio_codec": profile.audio_codec})
            remotion_cli = Path(PROJECT_ROOT, "remotion-composer", "node_modules", "@remotion", "cli")
            payload = {
                "profiles": profiles,
                "workflows": workflows,
                "connections": {
                    "comfyui": {"connected": bool(comfy_stats), "version": ((comfy_stats or {}).get("system", {}) or {}).get("comfyui_version"), "node_count": len(object_info)},
                    "remotion": {"installed": remotion_cli.is_dir(), "render_connected": False},
                },
                "pipeline": [
                    {"id": "assets", "name": "ComfyUI", "description": "Genera los clips desde el workflow elegido."},
                    {"id": "compose", "name": "Remotion", "description": "Monta clips, rótulos y audio; exporta con el perfil social."},
                ],
            }
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/api/models":
            models = local_models()
            body = json.dumps({"models": [{"name": item.get("name"), "size": item.get("size")} for item in models]}).encode("utf-8")
            self.send_response(200 if models else 503)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/api/health":
            ollama_version = get_json("http://127.0.0.1:11434/api/version")
            ollama_tags = get_json("http://127.0.0.1:11434/api/tags") if ollama_version else None
            comfy = get_json("http://127.0.0.1:8188/system_stats")
            payload = {
                "ollama": {
                    "connected": bool(ollama_version),
                    "version": (ollama_version or {}).get("version"),
                    "models": len((ollama_tags or {}).get("models", [])),
                },
                "comfyui": {
                    "connected": bool(comfy),
                    "version": ((comfy or {}).get("system", {}) or {}).get("comfyui_version"),
                    "devices": (comfy or {}).get("devices", []),
                },
            }
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/video/generate":
            try:
                length = min(int(self.headers.get("Content-Length", "0")), 100000)
                data = json.loads(self.rfile.read(length).decode("utf-8"))
                if data.get("workflow_id") != "minimax-h3-t2v-windows":
                    raise ValueError("Selecciona el workflow MiniMax H3 conectado para generar desde Studio.")
                brief = str(data.get("brief", "")).strip()
                if not brief:
                    raise ValueError("La síntesis final no tiene un brief para generar.")
                profile = data.get("profile") or {}
                visual_direction = str(data.get("visual_direction", "")).strip()
                steps = data.get("production_steps", [])
                if isinstance(steps, list):
                    step_text = "\n".join(
                        f"{index + 1}. {item.get('action', '') if isinstance(item, dict) else str(item)}"
                        for index, item in enumerate(steps)
                    )
                else:
                    step_text = str(steps)
                ratio = str(profile.get("aspect_ratio", "16:9"))
                aspect = {"9:16": "vertical 9:16", "1:1": "square 1:1"}.get(ratio, "horizontal 16:9")
                generation_prompt = (
                    f"Create one polished, cinematic {aspect} video. Follow this production brief faithfully:\n"
                    f"{brief}\n\nVisual direction:\n{visual_direction or 'Cinematic natural lighting, clear subject framing, coherent motion.'}\n\n"
                    f"Ordered action and continuity requirements:\n{step_text or 'Preserve the brief and use one coherent continuous action.'}\n\n"
                    "Keep the main subject large enough to read clearly, in focus, and visually dominant. Preserve its identity,"
                    " proportions, surface markings and apparent size unless the brief explicitly changes them. Use realistic materials,"
                    " stable geometry, deliberate camera composition and smooth physically plausible motion. Make the described movement"
                    " visibly travel through the frame; do not replace travel with rotation in place or an unexplained camera zoom."
                    " Avoid cuts unless the brief explicitly asks for them. Do not invent extra story events, subjects, text, logos or watermarks."
                )
                comfy_workflow = Path(PROJECT_ROOT, "workflows", "comfyui", "video", "minimax-h3", "minimax-h3-t2v-api-smoke.json")
                prompt = json.loads(comfy_workflow.read_text(encoding="utf-8"))
                prompt["140:131"]["inputs"]["prompt"] = generation_prompt
                dimensions = {"9:16": (768, 1344), "1:1": (1024, 1024)}
                width, height = dimensions.get(ratio, (1344, 768))
                prompt["140:131"]["inputs"].update({"width": width, "height": height, "length": 124})
                prompt["140:137"]["inputs"]["value"] = 20
                target_width = 2160 if ratio in ("9:16", "1:1") else 3840
                target_height = 3840 if ratio == "9:16" else 2160
                prompt.update({
                    "141": {"class_type": "LTXVSeparateAVLatent", "inputs": {"av_latent": ["140:125", 0]}},
                    "142": {"class_type": "MinimaxH3LatentUpscalerNode2D", "inputs": {
                        "latent": ["141", 0],
                        "model_name": "minimax_h3_latent_upscaler_2d_conv_v1_fp16.safetensors",
                        "mode": {"mode": "target dimensions", "width": target_width, "height": target_height},
                        "sharpness": 2, "align": 32,
                        "temporal_chunking": {"temporal_chunking": "chunked", "chunk_frames": 32},
                        "force_unload": True, "device": "cuda", "precision": "fp16",
                    }},
                    "143": {"class_type": "LTXVConcatAVLatent", "inputs": {"video_latent": ["142", 0], "audio_latent": ["141", 1]}},
                    "144": {"class_type": "RandomNoise", "inputs": {"noise_seed": 584215}},
                    "145": {"class_type": "BasicScheduler", "inputs": {"scheduler": "simple", "steps": 40, "denoise": 0.5, "model": ["140:127", 0]}},
                    "146": {"class_type": "BasicGuider", "inputs": {"model": ["140:127", 0], "conditioning": ["140:131", 0]}},
                    "147": {"class_type": "SamplerCustomAdvanced", "inputs": {
                        "noise": ["144", 0], "guider": ["146", 0], "sampler": ["140:123", 0],
                        "sigmas": ["145", 0], "latent_image": ["143", 0],
                    }},
                    "148": {"class_type": "VAEDecode", "inputs": {"samples": ["147", 0], "vae": ["140:119", 0]}},
                    "149": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["147", 0], "vae": ["140:120", 0]}},
                })
                prompt["140:130"]["inputs"].update({"images": ["148", 0], "audio": ["149", 0]})
                prompt["92"]["inputs"]["filename_prefix"] = "prisma_motion_studio_uhd4k"
                client_id = f"prisma-studio-{uuid.uuid4().hex}"
                request = Request("http://127.0.0.1:8188/prompt", data=json.dumps({"prompt": prompt, "client_id": client_id}).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
                with urlopen(request, timeout=30) as response:
                    queued = json.loads(response.read().decode("utf-8"))
                payload = {"prompt_id": queued.get("prompt_id"), "client_id": client_id, "status": "queued", "profile": profile, "workflow": "minimax-h3-t2v-windows", "render": {"width": target_width, "height": target_height, "frames": 124, "fps": 24, "native_steps": 20, "refine_steps": 20, "upscaler": "MiniMax H3 Latent Upscaler 2D"}}
                status = 202
            except (ValueError, OSError, URLError, TimeoutError, json.JSONDecodeError) as exc:
                payload = {"error": str(exc)}
                status = 400 if isinstance(exc, ValueError) else 502
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path not in ("/api/interpret", "/api/synthesize"):
            self.send_error(404)
            return
        try:
            length = min(int(self.headers.get("Content-Length", "0")), 100000)
            request_data = json.loads(self.rfile.read(length).decode("utf-8"))
            models = local_models()
            if self.path == "/api/interpret":
                idea = str(request_data.get("idea", "")).strip()
                if not idea:
                    raise ValueError("Escribe una idea para empezar.")
                if len(idea) > 30000:
                    raise ValueError("La idea supera el límite de 30.000 caracteres.")
                model = choose_model(str(request_data.get("model", "auto")), models)
                complete_technically = bool(request_data.get("complete_technically", False))
                language_rule = (
                    "IDIOMA OBLIGATORIO: escribe en español natural de principio a fin, incluidos title, creative_brief, "
                    "visual_direction y todos los textos de production_steps. No respondas en inglés aunque el nombre del "
                    "modelo o el brief original estén en inglés. Traduce el sentido; conserva nombres propios y términos "
                    "técnicos que normalmente se usan en español.\n"
                )
                technical_rule = (
                    "MODO COMPLETAR TÉCNICAMENTE ACTIVADO: conserva sin cambios la historia, personajes, acciones, entorno y tono del usuario. "
                    "Completa únicamente decisiones técnicas útiles para producirla (por ejemplo encuadre, movimiento de cámara, iluminación, "
                    "sonido, continuidad y ritmo). No añadas objetos, personajes, sucesos ni acciones narrativas. No conviertas una suposición "
                    "en un hecho del brief: devuelve cada decisión añadida en technical_proposals como propuesta revisable, indicando el área "
                    "y la opción sugerida. Si una decisión depende de una preferencia del usuario, déjala como por definir.\n"
                    if complete_technically else
                    "MODO FIEL ACTIVADO: conserva la petición y no rellenes detalles ausentes con decisiones nuevas. Devuelve technical_proposals como lista vacía.\n"
                )
                prompt = (
                    "Eres el director de interpretación de briefs de Prisma Motion. Convierte la petición en una ficha útil "
                    "para planificar producción local. No la reduzcas a una sinopsis genérica. Conserva explícitamente los "
                    "sujetos y personajes, sus rasgos importantes, el entorno, la secuencia de acciones, la duración, el "
                    "formato, el ritmo, el estilo visual, cámara e iluminación cuando se hayan pedido, el sonido o narración, "
                    "y las condiciones de continuidad y elementos prohibidos. Si el brief incluye tiempos o escenas, consérvalos "
                    "en el resumen o los pasos.\n"
                    "No inventes proveedores, modelos, herramientas, hechos, especificaciones ni acciones que cambien la idea. "
                    "Cuando falte un dato esencial, indícalo como por definir en vez de adivinarlo. Para orientación vertical usa "
                    "9:16; para horizontal usa 16:9; nunca combines vertical con 16:9. Si no se indica orientación, no inventes "
                    "una relación de aspecto.\n" + language_rule +
                    "Devuelve solo un objeto JSON válido y completo, sin Markdown, con estas claves: title (título breve); "
                    "creative_brief (resumen completo y fiel, no una frase genérica); format (imagen, vídeo, audio o montaje, "
                    "incluyendo orientación solo si está indicada); visual_direction (paleta, luz, composición, cámara, movimiento "
                    "y acabado relevantes del brief); production_steps (4 a 6 pasos ordenados, cada uno con una acción concreta y "
                    "qué debe conservarse o comprobarse); technical_proposals (lista de hasta 5 cadenas breves con decisiones técnicas "
                    "propuestas y su área, o lista vacía si el modo está desactivado).\n" + technical_rule + "\nBrief del usuario:\n" + idea
                )
                result = call_ollama(model, prompt, num_predict=6144, num_ctx=32768)
                if model == "gemma4-local:latest" or mostly_english(result) or title_needs_spanish(result.get("title")):
                    translation_prompt = (
                        "Traduce al español natural todo el contenido textual de este objeto JSON. La respuesta anterior "
                        "está en inglés. Conserva exactamente la idea, los datos, el tono, el número y orden de pasos, y la "
                        "estructura y claves del JSON. No añadas ni quites información. Traduce también el título. Devuelve "
                        "solo JSON válido, sin Markdown.\n\nJSON:\n" + json.dumps(result, ensure_ascii=False)
                    )
                    result = call_ollama(model, translation_prompt, num_predict=6144, num_ctx=32768)
                result["model"] = model
            else:
                selected = request_data.get("projects", [])
                if not isinstance(selected, list) or len(selected) not in (2, 3):
                    raise ValueError("Selecciona dos o tres interpretaciones para compararlas.")
                if any(not isinstance(item, dict) for item in selected):
                    raise ValueError("No pude leer una de las interpretaciones seleccionadas.")
                ideas = [str(item.get("idea", "")).strip() for item in selected]
                if not ideas[0] or any(idea != ideas[0] for idea in ideas[1:]):
                    raise ValueError("Las interpretaciones seleccionadas deben venir de la misma idea original.")
                if len(ideas[0]) > 30000:
                    raise ValueError("La idea supera el límite de 30.000 caracteres.")
                base_project_id = str(request_data.get("base_project_id", ""))
                base_item = next((item for item in selected if str(item.get("id", "")) == base_project_id), None)
                if not base_item:
                    raise ValueError("Marca una interpretación seleccionada como texto base.")
                available = {item.get("name", "") for item in models}
                model = next((name for name in ("qwen3.5:9b", "openmontage-qwen3-8b:q4_k_m-local", "gemma4-local:latest") if name in available), None)
                if not model:
                    raise ValueError("No encuentro Qwen ni Gemma disponibles en Ollama para sintetizar los resultados.")
                candidates = []
                for index, item in enumerate(selected):
                    candidates.append({
                        "label": chr(65 + index),
                        "role": "TEXTO BASE: debe gobernar el resultado final" if item is base_item else "APORTE: puede añadir solo detalles compatibles",
                        "title": item.get("name", ""),
                        "creative_brief": item.get("creative_brief", ""),
                        "format": item.get("format", ""),
                        "visual_direction": item.get("visual_direction", ""),
                        "production_steps": item.get("production_steps", []),
                        "technical_proposals": item.get("technical_proposals", []),
                    })
                prompt = (
                    "Eres el editor principal de Prisma Motion. Compara dos o tres interpretaciones de una misma idea y crea una "
                    "ficha final de producción que aproveche sus mejores aportes. Escribe todo en español natural.\n"
                    "JERARQUÍA OBLIGATORIA: 1) El brief original define los límites del encargo. 2) El candidato marcado TEXTO BASE "
                    "gobierna el contenido final: conserva su enfoque, título, orden, acciones y estilo como núcleo. No lo sustituyas, "
                    "reinterpretes ni reorganices para parecerte a los otros. 3) Los candidatos APORTE solo pueden añadir precisión útil "
                    "que complemente el texto base sin contradecirlo ni desplazar sus decisiones. Si un aporte contradice al texto base, "
                    "descártalo. No agregues hechos, escenas, duraciones, formatos ni afirmaciones ausentes del brief original.\n"
                    "Aprovecha detalles compatibles de cámara, luz, emoción, continuidad, sonido y producción. Evita repetir ideas.\n"
                    "Evalúa cada candidato por fidelidad al brief, claridad visual, continuidad y utilidad para producir. No favorezcas "
                    "ninguno por su etiqueta. Devuelve una ficha final completa y accionable, pero concisa: creative_brief hasta "
                    "140 palabras, visual_direction hasta 110 palabras, 5 a 6 production_steps con una frase de acción y una de "
                    "comprobación cada uno, y una sola frase breve por source_contribution.\n"
                    "Devuelve únicamente JSON válido con claves: title, creative_brief, format, visual_direction, production_steps "
                    "(lista de objetos con action y check), source_contributions (lista con label A/B/C y contribution, una por candidato), "
                    "technical_proposals (lista de cadenas: conserva solo propuestas técnicas útiles que ya aparezcan en los candidatos, "
                    "sin añadir decisiones nuevas), y unresolved_questions (lista vacía si no queda ninguna ambigüedad importante). source_contributions debe "
                    "incluir una aportación por cada candidato recibido, no inventes candidatos ausentes.\n\n"
                    "BRIEF ORIGINAL:\n" + ideas[0] + "\n\nCANDIDATOS ANÓNIMOS (role indica la jerarquía):\n" +
                    json.dumps(candidates, ensure_ascii=False)
                )
                result = call_ollama(model, prompt, num_predict=8192, num_ctx=32768)
                if mostly_english(result) or title_needs_spanish(result.get("title")):
                    translation_prompt = (
                        "Traduce al español natural todo el contenido textual de este objeto JSON. Conserva exactamente la idea, "
                        "los datos, el tono, el número y orden de pasos, las claves, y las etiquetas A/B/C. No añadas ni quites "
                        "información. Devuelve solo JSON válido, sin Markdown.\n\nJSON:\n" + json.dumps(result, ensure_ascii=False)
                    )
                    result = call_ollama(model, translation_prompt, num_predict=8192, num_ctx=32768)
                result["model"] = model
                result["synthesis_sources"] = [item.get("model", "Modelo local") for item in selected]
                result["idea"] = ideas[0]
            result["created_at"] = __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds")
            body = json.dumps(result, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
        except json.JSONDecodeError as exc:
            print(f"Prisma Studio: Ollama devolvió JSON no válido ({model if 'model' in locals() else 'sin modelo'}): {exc}", flush=True)
            body = json.dumps({"error": "Ollama devolvió un JSON incompleto. La respuesta se cortó antes de terminar; vuelve a intentarlo."}, ensure_ascii=False).encode("utf-8")
            self.send_response(502)
        except ValueError as exc:
            print(f"Prisma Studio: interpretación no completada ({model if 'model' in locals() else 'sin modelo'}): {exc}", flush=True)
            body = json.dumps({"error": str(exc)}, ensure_ascii=False).encode("utf-8")
            self.send_response(400)
        except (HTTPError, URLError, OSError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"Prisma Studio: Ollama error ({model if 'model' in locals() else 'sin modelo'}): {exc}", flush=True)
            message = "Gemma tardó más de 7 minutos; prueba de nuevo o usa uno de los modelos Qwen." if isinstance(exc, TimeoutError) else "Ollama no pudo interpretar la idea: " + str(exc)
            body = json.dumps({"error": message}, ensure_ascii=False).encode("utf-8")
            self.send_response(502)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Prisma Motion Studio: http://127.0.0.1:4173/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 4173), Handler).serve_forever()
