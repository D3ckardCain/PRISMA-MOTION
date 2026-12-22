<div align="center">

# Prisma Motion

### Local AI production toolkit and workflow library

A local-first creative workspace for planning, generating, editing, and assembling image, audio, and video projects.

</div>

## Project direction

Prisma Motion is being shaped around a categorized production library. The goal is to let a local agent interpret a creative brief, find a suitable tested workflow, check its requirements, and help assemble the result with ComfyUI, FFmpeg, and Remotion.

Planned areas include:

- **Make something new** — clips, product films, explainers, stories, motion graphics, and 3D.
- **Change the look** — restyling and visual transformations.
- **Sound and music** — narration, sound design, music, mixing, and localization.
- **Edit and repurpose** — clip selection, beat cuts, reframing, multicamera, and social versions.
- **Fix what you shot** — stabilization, cleanup, and upscaling.

These are project goals. Workflow availability depends on the installed models, nodes, and local tools; catalog entries will distinguish tested workflows from candidates.

## Local setup

The current workstation plan uses:

- ComfyUI Portable for local workflows.
- A shared ComfyUI model library on a separate drive.
- Ollama for local language models used to plan and coordinate production.
- FFmpeg and Remotion for assembly and export.

Machine-specific paths and setup notes belong in local configuration, not in portable defaults.

## Workflow library

Each catalog entry should record its category, task, media inputs, model and node requirements, execution route, source, license, tested status, and known limitations. The agent should filter compatible workflows before choosing one and explain missing dependencies.

See [prompt and workflow research sources](PROMPT_AND_WORKFLOW_SOURCES.md).

## Development status

This repository currently contains the Prisma Motion toolkit fork and project research documents. The local-first workflow catalog is being assembled on top of that codebase; this repository does not currently ship a complete Prisma Motion application.

## License and attribution

This repository contains code derived from OpenMontage and is distributed under the GNU Affero General Public License v3.0. Preserve the existing license and copyright notices when copying, modifying, or redistributing covered files. See [LICENSE](LICENSE) and the notices in individual files.
