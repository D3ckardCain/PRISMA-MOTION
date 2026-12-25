const pages = {home: 'Ideas', production: 'Crear vídeo', projects: 'Proyectos', library: 'Biblioteca', settings: 'Configuración'};
const storeKey = 'prisma-motion-studio-projects-v1';
const ideaDraftKey = 'prisma-motion-studio-idea-draft-v1';
const selectedProjectIds = new Set();
let selectedGroupId = null;
let baseProjectId = null;
let detailState = null;
let videoModuleData = null;
let selectedVideoWorkflowId = null;
let productionSourceRef = '';

function projectName(idea) {
  const clean = String(idea || 'Proyecto nuevo').replace(/\s+/g, ' ').trim();
  return clean.length > 64 ? `${clean.slice(0, 61).trimEnd()}…` : clean;
}
function readProjects() {
  let records;
  try { records = JSON.parse(localStorage.getItem(storeKey) || '[]'); } catch { records = []; }
  if (records.every((item) => Array.isArray(item.interpretations) && Array.isArray(item.finals))) return records;

  const groups = [];
  const byIdea = new Map();
  for (const item of records) {
    if (Array.isArray(item.interpretations) && Array.isArray(item.finals)) {
      const existing = byIdea.get(item.idea) || item;
      if (existing !== item) {
        existing.interpretations.push(...item.interpretations);
        existing.finals.push(...item.finals);
      } else groups.push(item);
      byIdea.set(item.idea, existing);
      continue;
    }
    const idea = String(item.idea || item.creative_brief || item.name || 'Proyecto nuevo').trim();
    let group = byIdea.get(idea);
    if (!group) {
      group = {id: item.id || crypto.randomUUID(), name: projectName(idea), idea, interpretations: [], finals: []};
      byIdea.set(idea, group); groups.push(group);
    }
    if (item.synthesis_sources?.length) group.finals.push(item);
    else group.interpretations.push(item);
  }
  localStorage.setItem(storeKey, JSON.stringify(groups));
  return groups;
}
const toast = (message) => { const el = document.querySelector('#toast'); el.textContent = message; el.classList.add('show'); clearTimeout(window.toastTimer); window.toastTimer = setTimeout(() => el.classList.remove('show'), 2600); };
function navigate(page) {
  document.querySelectorAll('.page').forEach((el) => el.classList.toggle('active', el.id === `page-${page}`));
  document.querySelectorAll('.nav-item').forEach((el) => el.classList.toggle('active', el.dataset.page === page));
  document.querySelector('#breadcrumb').textContent = pages[page] || 'Ideas';
  history.replaceState(null, '', `#${page}`);
  if (page === 'projects') renderProjects();
  if (page === 'production') renderVideoModule();
}
function escapeText(value) { return String(value).replace(/[&<>"']/g, (char) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char])); }
function displayModelName(name) {
  const normalized = String(name || '');
  if (normalized.startsWith('gemma4')) return 'Gemma4';
  if (normalized.toLowerCase() === 'qwen3.5:9b') return 'Qwen3.5:9B';
  if (normalized === 'openmontage-qwen3-8b:q4_k_m-local' || /^qwen3:8b/i.test(normalized)) return 'Qwen3.8B:Q4';
  return normalized;
}
function shortText(value, max = 155) {
  const text = typeof value === 'string' ? value.replace(/\s+/g, ' ').trim() : '';
  return text.length > max ? `${text.slice(0, max - 1).trimEnd()}…` : text;
}
function renderProductionStep(step) {
  if (typeof step === 'string') return escapeText(step);
  if (step && typeof step === 'object') {
    const actionKeys = ['action','task','title','step','description'];
    const checkKeys = ['check','preserve','quality_check','validation'];
    const action = actionKeys.map((key) => step[key]).find((value) => typeof value === 'string' && value.trim());
    const check = checkKeys.map((key) => step[key]).find((value) => typeof value === 'string' && value.trim());
    const extra = Object.entries(step).filter(([key, value]) => !actionKeys.includes(key) && !checkKeys.includes(key) && typeof value === 'string').map(([, value]) => value);
    return `${escapeText(action || extra.shift() || 'Paso de producción')}${check ? `<span class="step-check">${escapeText(check)}</span>` : ''}${extra.length ? `<span class="step-check">${escapeText(extra.join(' · '))}</span>` : ''}`;
  }
  return escapeText(step ?? '');
}
function renderInterpretation(item, group, selectable) {
  const checked = selectedProjectIds.has(item.id) ? 'checked' : '';
  return `<article class="interpretation-tile"><div class="tile-model"><span>${escapeText(displayModelName(item.model || 'Modelo local'))}</span><button class="delete-record" data-delete-group="${escapeText(group.id)}" data-delete-item="${escapeText(item.id)}" aria-label="Eliminar interpretación" title="Eliminar interpretación">×</button></div>${selectable ? `<div class="tile-select-controls"><label class="project-select"><input type="checkbox" data-select-project="${escapeText(item.id)}" data-group-id="${escapeText(group.id)}" ${checked}> Fusionar</label><label class="base-select"><input type="radio" name="base-${escapeText(group.id)}" data-base-project="${escapeText(item.id)}" ${baseProjectId === item.id ? 'checked' : ''} ${checked ? '' : 'disabled'}> Texto base</label></div>` : ''}<h3>${escapeText(item.name || 'Interpretación')}</h3><p class="tile-summary">${escapeText(shortText(item.creative_brief || item.idea || group.idea))}</p>${item.format ? `<span class="project-tag">${escapeText(item.format)}</span>` : ''}<button class="view-more" data-view-group="${escapeText(group.id)}" data-view-item="${escapeText(item.id)}">Ver más <span>↗</span></button></article>`;
}
function renderFinal(item, group) {
  return `<article class="interpretation-tile final-tile"><div class="tile-model"><span>✧ SÍNTESIS FINAL</span><button class="delete-record" data-delete-group="${escapeText(group.id)}" data-delete-item="${escapeText(item.id)}" data-delete-final="true" aria-label="Eliminar síntesis final" title="Eliminar síntesis final">×</button></div><small class="final-model">${escapeText(displayModelName(item.model || 'Modelo local'))}</small><h3>${escapeText(item.name || 'Interpretación fusionada')}</h3><p class="tile-summary">${escapeText(shortText(item.creative_brief || group.idea))}</p>${item.format ? `<span class="project-tag">${escapeText(item.format)}</span>` : ''}<button class="view-more" data-view-group="${escapeText(group.id)}" data-view-item="${escapeText(item.id)}" data-view-final="true">Ver más <span>↗</span></button></article>`;
}
function renderGroup(group, selectable = false) {
  const interpretations = (group.interpretations || []).slice().sort((a, b) => new Date(b.createdAt || 0) - new Date(a.createdAt || 0));
  const finals = (group.finals || []).slice().sort((a, b) => new Date(b.createdAt || 0) - new Date(a.createdAt || 0));
  return `<article class="project-group" id="project-${escapeText(group.id)}"><header class="project-group-head"><div><span class="project-group-label">PROYECTO</span><div class="project-heading-row"><h2>${escapeText(group.name || projectName(group.idea))}</h2><button class="rename-project" type="button" data-rename-group="${escapeText(group.id)}" aria-label="Editar nombre del proyecto" title="Editar nombre">✎</button></div><p>${interpretations.length} ${interpretations.length === 1 ? 'interpretación' : 'interpretaciones'} · ${finals.length ? 'síntesis final disponible' : 'sin síntesis final'}</p></div><button class="delete-project" type="button" data-delete-project="${escapeText(group.id)}" aria-label="Eliminar proyecto completo" title="Eliminar proyecto">×</button></header><div class="interpretation-stack">${finals.map((item) => renderFinal(item, group)).join('')}${interpretations.map((item) => renderInterpretation(item, group, selectable)).join('')}</div></article>`;
}
function renderRecentRow(group) {
  const item = group.finals[0] || group.interpretations[0];
  if (!item) return '';
  const isFinal = group.finals[0] === item;
  return `<article class="recent-row"><span class="recent-row-mark">${isFinal ? '✧' : '▤'}</span><div class="recent-row-copy"><b title="${escapeText(group.name)}">${escapeText(group.name)}</b><small>${group.interpretations.length} ${group.interpretations.length === 1 ? 'interpretación' : 'interpretaciones'}${isFinal ? ' · síntesis final' : ''}</small></div><button data-open-project="${escapeText(group.id)}">Abrir proyecto</button></article>`;
}
function renderProjects() {
  const groups = readProjects();
  document.querySelector('#project-count').textContent = String(groups.length);
  document.querySelector('#projects-empty').hidden = groups.length > 0;
  const query = document.querySelector('#project-search').value.trim().toLocaleLowerCase('es');
  const type = document.querySelector('#project-type').value;
  const status = document.querySelector('#project-status').value;
  const order = document.querySelector('#project-order').value;
  const filtered = groups.filter((group) => {
    const text = `${group.name} ${group.idea}`.toLocaleLowerCase('es');
    const entries = [...group.interpretations, ...group.finals];
    const normalizedFormats = entries.map((entry) => String(entry.format || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('es'));
    const typeMatch = type === 'all' || normalizedFormats.some((format) => type === 'video' ? /video|clip/.test(format) : type === 'image' ? /imagen|image|foto/.test(format) : type === 'audio' ? /audio|narracion|musica/.test(format) : /montaje|edicion|composicion/.test(format));
    const statusMatch = status === 'all' || (status === 'final' ? group.finals.length > 0 : group.finals.length === 0);
    return (!query || text.includes(query)) && typeMatch && statusMatch;
  });
  const latest = (group) => Math.max(0, ...[...group.interpretations, ...group.finals].map((item) => Date.parse(item.createdAt || '') || 0));
  filtered.sort((a, b) => order === 'oldest' ? latest(a) - latest(b) : order === 'name' ? a.name.localeCompare(b.name, 'es') : order === 'interpretations' ? b.interpretations.length - a.interpretations.length : latest(b) - latest(a));
  document.querySelector('#project-grid').innerHTML = filtered.map((group) => renderGroup(group, true)).join('');
  document.querySelector('#project-filter-empty').hidden = groups.length === 0 || filtered.length > 0;
  const recent = groups.slice().sort((a, b) => latest(b) - latest(a));
  const recentRows = recent.slice(0, 6).map(renderRecentRow).join('');
  document.querySelector('#home-recent').innerHTML = recentRows || '<p class="recent-empty">Aún no hay proyectos guardados.</p>';
  const synthButton = document.querySelector('#synthesize-projects');
  if (synthButton) synthButton.disabled = selectedProjectIds.size < 2 || selectedProjectIds.size > 3 || !baseProjectId || !selectedProjectIds.has(baseProjectId);
}
function productionFinals() {
  return readProjects().flatMap((group) => (group.finals || []).map((item) => ({group, item, ref: `${group.id}|${item.id}`})));
}
function renderVideoSourcePreview() {
  const ref = document.querySelector('#video-source').value;
  const source = productionFinals().find((entry) => entry.ref === ref);
  const preview = document.querySelector('#video-source-preview');
  if (!source) {
    preview.innerHTML = '<b>Elige una síntesis final</b><p>Las interpretaciones individuales no aparecen como fuente de vídeo.</p>';
    updateVideoPlanButton();
    return;
  }
  preview.innerHTML = `<b>${escapeText(source.item.name || source.group.name)}</b><p>${escapeText(shortText(source.item.creative_brief || source.item.idea || source.group.idea, 220))}</p>`;
  updateVideoPlanButton();
}
function renderVideoProfilePreview() {
  const profile = videoModuleData?.profiles.find((item) => item.id === document.querySelector('#video-platform').value);
  const preview = document.querySelector('#video-profile-preview');
  if (!profile) { preview.textContent = 'Elige un destino para ver el perfil de exportación.'; updateVideoPlanButton(); return; }
  preview.innerHTML = `<b>${escapeText(profile.label)}</b> · ${profile.width} × ${profile.height} · ${escapeText(profile.aspect_ratio)} · ${profile.fps} fps · H.264 + AAC`;
  updateVideoPlanButton();
}
function renderVideoWorkflows() {
  const container = document.querySelector('#video-workflows');
  const workflows = videoModuleData?.workflows || [];
  if (!workflows.length) { container.innerHTML = '<div class="workflow-loading">No se encontraron workflows de vídeo en el catálogo local.</div>'; updateVideoPlanButton(); return; }
  container.innerHTML = workflows.map((workflow) => {
    const runnable = workflow.runnable ?? workflow.id === 'minimax-h3-t2v-windows';
    const badges = [
      `<span class="workflow-badge ${workflow.ready_to_test ? 'ready' : 'pending'}">${workflow.ready_to_test ? 'Dependencias presentes · listo para generar' : 'Revisar requisitos'}</span>`,
      `<span class="workflow-badge">${escapeText(workflow.format)}</span>`,
      `<span class="workflow-badge">${workflow.models.length} modelos</span>`,
    ].join('');
    const issues = [...(workflow.models_missing || []).map((name) => `Falta peso: ${name}`), ...(workflow.nodes_missing || []).map((name) => `Falta nodo: ${name}`)];
    const note = !workflow.file_exists ? 'No se encontró el archivo local.' : issues.length ? issues.join(' · ') : runnable ? 'MiniMax H3 · máster UHD 4K · audio nativo · unos 5,2 s.' : workflow.canvas_workflow ? 'Plantilla de interfaz: requiere convertir sus nodos a la API antes de automatizarla.' : 'Dependencias presentes; falta conectar y validar el envío desde Studio.';
    return `<label class="workflow-choice"><input type="radio" name="video-workflow" value="${escapeText(workflow.id)}" ${selectedVideoWorkflowId === workflow.id ? 'checked' : ''}><span class="workflow-copy"><b>${escapeText(workflow.name)}</b><small>${escapeText(workflow.task)} · ${escapeText(workflow.source)}</small><span class="workflow-badges">${badges}</span><small>${escapeText(note)}</small></span></label>`;
  }).join('');
  updateVideoPlanButton();
}
function renderVideoConnections() {
  const connections = videoModuleData?.connections;
  if (!connections) return;
  const comfy = connections.comfyui;
  const remotion = connections.remotion;
  document.querySelector('#video-connection-state').textContent = comfy.connected ? 'Servicios locales detectados' : 'ComfyUI desconectado';
  document.querySelector('#video-connections').innerHTML = `<article class="connection-item"><span class="connection-mark">C</span><div><b>ComfyUI · ${comfy.connected ? 'conectado' : 'sin conexión'}</b><small>${comfy.connected ? `${escapeText(comfy.version || 'local')} · ${comfy.node_count} tipos de nodo disponibles` : 'Inicia ComfyUI para revisar nodos y modelos.'}</small></div></article><article class="connection-item"><span class="connection-mark">R</span><div><b>Remotion · ${remotion.installed ? 'instalado' : 'no encontrado'}</b><small>${remotion.installed ? (remotion.render_connected ? 'Render conectado desde Studio.' : 'Composer instalado; el puente de render desde Studio está pendiente.') : 'Faltan dependencias en remotion-composer.'}</small></div></article>`;
}
function updateVideoPlanButton() {
  const sourceReady = Boolean(document.querySelector('#video-source')?.value);
  const profileReady = Boolean(document.querySelector('#video-platform')?.value);
  const workflow = videoModuleData?.workflows.find((item) => item.id === selectedVideoWorkflowId);
  const button = document.querySelector('#save-video-plan');
  const runnable = Boolean(workflow?.ready_to_test && (workflow.runnable ?? workflow.id === 'minimax-h3-t2v-windows'));
  button.disabled = !(sourceReady && profileReady && runnable);
  button.title = button.disabled ? `Falta: ${[!sourceReady && 'elegir una síntesis final', !profileReady && 'elegir una red social', !runnable && 'seleccionar MiniMax H3 y revisar sus dependencias'].filter(Boolean).join(', ')}.` : '';
  if (button.disabled) document.querySelector('#video-plan-status').textContent = button.title;
}
async function renderVideoModule() {
  const sourceSelect = document.querySelector('#video-source');
  const previousRef = productionSourceRef || sourceSelect.value;
  const entries = productionFinals();
  sourceSelect.innerHTML = entries.length ? '<option value="">Selecciona una síntesis final</option>' + entries.map(({group, item, ref}) => `<option value="${escapeText(ref)}">${escapeText(group.name)} · ${escapeText(item.name || 'Síntesis final')}</option>`).join('') : '<option value="">No hay síntesis finales guardadas</option>';
  sourceSelect.value = entries.some((entry) => entry.ref === previousRef) ? previousRef : '';
  renderVideoSourcePreview();
  document.querySelector('#video-workflows').innerHTML = '<div class="workflow-loading">Revisando workflows y dependencias locales…</div>';
  try {
    const response = await fetch('/api/video-module', {cache:'no-store'});
    if (!response.ok) throw new Error('No se pudo leer el catálogo local.');
    videoModuleData = await response.json();
    if (!videoModuleData.workflows.some((item) => item.id === selectedVideoWorkflowId && item.ready_to_test && (item.runnable ?? item.id === 'minimax-h3-t2v-windows'))) {
      selectedVideoWorkflowId = videoModuleData.workflows.find((item) => item.ready_to_test && (item.runnable ?? item.id === 'minimax-h3-t2v-windows'))?.id || null;
    }
    const platform = document.querySelector('#video-platform');
    const previousPlatform = platform.value;
    platform.innerHTML = '<option value="">Selecciona la red social</option>' + videoModuleData.profiles.map((profile) => `<option value="${escapeText(profile.id)}">${escapeText(profile.label)}</option>`).join('');
    platform.value = videoModuleData.profiles.some((profile) => profile.id === previousPlatform) ? previousPlatform : '';
    renderVideoProfilePreview();
    if (!videoModuleData.workflows.some((item) => item.id === selectedVideoWorkflowId && item.ready_to_test)) selectedVideoWorkflowId = '';
    renderVideoWorkflows();
    renderVideoConnections();
  } catch (error) {
    document.querySelector('#video-workflows').innerHTML = `<div class="workflow-loading">${escapeText(error.message || 'No se pudo cargar la biblioteca de workflows.')}</div>`;
    document.querySelector('#video-connection-state').textContent = 'No se pudo revisar el módulo';
    document.querySelector('#video-connections').innerHTML = '';
    updateVideoPlanButton();
  }
}
async function saveVideoPlan() {
  const source = productionFinals().find((entry) => entry.ref === document.querySelector('#video-source').value);
  const profile = videoModuleData?.profiles.find((item) => item.id === document.querySelector('#video-platform').value);
  const workflow = videoModuleData?.workflows.find((item) => item.id === selectedVideoWorkflowId);
  if (!source || !profile || !workflow?.ready_to_test) { toast('Elige una síntesis, una red social y un workflow con dependencias presentes.'); return; }
  const button = document.querySelector('#save-video-plan');
  const status = document.querySelector('#video-plan-status');
  button.disabled = true;
  button.textContent = 'Preparando máster UHD 4K…';
  status.textContent = 'ComfyUI prepara MiniMax H3 y amplía el latente a UHD 4K por bloques. La ficha final original no se modifica.';
  const result = document.querySelector('#video-plan-result');
  result.hidden = false;
    result.textContent = 'Enviando la ficha final a MiniMax H3…';
  let progressSocket = null;
  try {
    const response = await fetch('/api/video/generate', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({workflow_id:workflow.id, brief:source.item.creative_brief || source.item.idea || source.group.idea, visual_direction:source.item.visual_direction || '', production_steps:source.item.production_steps || [], profile}), signal:AbortSignal.timeout(30000)});
    const queued = await response.json();
    if (!response.ok) throw new Error(queued.error || `ComfyUI respondió HTTP ${response.status}`);
    const key = 'prisma-motion-video-production-plans-v1';
    let plans = []; try { plans = JSON.parse(localStorage.getItem(key) || '[]'); } catch { plans = []; }
    const plan = {id:crypto.randomUUID(), prompt_id:queued.prompt_id, group_id:source.group.id, final_id:source.item.id, source_name:source.item.name || source.group.name, profile, workflow_id:workflow.id, workflow_name:workflow.name, created_at:new Date().toISOString(), stage:'queued'};
    plans.unshift(plan); localStorage.setItem(key, JSON.stringify(plans));
    result.innerHTML = `<b>En cola · ${escapeText(plan.source_name)}</b><br>${escapeText(profile.label)} · MiniMax H3 · máster UHD 4K con ampliación latente y decodificación por bloques · audio nativo · 24 fps · unos 5,2 s.<br><span class="workflow-state">ComfyUI está generando…</span>`;
    status.textContent = 'Máster enviado a MiniMax H3. Studio mostrará el avance de cada pase.';
    if (queued.client_id && 'WebSocket' in window) {
      progressSocket = new WebSocket(`ws://127.0.0.1:8188/ws?clientId=${encodeURIComponent(queued.client_id)}`);
      progressSocket.onmessage = (event) => {
        let message; try { message = JSON.parse(event.data); } catch { return; }
        const data = message.data || {};
        if (message.type === 'progress' && data.prompt_id === queued.prompt_id) {
          const step = Math.max(0, Number(data.value) || 0);
          const total = Math.max(1, Number(data.max) || 1);
          const phase = data.node === '140:125' ? 'Generación H3' : data.node === '142' ? 'Ampliación latente UHD 4K' : 'Decodificación por bloques';
          const progress = Math.round(step / total * 100);
          const liveState = result.querySelector('.workflow-state');
          if (liveState) liveState.textContent = `${phase}: paso ${step}/${total} (${progress} %)`;
          status.textContent = `${phase}: paso ${step} de ${total}. La tarea continúa en ComfyUI.`;
        } else if (message.type === 'executing' && data.prompt_id === queued.prompt_id && ['142', '148'].includes(data.node)) {
          const liveState = result.querySelector('.workflow-state');
          if (liveState) liveState.textContent = data.node === '142' ? 'Ampliando el latente a UHD 4K…' : 'Decodificando el máster por bloques…';
          status.textContent = data.node === '142' ? 'MiniMax H3 está ampliando el vídeo a UHD 4K.' : 'Se está decodificando el máster UHD por bloques para reducir el uso de VRAM.';
        }
      };
    }
    for (;;) {
      await new Promise((resolve) => setTimeout(resolve, 5000));
      const check = await fetch(`/api/video/status?prompt_id=${encodeURIComponent(queued.prompt_id)}`, {cache:'no-store'});
      const state = await check.json();
      if (state.status === 'done') {
        plan.stage = 'generated'; plan.outputs = state.files; plans[0] = plan; localStorage.setItem(key, JSON.stringify(plans));
        const media = state.files.find((file) => /\.(mp4|mov|mkv|webm|gif)$/i.test(file.filename || ''));
        const link = media ? `http://127.0.0.1:8188/view?filename=${encodeURIComponent(media.filename)}&subfolder=${encodeURIComponent(media.subfolder || '')}&type=${encodeURIComponent(media.type || 'output')}` : '';
        const meta = media?.metadata || {};
        result.innerHTML = `<b>Máster generado · ${escapeText(plan.source_name)}</b><br>${escapeText(profile.label)} · ${meta.width || '?'} × ${meta.height || '?'} · ${meta.frame_count || '?'} fotogramas · ${Number(meta.duration || 0).toFixed(1)} s${link ? `<br><a href="${link}" target="_blank" rel="noreferrer">Abrir vídeo generado ↗</a>` : ''}`;
        status.textContent = 'MiniMax H3 terminó el máster. La síntesis final original sigue intacta.';
        return;
      }
      if (state.status === 'error') throw new Error(state.error || 'ComfyUI no pudo completar la generación.');
    }
  } catch (error) {
    status.textContent = error.message || 'No se pudo completar la generación.';
    result.innerHTML = `<b>No se completó el máster</b><br>${escapeText(status.textContent)}`;
  } finally {
    if (progressSocket && progressSocket.readyState < WebSocket.CLOSING) progressSocket.close();
    button.textContent = 'Generar máster UHD 4K →';
    updateVideoPlanButton();
  }
}
function findRecord(groupId, itemId, isFinal) {
  const group = readProjects().find((item) => item.id === groupId);
  const records = isFinal ? group?.finals : group?.interpretations;
  return {group, item: records?.find((entry) => entry.id === itemId)};
}
function beginProjectRename(groupId) {
  const groups = readProjects();
  const group = groups.find((entry) => entry.id === groupId);
  const card = document.querySelector(`#project-${CSS.escape(groupId)}`);
  const row = card?.querySelector('.project-heading-row');
  if (!group || !row) return;
  const form = document.createElement('form');
  form.className = 'project-rename-form';
  const input = document.createElement('input');
  input.name = 'name'; input.value = group.name || projectName(group.idea); input.maxLength = 120; input.setAttribute('aria-label', 'Nombre del proyecto');
  const save = document.createElement('button');
  save.type = 'submit'; save.textContent = 'Guardar';
  const cancel = document.createElement('button');
  cancel.type = 'button'; cancel.textContent = 'Cancelar';
  cancel.addEventListener('click', () => renderProjects(), {once:true});
  form.append(input, save, cancel);
  row.replaceChildren(form);
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const name = input.value.trim();
    if (!name) { input.focus(); toast('Escribe un nombre para el proyecto.'); return; }
    group.name = name;
    localStorage.setItem(storeKey, JSON.stringify(groups));
    renderProjects();
    toast('Nombre del proyecto actualizado.');
  });
  input.focus(); input.select();
}
function deleteProjectGroup(groupId) {
  const groups = readProjects();
  const index = groups.findIndex((group) => group.id === groupId);
  if (index < 0) return;
  const group = groups[index];
  const interpretationCount = group.interpretations?.length || 0;
  const finalCount = group.finals?.length || 0;
  const contents = [
    `${interpretationCount} ${interpretationCount === 1 ? 'interpretación' : 'interpretaciones'}`,
    ...(finalCount ? [`${finalCount} ${finalCount === 1 ? 'síntesis final' : 'síntesis finales'}`] : []),
  ].join(' y ');
  if (!window.confirm(`¿Eliminar el proyecto «${group.name || projectName(group.idea)}» y sus ${contents}? Esta acción no se puede deshacer.`)) return;
  const removedIds = new Set([...(group.interpretations || []), ...(group.finals || [])].map((item) => item.id));
  removedIds.forEach((id) => selectedProjectIds.delete(id));
  if (selectedGroupId === groupId) { selectedGroupId = null; baseProjectId = null; selectedProjectIds.clear(); }
  if (detailState?.groupId === groupId) closeDetail();
  groups.splice(index, 1);
  localStorage.setItem(storeKey, JSON.stringify(groups));
  renderProjects();
  toast('Proyecto eliminado.');
}
function renderDetail(group, item, isFinal, editing = false) {
  const dialog = document.querySelector('#detail-dialog');
  const body = document.querySelector('#detail-body');
  document.querySelector('#detail-project-name').textContent = group.name;
  document.querySelector('#detail-title').textContent = item.name || (isFinal ? 'Síntesis final' : 'Interpretación');
  document.querySelector('#detail-model').textContent = isFinal ? `✧ Síntesis final · ${displayModelName(item.model || 'Modelo local')}` : `Interpretado por ${displayModelName(item.model || 'Modelo local')}`;
  if (editing && isFinal) {
    body.innerHTML = renderSynthesisEditor(group.id, item, true);
  } else {
    body.innerHTML = `<section class="detail-section"><h3>Brief interpretado</h3><p>${escapeText(item.creative_brief || item.idea || group.idea)}</p></section><section class="detail-section"><h3>Formato</h3><p>${escapeText(item.format || 'Por definir')}</p></section><section class="detail-section"><h3>Dirección visual</h3><p>${renderProductionStep(item.visual_direction || 'Por definir')}</p></section>${item.technical_proposals?.length ? `<section class="detail-section"><h3>Propuestas técnicas revisables</h3><ul>${item.technical_proposals.map((proposal) => `<li>${escapeText(typeof proposal === 'string' ? proposal : [proposal.area, proposal.proposal || proposal.detail].filter(Boolean).join(': '))}</li>`).join('')}</ul></section>` : ''}<section class="detail-section"><h3>Pasos de producción</h3>${item.production_steps?.length ? `<ol class="detail-steps">${item.production_steps.map((step) => `<li>${renderProductionStep(step)}</li>`).join('')}</ol>` : '<p>Por definir.</p>'}</section>${item.source_contributions?.length ? `<section class="detail-section source-section"><h3>Aportes de las interpretaciones</h3>${item.source_contributions.map((source) => `<p><b>${escapeText(displayModelName(item.synthesis_sources?.[['A','B','C'].indexOf(source.label)] || source.label || 'Resultado'))}</b><br>${escapeText(source.contribution || '')}</p>`).join('')}</section>` : ''}${item.unresolved_questions?.length ? `<section class="detail-section"><h3>Por decidir</h3><ul>${item.unresolved_questions.map((question) => `<li>${escapeText(question)}</li>`).join('')}</ul></section>` : ''}`;
  }
  const editButton = document.querySelector('#detail-edit');
  editButton.hidden = !isFinal || editing;
  editButton.textContent = 'Editar ficha';
  document.querySelector('#detail-create-video').hidden = !isFinal || editing;
  if (!dialog.open) dialog.showModal();
}
function renderSynthesisEditor(groupId, project, inDialog = false) {
  const steps = (project.production_steps || []).map((step) => typeof step === 'string' ? step : [step.action, step.check].filter(Boolean).join(' — ')).join('\n');
  const proposals = (project.technical_proposals || []).map((proposal) => typeof proposal === 'string' ? proposal : [proposal.area, proposal.proposal || proposal.detail].filter(Boolean).join(': ')).join('\n');
  return `<form class="synthesis-editor" data-synthesis-form="${escapeText(project.id)}" data-group-id="${escapeText(groupId)}" data-in-dialog="${inDialog}"><label>Título<input name="title" value="${escapeText(project.name)}" required></label><label>Brief final<textarea name="creative_brief" rows="4">${escapeText(project.creative_brief || '')}</textarea></label><label>Formato<input name="format" value="${escapeText(project.format || '')}"></label><label>Dirección visual<textarea name="visual_direction" rows="5">${escapeText(typeof project.visual_direction === 'string' ? project.visual_direction : JSON.stringify(project.visual_direction || ''))}</textarea></label><label>Propuestas técnicas <small>Una propuesta por línea</small><textarea name="technical_proposals" rows="4">${escapeText(proposals)}</textarea></label><label>Pasos de producción <small>Un paso por línea</small><textarea name="production_steps" rows="7">${escapeText(steps)}</textarea></label><div class="synthesis-editor-actions"><button class="secondary-button" type="button" data-cancel-edit="${escapeText(project.id)}">Cancelar</button><button class="primary-button" type="submit">Guardar cambios</button></div></form>`;
}
function openDetailFromButton(button) {
  const isFinal = button.dataset.viewFinal === 'true';
  const {group, item} = findRecord(button.dataset.viewGroup, button.dataset.viewItem, isFinal);
  if (!group || !item) return;
  detailState = {groupId: group.id, itemId: item.id, isFinal};
  renderDetail(group, item, isFinal);
}
function closeDetail() { document.querySelector('#detail-dialog').close(); detailState = null; }
function deleteProjectRecord(groupId, itemId, isFinal) {
  const groups = readProjects();
  const group = groups.find((entry) => entry.id === groupId);
  if (!group) return;
  const list = isFinal ? group.finals : group.interpretations;
  const item = list.find((entry) => entry.id === itemId);
  if (!item) return;
  const label = isFinal ? 'la síntesis final' : `la interpretación de ${displayModelName(item.model || 'este modelo')}`;
  if (!window.confirm(`¿Eliminar ${label} de este proyecto?`)) return;
  if (isFinal) group.finals = group.finals.filter((entry) => entry.id !== itemId);
  else group.interpretations = group.interpretations.filter((entry) => entry.id !== itemId);
  if (!group.interpretations.length && !group.finals.length) {
    const index = groups.findIndex((entry) => entry.id === groupId);
    if (index >= 0) groups.splice(index, 1);
  }
  selectedProjectIds.delete(itemId);
  if (baseProjectId === itemId) baseProjectId = [...selectedProjectIds][0] || null;
  if (!selectedProjectIds.size) selectedGroupId = null;
  localStorage.setItem(storeKey, JSON.stringify(groups));
  if (detailState?.itemId === itemId) closeDetail();
  renderProjects();
  toast(isFinal ? 'Síntesis final eliminada.' : 'Interpretación eliminada.');
}

async function createProject() {
  const input = document.querySelector('#idea');
  const idea = input.value.trim();
  if (!idea) { input.focus(); toast('Escribe una idea para empezar el proyecto.'); return; }
  const selectedModels = [...document.querySelectorAll('#model-options input[name="interpret-model"]:checked')].map((checkbox) => checkbox.value);
  if (!selectedModels.length) { toast('Marca uno o más modelos para empezar.'); document.querySelector('#model-options input')?.focus(); return; }
  const button = document.querySelector('#new-project');
  const progress = document.querySelector('#interpretation-progress');
  const errorBox = document.querySelector('#interpretation-error');
  const startedAt = Date.now();
  button.disabled = true; button.dataset.label = button.innerHTML; button.innerHTML = 'Interpretando…';
  errorBox.hidden = true; errorBox.textContent = ''; progress.hidden = false;
  let activeModelIndex = 0;
  const updateProgress = () => { const seconds = Math.floor((Date.now() - startedAt) / 1000); const modelLabel = displayModelName(selectedModels[activeModelIndex] || 'Modelo local'); progress.textContent = `${activeModelIndex + 1} de ${selectedModels.length} · ${modelLabel} · ${Math.floor(seconds / 60)} min ${String(seconds % 60).padStart(2,'0')} s`; };
  updateProgress(); const progressTimer = setInterval(updateProgress, 1000);
  const succeeded = []; const failed = [];
  try {
    for (let index = 0; index < selectedModels.length; index++) {
      activeModelIndex = index; updateProgress();
      const model = selectedModels[index];
      try {
        const completeTechnically = document.querySelector('#complete-technically').checked;
        const response = await fetch('/api/interpret', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({idea, model, complete_technically:completeTechnically}), signal:AbortSignal.timeout(440000)});
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || `Error HTTP ${response.status}`);
        const record = {id:crypto.randomUUID(), name:result.title || 'Interpretación', idea, creative_brief:result.creative_brief || idea, format:result.format || 'Por definir', visual_direction:result.visual_direction || '', production_steps:Array.isArray(result.production_steps) ? result.production_steps : [], technical_proposals:Array.isArray(result.technical_proposals) ? result.technical_proposals : [], model:result.model || model, createdAt:new Date().toISOString()};
        const groups = readProjects();
        let group = groups.find((item) => item.idea === idea);
        if (!group) { group = {id:crypto.randomUUID(), name:record.name || projectName(idea), idea, interpretations:[], finals:[]}; groups.unshift(group); }
        group.interpretations.unshift(record);
        localStorage.setItem(storeKey, JSON.stringify(groups));
        succeeded.push(displayModelName(record.model));
      } catch (error) {
        failed.push(`${displayModelName(model)}: ${error.message || 'no respondió'}`);
      }
    }
    if (succeeded.length) renderProjects();
    if (failed.length) {
      const message = `${succeeded.length} resultado(s) guardado(s). Fallaron: ${failed.join(' · ')}`;
      errorBox.textContent = message; errorBox.hidden = false; toast(message);
    } else {
      navigate('projects');
      toast(`${succeeded.length} interpretación(es) añadida(s) al proyecto.`);
    }
  } finally {
    clearInterval(progressTimer); progress.hidden = true; button.disabled = false; button.innerHTML = button.dataset.label || 'Interpretar idea <span>→</span>';
  }
}

