# Prisma Motion Workflow Library

Central catalog for local workflows. Categories describe the task and output so the agent can shortlist workflows by brief and check their requirements before use.

## ComfyUI categories

- `comfyui/inbox/`: newly collected workflows awaiting review.
- `comfyui/image/`: image generation and editing.
- `comfyui/video/text-to-video/`: text-to-video.
- `comfyui/video/image-to-video/`: image-to-video.
- `comfyui/video/video-to-video/`: video transformation and continuation.
- `comfyui/audio/`: audio generation and processing.
- `comfyui/upscaling/`: image and video upscaling.
- `comfyui/3d/`: 3D generation and processing.
- `comfyui/utility/`: helpers, loaders, and workflow utilities.

## Catalog

`catalog.yaml` is the searchable index. Each entry records the task, tags, file path, input/output types, required models, custom nodes, approximate VRAM, source/license, and review status. Update the catalog when adding a workflow. Use `bundled` for templates shipped with the project, `candidate` for unreviewed imports, and `verified` only after checking the workflow against the local ComfyUI setup.

The current built-in runtime templates remain in `tools/_comfyui/workflows/`; this catalog points to them without moving or duplicating those files.