async function synthesizeProjects() {
  const errorBox = document.querySelector('#synthesis-error');
  const progress = document.querySelector('#synthesis-progress');
  const button = document.querySelector('#synthesize-projects');
  const groups = readProjects();
  const group = groups.find((item) => item.id === selectedGroupId);
  const selected = (group?.interpretations || []).filter((item) => selectedProjectIds.has(item.id));
  errorBox.hidden = true; errorBox.textContent = '';
  if (!group || selected.length < 2 || selected.length > 3) { toast('Selecciona dos o tres interpretaciones del mismo proyecto.'); return; }
  if (!baseProjectId || !selected.some((item) => item.id === baseProjectId)) { toast('Marca una de las interpretaciones seleccionadas como texto base.'); return; }
  button.disabled = true; button.textContent = 'Fusionando…'; progress.hidden = false;
  progress.textContent = `Usando como base ${displayModelName(selected.find((item) => item.id === baseProjectId)?.model || 'la interpretación elegida')} e incorporando aportes compatibles de ${selected.length - 1} resultado(s).`;
  try {
    const response = await fetch('/api/synthesize', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({projects:selected, base_project_id:baseProjectId}), signal:AbortSignal.timeout(440000)});
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || `Error HTTP ${response.status}`);
    const final = {id:crypto.randomUUID(), name:result.title || 'Síntesis final', idea:result.idea, creative_brief:result.creative_brief || result.idea, format:result.format || 'Por definir', visual_direction:result.visual_direction || '', production_steps:Array.isArray(result.production_steps) ? result.production_steps : [], technical_proposals:Array.isArray(result.technical_proposals) ? result.technical_proposals : [], source_contributions:Array.isArray(result.source_contributions) ? result.source_contributions : [], unresolved_questions:Array.isArray(result.unresolved_questions) ? result.unresolved_questions : [], synthesis_sources:result.synthesis_sources || [], model:result.model, createdAt:new Date().toISOString()};
    group.finals.unshift(final);
    localStorage.setItem(storeKey, JSON.stringify(groups));
    selectedProjectIds.clear(); selectedGroupId = null; baseProjectId = null; renderProjects(); toast('Síntesis final añadida al proyecto.');
  } catch (error) {
    const message = error.message || 'No se pudieron comparar las interpretaciones.';
    errorBox.textContent = message; errorBox.hidden = false; toast(message);
  } finally {
    progress.hidden = true; button.textContent = 'Fusionar ✧'; button.disabled = selectedProjectIds.size < 2 || selectedProjectIds.size > 3;
  }
}

async function loadLocalModels() {
  const options = document.querySelector('#model-options');
  try {
    const response = await fetch('/api/models', {cache:'no-store'});
    if (!response.ok) throw new Error('No hay modelos');
    const data = await response.json();
    options.replaceChildren();
    for (const model of data.models || []) {
      const label = document.createElement('label'); label.className = 'model-choice';
      const checkbox = document.createElement('input'); checkbox.type = 'checkbox'; checkbox.name = 'interpret-model'; checkbox.value = model.name;
      const checkmark = document.createElement('span'); checkmark.className = 'model-checkmark'; checkmark.textContent = '✓';
      const name = document.createElement('span'); name.className = 'model-choice-name'; name.textContent = displayModelName(model.name);
      label.append(checkbox, checkmark, name); options.append(label);
    }
    if ((data.models || []).length) {
      const technicalMode = document.createElement('label'); technicalMode.className = 'model-choice technical-choice'; technicalMode.htmlFor = 'complete-technically'; technicalMode.title = 'Completar técnicamente sin cambiar la idea';
      technicalMode.innerHTML = '<input id="complete-technically" type="checkbox"><span class="model-checkmark">✓</span><span class="model-choice-name">Completar</span>';
      options.append(technicalMode);
      const selectAll = document.createElement('button'); selectAll.type = 'button'; selectAll.id = 'select-all-models'; selectAll.className = 'model-select-all'; selectAll.textContent = 'Seleccionar todos';
      options.append(selectAll);
      const clearIdea = document.createElement('button'); clearIdea.type = 'button'; clearIdea.id = 'clear-idea'; clearIdea.className = 'model-select-all model-clear-button'; clearIdea.textContent = 'Limpiar'; clearIdea.setAttribute('aria-label', 'Limpiar el texto de la idea');
      options.append(clearIdea);
    }
    if (!(data.models || []).length) options.innerHTML = '<span class="model-loading">Ollama no tiene modelos locales disponibles.</span>';
  } catch { options.innerHTML = '<span class="model-loading">No se pudieron cargar los modelos de Ollama.</span>'; }
}
async function testServices() {
  const ollamaBadge = document.querySelector('#ollama-status');
  const comfyBadge = document.querySelector('#comfy-status');
  for (const badge of [ollamaBadge, comfyBadge]) { badge.className = 'service-status'; badge.textContent = 'Comprobando…'; }
  try {
    const response = await fetch('/api/health', {cache: 'no-store', signal: AbortSignal.timeout(10000)});
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ollamaBadge.className = `service-status ${data.ollama.connected ? 'online' : 'offline'}`;
    ollamaBadge.textContent = data.ollama.connected ? `Conectado · ${data.ollama.version || 'Ollama'} · ${data.ollama.models} modelos` : 'No disponible';
    comfyBadge.className = `service-status ${data.comfyui.connected ? 'online' : 'offline'}`;
    const device = data.comfyui.devices?.[0]; const gpu = device?.name ? ` · ${device.name}` : '';
    comfyBadge.textContent = data.comfyui.connected ? `Conectado${data.comfyui.version ? ` · ${data.comfyui.version}` : ''}${gpu}` : 'No disponible';
  } catch { for (const badge of [ollamaBadge, comfyBadge]) { badge.className = 'service-status offline'; badge.textContent = 'No responde el puente local'; } }
}

document.querySelectorAll('[data-page]').forEach((button) => button.addEventListener('click', () => navigate(button.dataset.page)));
document.querySelector('#new-project').addEventListener('click', createProject);
const ideaInput = document.querySelector('#idea');
try { ideaInput.value = sessionStorage.getItem(ideaDraftKey) || ''; } catch {}
ideaInput.addEventListener('input', () => { try { sessionStorage.setItem(ideaDraftKey, ideaInput.value); } catch {} });
document.querySelector('#model-options').addEventListener('click', (event) => {
  if (event.target.closest('#clear-idea')) {
    ideaInput.value = '';
    try { sessionStorage.removeItem(ideaDraftKey); } catch {}
    ideaInput.focus();
    return;
  }
  const button = event.target.closest('#select-all-models');
  if (!button) return;
  const checkboxes = [...document.querySelectorAll('#model-options input[name="interpret-model"]')];
  const selectAll = checkboxes.some((checkbox) => !checkbox.checked);
  checkboxes.forEach((checkbox) => { checkbox.checked = selectAll; });
  button.textContent = selectAll ? 'Quitar selección' : 'Seleccionar todos';
});
document.querySelector('#synthesize-projects').addEventListener('click', synthesizeProjects);
document.querySelector('#idea').addEventListener('keydown', (event) => { if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') createProject(); });
document.querySelectorAll('.focus-idea').forEach((button) => button.addEventListener('click', () => { navigate('home'); document.querySelector('#idea').focus(); }));
document.querySelector('#check-services').addEventListener('click', testServices);
document.querySelectorAll('.filter-chip').forEach((button) => button.addEventListener('click', () => { document.querySelectorAll('.filter-chip').forEach((chip) => chip.classList.remove('selected')); button.classList.add('selected'); const category = button.textContent.trim().split(' ')[0]; document.querySelectorAll('.library-card').forEach((card) => { card.hidden = category !== 'Todos' && card.dataset.kind !== category; }); }));
document.querySelector('#search').addEventListener('input', (event) => { const query = event.target.value.toLocaleLowerCase('es'); document.querySelectorAll('.library-card').forEach((card) => { card.hidden = !card.textContent.toLocaleLowerCase('es').includes(query); }); });
document.querySelectorAll('.library-link').forEach((button) => button.addEventListener('click', () => toast(`${button.dataset.workflow}: ficha de compatibilidad pendiente de conectar.`)));
document.querySelector('#project-grid').addEventListener('change', (event) => {
  const baseRadio = event.target.closest('[data-base-project]');
  if (baseRadio) {
    if (baseRadio.checked && selectedProjectIds.has(baseRadio.dataset.baseProject)) baseProjectId = baseRadio.dataset.baseProject;
    renderProjects();
    return;
  }
  const checkbox = event.target.closest('[data-select-project]');
  if (!checkbox) return;
  const groupId = checkbox.dataset.groupId;
  if (checkbox.checked && selectedGroupId && selectedGroupId !== groupId) { checkbox.checked = false; toast('Compara interpretaciones dentro de un mismo proyecto.'); return; }
  if (checkbox.checked && selectedProjectIds.size >= 3) { checkbox.checked = false; toast('Puedes seleccionar como máximo tres interpretaciones.'); return; }
  if (checkbox.checked) {
    selectedGroupId = groupId;
    selectedProjectIds.add(checkbox.dataset.selectProject);
    if (!baseProjectId) baseProjectId = checkbox.dataset.selectProject;
  } else {
    selectedProjectIds.delete(checkbox.dataset.selectProject);
    if (baseProjectId === checkbox.dataset.selectProject) baseProjectId = [...selectedProjectIds][0] || null;
    if (!selectedProjectIds.size) selectedGroupId = null;
  }
  renderProjects();
});
document.addEventListener('click', (event) => {
  const renameButton = event.target.closest('[data-rename-group]');
  if (renameButton) { beginProjectRename(renameButton.dataset.renameGroup); return; }
  const deleteGroupButton = event.target.closest('[data-delete-project]');
  if (deleteGroupButton) { deleteProjectGroup(deleteGroupButton.dataset.deleteProject); return; }
  const deleteButton = event.target.closest('[data-delete-item]');
  if (deleteButton) { deleteProjectRecord(deleteButton.dataset.deleteGroup, deleteButton.dataset.deleteItem, deleteButton.dataset.deleteFinal === 'true'); return; }
  const openProject = event.target.closest('[data-open-project]');
  if (openProject) {
    document.querySelector('#project-search').value = '';
    document.querySelector('#project-type').value = 'all';
    document.querySelector('#project-status').value = 'all';
    document.querySelector('#project-order').value = 'recent';
    navigate('projects');
    const groupCard = document.querySelector(`#project-${CSS.escape(openProject.dataset.openProject)}`);
    groupCard?.scrollIntoView({behavior:'smooth', block:'center'});
    groupCard?.classList.add('recent-project-open');
    setTimeout(() => groupCard?.classList.remove('recent-project-open'), 1800);
    return;
  }
  const view = event.target.closest('[data-view-item]');
  if (view) { openDetailFromButton(view); return; }
  if (event.target.closest('#detail-close')) { closeDetail(); return; }
  if (event.target.closest('#detail-edit') && detailState?.isFinal) {
    const {group, item} = findRecord(detailState.groupId, detailState.itemId, true);
    if (group && item) renderDetail(group, item, true, true);
    return;
  }
  const cancel = event.target.closest('[data-cancel-edit]');
  if (cancel && detailState) { const {group, item} = findRecord(detailState.groupId, detailState.itemId, true); if (group && item) renderDetail(group, item, true); }
});
document.querySelector('#detail-body').addEventListener('submit', (event) => {
  const form = event.target.closest('[data-synthesis-form]');
  if (!form || !detailState) return;
  event.preventDefault();
  const groups = readProjects();
  const group = groups.find((entry) => entry.id === detailState.groupId);
  const final = group?.finals.find((entry) => entry.id === form.dataset.synthesisForm);
  if (!final) return;
  const data = new FormData(form);
  final.name = String(data.get('title') || '').trim();
  final.creative_brief = String(data.get('creative_brief') || '').trim();
  final.format = String(data.get('format') || '').trim();
  final.visual_direction = String(data.get('visual_direction') || '').trim();
  final.technical_proposals = String(data.get('technical_proposals') || '').split(/\r?\n/).map((proposal) => proposal.trim()).filter(Boolean);
  final.production_steps = String(data.get('production_steps') || '').split(/\r?\n/).map((step) => step.trim()).filter(Boolean);
  localStorage.setItem(storeKey, JSON.stringify(groups));
  renderProjects();
  renderDetail(group, final, true);
  toast('Ficha final actualizada y guardada en este equipo.');
});
document.querySelector('#detail-create-video').addEventListener('click', () => {
  if (!detailState?.isFinal) return;
  productionSourceRef = `${detailState.groupId}|${detailState.itemId}`;
  closeDetail();
  navigate('production');
});
document.querySelector('#video-source').addEventListener('change', () => { productionSourceRef = document.querySelector('#video-source').value; renderVideoSourcePreview(); });
document.querySelector('#video-platform').addEventListener('change', renderVideoProfilePreview);
document.querySelector('#video-workflows').addEventListener('change', (event) => { const input = event.target.closest('input[name="video-workflow"]'); if (input) { selectedVideoWorkflowId = input.value; updateVideoPlanButton(); } });
document.querySelector('#refresh-video-module').addEventListener('click', renderVideoModule);
document.querySelector('#save-video-plan').addEventListener('click', saveVideoPlan);
for (const control of ['#project-search', '#project-type', '#project-status', '#project-order']) {
  document.querySelector(control).addEventListener(control === '#project-search' ? 'input' : 'change', renderProjects);
}
document.querySelector('#detail-dialog').addEventListener('click', (event) => { if (event.target === event.currentTarget) closeDetail(); });
renderProjects();
loadLocalModels();
const initialPage = location.hash.slice(1); if (pages[initialPage]) navigate(initialPage);
