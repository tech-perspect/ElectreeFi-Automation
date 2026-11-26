/**
 * Playwright Automation Cockpit UI Application.
 * Handles test discovery, multi-client selection, execution triggers,
 * SSE live streaming, modal prompts for station deletion, and metrics.
 */

let currentClient = 'vida';
let allClients = [];
let allModules = [];
let isHeadless = false;
let isExecuting = false;
let sseSource = null;
let statusInterval = null;
let pendingExecutionPayload = null;

document.addEventListener('DOMContentLoaded', () => {
    initClients();
    initSSE();
    loadHistory();
    startStatusPolling();

    // Global modal dismissal on ESC key and backdrop click
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeDeleteStationModal();
            closeEnvConfigModal();
        }
    });

    ['deleteStationModal', 'envConfigModal'].forEach(id => {
        const modal = document.getElementById(id);
        if (modal) {
            modal.addEventListener('click', (e) => {
                if (e.target === modal) {
                    if (id === 'deleteStationModal') closeDeleteStationModal();
                    if (id === 'envConfigModal') closeEnvConfigModal();
                }
            });
        }
    });
});

// ----------------------------------------------------------------------
// Clients Initialization & Switching
// ----------------------------------------------------------------------
async function initClients() {
    try {
        const res = await fetch('/api/clients');
        const data = await res.json();
        if (data.success) {
            allClients = data.clients;
            currentClient = data.default || 'vida';
            renderClientTabs();
            loadTests();
        }
    } catch (e) {
        console.error('Failed to load clients:', e);
    }
}

function renderClientTabs() {
    const tabsContainer = document.getElementById('clientTabs');
    const detailsContainer = document.getElementById('clientDetails');

    tabsContainer.innerHTML = allClients.map(c => `
        <button class="client-tab-btn ${c.key === currentClient ? 'active' : ''}" onclick="selectClient('${c.key}')">
            <span>${c.name}</span>
        </button>
    `).join('');

    populateClientDropdown();

    const c = allClients.find(x => x.key === currentClient);
    if (c) {
        detailsContainer.innerHTML = `
            <span>Host: <code>${c.host}</code></span> · 
            <span>User: <code>${c.username}</code></span>
            ${c.has_captcha ? '<span style="color: var(--accent-yellow); margin-left: 0.5rem;">⚠️ reCAPTCHA Integrated</span>' : ''}
        `;
    }
}

function populateClientDropdown() {
    const sel = document.getElementById('selectClientDropdown');
    if (!sel) return;
    sel.innerHTML = allClients.map(c => `
        <option value="${c.key}" ${c.key === currentClient ? 'selected' : ''}>${c.name}</option>
    `).join('');
}

function onClientDropdownChange(clientKey) {
    selectClient(clientKey);
}

function onBrowserDropdownChange(mode) {
    isHeadless = (mode === 'headless');
}

function selectClient(clientKey) {
    if (clientKey === currentClient) return;
    currentClient = clientKey;
    renderClientTabs();
    const sel = document.getElementById('selectClientDropdown');
    if (sel) sel.value = clientKey;
    loadTests();
}

// ----------------------------------------------------------------------
// Test Discovery & Tree Rendering
// ----------------------------------------------------------------------
async function loadTests() {
    const container = document.getElementById('modulesContainer');
    container.innerHTML = '<div class="loading-state"><div class="spinner"></div><p>Scanning tests...</p></div>';

    try {
        const res = await fetch(`/api/tests?client=${encodeURIComponent(currentClient)}`);
        const data = await res.json();
        if (data.success) {
            allModules = data.modules;
            renderModules(allModules);
            renderModuleDropdown(allModules);
            updateSelectionCounters();
        }
    } catch (e) {
        container.innerHTML = `<div class="loading-state"><p style="color: var(--accent-red);">Failed to load tests: ${e.message}</p></div>`;
    }
}

function renderModules(modules) {
    const container = document.getElementById('modulesContainer');
    if (!modules || modules.length === 0) {
        container.innerHTML = '<div class="loading-state"><p>No test files discovered for this client.</p></div>';
        return;
    }

    let html = '';
    modules.forEach((mod, modIdx) => {
        const modId = `mod_${modIdx}`;
        const testsHtml = mod.tests.map(t => {
            const sevCls = t.severity === 'Critical' ? 'sev-critical' : (t.severity === 'High' ? 'sev-high' : 'sev-normal');
            return `
                <div class="test-item-card" data-name="${escapeHtml(t.name.toLowerCase())}" data-tags="${(t.tags || []).join(' ').toLowerCase()}">
                    <div class="test-item-left">
                        <input type="checkbox" class="test-checkbox" data-mod-id="${modId}" data-test-id="${escapeHtml(t.id)}" data-test-name="${escapeHtml(t.name)}" checked onchange="onTestCheckboxChange('${modId}')">
                        <div class="test-info">
                            <span class="test-title" title="${escapeHtml(t.name)}">${escapeHtml(t.name)}</span>
                            ${t.doc ? `<span class="test-doc-snippet" title="${escapeHtml(t.doc)}">${escapeHtml(t.doc)}</span>` : ''}
                        </div>
                    </div>
                    <div class="test-item-right">
                        <span class="tag-severity ${sevCls}">${t.severity}</span>
                        <button class="btn-run-single" onclick="runSingleTest('${escapeHtml(t.id)}')">▶ Run</button>
                    </div>
                </div>
            `;
        }).join('');

        html += `
            <div class="module-accordion" id="${modId}">
                <div class="module-header" onclick="toggleAccordion('${modId}', event)">
                    <div class="module-title-group">
                        <input type="checkbox" class="module-checkbox" id="chk_${modId}" checked onclick="onModuleCheckboxClick('${modId}', event)">
                        <span class="module-icon">${mod.icon}</span>
                        <span class="module-name">${mod.module_name}</span>
                        <span class="module-count-badge">${mod.tests.length} tests</span>
                    </div>
                    <div class="module-header-actions">
                        <button class="btn-mini-run" onclick="runModule('${escapeHtml(mod.file_path)}', event)">▶ Run Module</button>
                        <span class="accordion-arrow">▼</span>
                    </div>
                </div>
                <div class="module-tests-list">
                    ${testsHtml}
                </div>
            </div>
        `;
    });

    container.innerHTML = html;
}

function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function toggleAccordion(modId, event) {
    if (event.target.tagName === 'INPUT' || event.target.tagName === 'BUTTON') return;
    const el = document.getElementById(modId);
    if (el) el.classList.toggle('collapsed');
}

function toggleExpandAll() {
    const accordions = document.querySelectorAll('.module-accordion');
    const anyCollapsed = Array.from(accordions).some(a => a.classList.contains('collapsed'));
    accordions.forEach(a => a.classList.toggle('collapsed', !anyCollapsed));
    document.getElementById('btnExpandAll').innerText = anyCollapsed ? 'Collapse all' : 'Expand all';
}

// ----------------------------------------------------------------------
// Checkbox & Selection Handlers
// ----------------------------------------------------------------------
function onModuleCheckboxClick(modId, event) {
    event.stopPropagation();
    const chk = document.getElementById(`chk_${modId}`);
    const checkboxes = document.querySelectorAll(`.test-checkbox[data-mod-id="${modId}"]`);
    checkboxes.forEach(cb => { cb.checked = chk.checked; });
    updateSelectionCounters();
}

function onTestCheckboxChange(modId) {
    const checkboxes = document.querySelectorAll(`.test-checkbox[data-mod-id="${modId}"]`);
    const modChk = document.getElementById(`chk_${modId}`);
    const total = checkboxes.length;
    const checked = Array.from(checkboxes).filter(cb => cb.checked).length;

    modChk.checked = checked === total;
    modChk.indeterminate = checked > 0 && checked < total;
    updateSelectionCounters();
}

function updateSelectionCounters() {
    const all = document.querySelectorAll('.test-checkbox');
    const checked = document.querySelectorAll('.test-checkbox:checked');
    const total = all.length;
    const selCount = checked.length;

    document.getElementById('selectionCountBadge').innerText = `${selCount} of ${total} selected`;
    document.getElementById('btnRunCount').innerText = selCount;
}

function quickSelect(type) {
    const all = document.querySelectorAll('.test-checkbox');
    if (type === 'all') {
        all.forEach(cb => { cb.checked = true; });
    } else if (type === 'none') {
        all.forEach(cb => { cb.checked = false; });
    } else {
        all.forEach(cb => {
            const card = cb.closest('.test-item-card');
            const name = (card.getAttribute('data-name') || '').toLowerCase();
            const tags = (card.getAttribute('data-tags') || '').toLowerCase();
            const testId = (cb.getAttribute('data-test-id') || '').toLowerCase();
            const modId = (cb.getAttribute('data-mod-id') || '').toLowerCase();
            let match = false;
            if (type === 'onboarding') {
                match = modId.includes('onboarding') || testId.includes('complete_onboarding');
            } else if (type === 'support') {
                match = modId.includes('support') || testId.includes('support_ticket') || tags.includes('support');
            } else if (type === 'station') {
                match = (modId.includes('station') || testId.includes('charging_station')) && !modId.includes('deletion') && !testId.includes('deletion');
            } else if (type === 'login') {
                match = modId.includes('login') || testId.includes('test_login') || name.includes('authentication');
            } else if (type === 'critical') {
                match = card.querySelector('.sev-critical') !== null || card.querySelector('.sev-high') !== null || tags.includes('p0') || tags.includes('p1');
            } else if (type === 'delete') {
                match = modId.includes('deletion') || testId.includes('station_deletion');
            }
            cb.checked = match;
        });
    }

    document.querySelectorAll('.module-accordion').forEach(acc => {
        const modId = acc.id;
        const boxes = acc.querySelectorAll('.test-checkbox');
        const mchk = acc.querySelector('.module-checkbox');
        const tot = boxes.length;
        const chk = Array.from(boxes).filter(b => b.checked).length;
        if (mchk) {
            mchk.checked = chk === tot && tot > 0;
            mchk.indeterminate = chk > 0 && chk < tot;
        }
    });
    updateSelectionCounters();
}

function filterTestCards() {
    const q = document.getElementById('searchTestsInput').value.toLowerCase().trim();
    document.querySelectorAll('.module-accordion').forEach(acc => {
        let visibleCount = 0;
        acc.querySelectorAll('.test-item-card').forEach(card => {
            const name = card.getAttribute('data-name');
            const tags = card.getAttribute('data-tags');
            if (!q || name.includes(q) || tags.includes(q)) {
                card.style.display = 'flex';
                visibleCount++;
            } else {
                card.style.display = 'none';
            }
        });
        acc.style.display = (visibleCount > 0 || !q) ? 'block' : 'none';
        if (q) acc.classList.toggle('collapsed', visibleCount === 0);
    });
}

function setMode(headless) {
    isHeadless = headless;
    document.getElementById('btnModeHeadless').classList.toggle('active', headless);
    document.getElementById('btnModeVisible').classList.toggle('active', !headless);
}

// ----------------------------------------------------------------------
// Execution Trigger & Station Deletion Interceptor
// ----------------------------------------------------------------------
function isDeletionExecution(payload) {
    if (!payload) return false;
    const tests = payload.tests || [];
    const suites = payload.suites || [];

    // ONLY trigger the Station Deletion modal for genuine Station Deletion tests/suites
    const isStationDeletionTarget = (str) => {
        const s = String(str || '').toLowerCase();
        return s.includes('test_station_deletion') || 
               s.includes('delete_charging_stations') || 
               s.includes('station_deletion');
    };

    const hasDeleteTest = tests.some(isStationDeletionTarget);
    const hasDeleteSuite = suites.some(isStationDeletionTarget);
    return hasDeleteTest || hasDeleteSuite;
}

function openDeleteStationModal(payload) {
    pendingExecutionPayload = payload;
    const modal = document.getElementById('deleteStationModal');
    modal.style.display = 'flex';
    const input = document.getElementById('stationIdsInput');
    input.value = '';
    setTimeout(() => input.focus(), 100);
}

function closeDeleteStationModal() {
    document.getElementById('deleteStationModal').style.display = 'none';
    pendingExecutionPayload = null;
}

function confirmStationDelete() {
    const input = document.getElementById('stationIdsInput');
    const val = input ? input.value.trim() : '';
    if (!val) {
        alert('Please enter at least one Station ID (e.g. 552 or 300, 304, 399).');
        if (input) input.focus();
        return;
    }
    const payload = pendingExecutionPayload;
    closeDeleteStationModal();
    if (payload) {
        payload.station_ids = val;
        dispatchExecution(payload);
    }
}

async function runSelectedTests() {
    const checked = Array.from(document.querySelectorAll('.test-checkbox:checked'));
    if (checked.length === 0) {
        alert('Please select at least one test case to run.');
        return;
    }

    const testIds = checked.map(cb => cb.getAttribute('data-test-id'));
    const payload = {
        tests: testIds,
        suites: []
    };

    if (isDeletionExecution(payload) && !payload.station_ids) {
        openDeleteStationModal(payload);
        return;
    }

    await dispatchExecution(payload);
}

async function runSingleTest(testId) {
    const payload = {
        tests: [testId],
        suites: []
    };

    if (isDeletionExecution(payload) && !payload.station_ids) {
        openDeleteStationModal(payload);
        return;
    }

    await dispatchExecution(payload);
}

async function runModule(suitePath, event) {
    if (event) event.stopPropagation();
    const cleanPath = String(suitePath || '').replace(/\\/g, '/');
    const payload = {
        tests: [],
        suites: [cleanPath]
    };

    if (isDeletionExecution(payload) && !payload.station_ids) {
        openDeleteStationModal(payload);
        return;
    }

    await dispatchExecution(payload);
}

async function dispatchExecution(payload) {
    payload.client = currentClient;
    payload.headless = isHeadless;
    payload.env = document.getElementById('selectEnv').value;
    payload.tests = (payload.tests || []).map(t => String(t).replace(/\\/g, '/'));
    payload.suites = (payload.suites || []).map(s => String(s).replace(/\\/g, '/'));

    clearConsole();
    setExecutingState(true);

    try {
        const res = await fetch('/api/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const data = await res.json();
        if (!data.success) {
            alert(data.message || 'Failed to start execution.');
            setExecutingState(false);
        }
    } catch (e) {
        alert(`Error contacting runner server: ${e.message}`);
        setExecutingState(false);
    }
}

async function stopExecution() {
    if (!confirm('Are you sure you want to stop the active test execution?')) return;
    try {
        const res = await fetch('/api/stop', { method: 'POST' });
        const data = await res.json();
        if (data.success) {
            appendConsoleLine('🛑 Stop request sent to server...', 'text-red');
        }
    } catch (e) {
        console.error(e);
    }
}

function setExecutingState(running) {
    isExecuting = running;
    document.getElementById('btnRunSelected').disabled = running;
    document.getElementById('btnStopRun').disabled = !running;

    const statusTag = document.getElementById('executionStatusTag');
    if (running) {
        statusTag.className = 'status-tag status-running';
        statusTag.innerText = 'RUNNING';
    }
}

// ----------------------------------------------------------------------
// Real-time Console & Server-Sent Events (SSE)
// ----------------------------------------------------------------------
function initSSE() {
    if (sseSource) sseSource.close();
    sseSource = new EventSource('/api/stream');

    sseSource.onmessage = (event) => {
        try {
            const data = JSON.parse(event.data);
            if (data && data.log) {
                appendConsoleLine(data.log);
            }
        } catch (e) {
            // keep alive
        }
    };

    sseSource.onerror = () => {
        // reconnects automatically
    };
}

function appendConsoleLine(line, customClass = '') {
    const body = document.getElementById('terminalBody');
    const placeholder = body.querySelector('.terminal-placeholder');
    if (placeholder) placeholder.remove();

    const div = document.createElement('div');
    div.className = `terminal-line ${customClass}`;
    div.innerText = line;

    if (line.includes('PASSED') || line.includes('SUCCESS') || line.includes('[PASS]')) {
        div.style.color = '#4ade80';
    } else if (line.includes('FAILED') || line.includes('FAIL') || line.includes('[ERROR]')) {
        div.style.color = '#f87171';
        div.style.fontWeight = 'bold';
    } else if (line.includes('Executing:') || line.includes('Configuration:')) {
        div.style.color = '#38bdf8';
    } else if (line.includes('WARNING') || line.includes('[WARN]')) {
        div.style.color = '#facc15';
    }

    body.appendChild(div);

    if (document.getElementById('chkAutoScroll').checked) {
        body.scrollTop = body.scrollHeight;
    }
}

function clearConsole() {
    const body = document.getElementById('terminalBody');
    body.innerHTML = '';
}

function copyConsole() {
    const body = document.getElementById('terminalBody');
    navigator.clipboard.writeText(body.innerText).then(() => {
        alert('Console output copied to clipboard.');
    });
}

// ----------------------------------------------------------------------
// Status Polling & History
// ----------------------------------------------------------------------
function startStatusPolling() {
    if (statusInterval) clearInterval(statusInterval);
    statusInterval = setInterval(async () => {
        try {
            const res = await fetch('/api/status');
            const data = await res.json();

            document.getElementById('metricPassed').innerText = data.passed_tests || 0;
            document.getElementById('metricFailed').innerText = data.failed_tests || 0;
            
            let elapsedSec = data.duration || 0;
            if (data.is_running && data.start_time) {
                const startMs = new Date(data.start_time).getTime();
                if (!isNaN(startMs)) {
                    elapsedSec = Math.max(0, Math.floor((Date.now() - startMs) / 1000));
                }
            }
            document.getElementById('metricElapsed').innerText = `${elapsedSec}s`;
            document.getElementById('metricExitCode').innerText = data.exit_code !== undefined ? data.exit_code : '-';

            const statusTag = document.getElementById('executionStatusTag');
            if (data.is_running) {
                statusTag.className = 'status-tag status-running';
                statusTag.innerText = 'RUNNING';
            } else if (data.status === 'completed') {
                statusTag.className = 'status-tag status-completed';
                statusTag.innerText = 'PASSED';
                setExecutingState(false);
            } else if (data.status === 'failed') {
                statusTag.className = 'status-tag status-failed';
                statusTag.innerText = 'FAILED';
                setExecutingState(false);
            } else {
                statusTag.className = 'status-tag status-idle';
                statusTag.innerText = 'IDLE';
                setExecutingState(false);
            }
        } catch (e) {
            // ignore network glitch
        }
    }, 1500);
}

async function loadHistory() {
    try {
        const res = await fetch('/api/history');
        const history = await res.json();
        const tbody = document.getElementById('historyTableBody');
        if (!history || history.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center">No runs recorded yet.</td></tr>';
            return;
        }

        tbody.innerHTML = history.slice(0, 10).map(h => {
            const statusBadge = h.status === 'completed' ? '<span class="status-tag status-completed" style="font-size: 0.65rem;">PASS</span>' : '<span class="status-tag status-failed" style="font-size: 0.65rem;">FAIL</span>';
            const reportLink = h.report_file ? `<a href="/reports/${h.report_file}" target="_blank" style="color: var(--accent-blue);">View Report</a>` : '-';
            return `
                <tr>
                    <td><code>${h.run_id}</code></td>
                    <td><strong>${(h.client || '').toUpperCase()}</strong></td>
                    <td>${h.timestamp}</td>
                    <td>${h.duration}s</td>
                    <td>${statusBadge}</td>
                    <td>${reportLink}</td>
                </tr>
            `;
        }).join('');
    } catch (e) {
        console.error('Failed to load history:', e);
    }
}

function refreshTests() {
    loadTests();
    loadHistory();
}

function openLatestReport() {
    window.open('/api/report/latest', '_blank');
}

// ----------------------------------------------------------------------
// Dynamic Module Dropdown (Shows Module Test Counts)
// ----------------------------------------------------------------------
function renderModuleDropdown(modules) {
    const dropdown = document.getElementById('moduleSelectDropdown');
    if (!dropdown) return;

    let totalTests = 0;
    modules.forEach(m => { totalTests += (m.tests ? m.tests.length : 0); });

    let html = `<option value="">📂 Choose Module (Test Counts)...</option>`;
    html += `<option value="all">✨ All Modules (${totalTests} tests)</option>`;

    modules.forEach(m => {
        const count = m.tests ? m.tests.length : 0;
        html += `<option value="${m.module_id}">${m.icon} ${m.module_name} (${count} tests)</option>`;
    });

    dropdown.innerHTML = html;
}

function onModuleDropdownSelect(selectedModId) {
    if (!selectedModId) return;

    if (selectedModId === 'all') {
        quickSelect('all');
        return;
    }

    // Uncheck all test checkboxes first
    document.querySelectorAll('.test-checkbox').forEach(cb => { cb.checked = false; });
    document.querySelectorAll('.module-checkbox').forEach(cb => {
        cb.checked = false;
        cb.indeterminate = false;
    });

    // Find the module corresponding to selectedModId
    const targetMod = allModules.find(m => m.module_id === selectedModId);
    if (!targetMod) return;

    const targetIdx = allModules.indexOf(targetMod);
    const domModId = `mod_${targetIdx}`;
    const acc = document.getElementById(domModId);

    if (acc) {
        acc.classList.remove('collapsed');
        acc.scrollIntoView({ behavior: 'smooth', block: 'start' });

        const modChk = document.getElementById(`chk_${domModId}`);
        if (modChk) {
            modChk.checked = true;
            modChk.indeterminate = false;
        }

        acc.querySelectorAll('.test-checkbox').forEach(cb => { cb.checked = true; });
    }

    updateSelectionCounters();
}

// ----------------------------------------------------------------------
// Environment & Client Configuration Manager
// ----------------------------------------------------------------------
let envConfigData = {};

async function openEnvConfigModal() {
    const modal = document.getElementById('envConfigModal');
    if (!modal) return;
    modal.style.display = 'flex';
    const feedback = document.getElementById('envSaveFeedback');
    if (feedback) feedback.style.display = 'none';

    try {
        const res = await fetch('/api/config');
        const data = await res.json();
        if (data.success) {
            envConfigData = data.clients || {};
            populateEnvClientSelect(envConfigData);
            const activeKey = (currentClient in envConfigData) ? currentClient : Object.keys(envConfigData)[0];
            populateEnvForm(activeKey);
        }
    } catch (e) {
        console.error("Error loading config:", e);
    }
}

function closeEnvConfigModal() {
    const modal = document.getElementById('envConfigModal');
    if (modal) modal.style.display = 'none';
}

function populateEnvClientSelect(clients) {
    const select = document.getElementById('envModalClientSelect');
    if (!select) return;

    let html = '';
    for (const [key, c] of Object.entries(clients)) {
        html += `<option value="${key}">${c.name || key} (${key})</option>`;
    }
    html += `<option value="__new__">➕ Add New Client / Tenant...</option>`;
    select.innerHTML = html;
    select.value = (currentClient in clients) ? currentClient : Object.keys(clients)[0];
}

function onEnvModalClientChange(key) {
    if (key === '__new__') {
        document.getElementById('envModalName').value = '';
        document.getElementById('envModalHost').value = 'https://';
        document.getElementById('envModalUsername').value = '';
        document.getElementById('envModalPassword').value = '';
        document.getElementById('envModalCpo').value = '';
        document.getElementById('envModalStationId').value = '';
        document.getElementById('envModalCaptcha').checked = false;
        document.getElementById('envModalEnvSelect').value = 'Dev';
        document.getElementById('envModalName').focus();
    } else {
        populateEnvForm(key);
    }
}

function populateEnvForm(key) {
    const c = envConfigData[key];
    if (!c) return;

    document.getElementById('envModalClientSelect').value = key;
    document.getElementById('envModalName').value = c.name || key;
    document.getElementById('envModalHost').value = c.host || '';
    document.getElementById('envModalUsername').value = c.username || '';
    document.getElementById('envModalPassword').value = c.password || '';
    document.getElementById('envModalCpo').value = c.cpo_name || '';
    document.getElementById('envModalStationId').value = c.default_station_id || '';
    document.getElementById('envModalCaptcha').checked = !!c.has_captcha;
    document.getElementById('envModalEnvSelect').value = c.env_label || 'Dev';
}

function togglePasswordVisibility() {
    const input = document.getElementById('envModalPassword');
    if (!input) return;
    input.type = input.type === 'password' ? 'text' : 'password';
}

async function saveEnvConfig() {
    const select = document.getElementById('envModalClientSelect');
    let clientKey = select.value;
    const name = document.getElementById('envModalName').value.trim();
    const host = document.getElementById('envModalHost').value.trim();
    const username = document.getElementById('envModalUsername').value.trim();
    const password = document.getElementById('envModalPassword').value.trim();
    const cpoName = document.getElementById('envModalCpo').value.trim();
    const stationId = document.getElementById('envModalStationId').value.trim();
    const hasCaptcha = document.getElementById('envModalCaptcha').checked;
    const envLabel = document.getElementById('envModalEnvSelect').value;
    const feedback = document.getElementById('envSaveFeedback');

    if (clientKey === '__new__') {
        clientKey = name.toLowerCase().replace(/[^a-z0-9]/g, '');
        if (!clientKey) {
            feedback.className = 'save-feedback error';
            feedback.style.display = 'block';
            feedback.innerText = 'Please enter a valid Client Display Name.';
            return;
        }
    }

    if (!host || !username) {
        feedback.className = 'save-feedback error';
        feedback.style.display = 'block';
        feedback.innerText = 'Host Base URL and Username are required.';
        return;
    }

    const payload = {
        client_key: clientKey,
        name: name || clientKey,
        host: host,
        username: username,
        password: password,
        cpo_name: cpoName,
        default_station_id: stationId,
        has_captcha: hasCaptcha,
        env_label: envLabel
    };

    feedback.className = 'save-feedback';
    feedback.style.display = 'block';
    feedback.innerText = 'Saving configuration...';

    try {
        const res = await fetch('/api/config', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const data = await res.json();
        if (data.success) {
            feedback.className = 'save-feedback success';
            feedback.innerText = data.message || 'Configuration saved successfully!';
            envConfigData = data.clients;
            await loadClients();
            setTimeout(() => {
                closeEnvConfigModal();
            }, 1200);
        } else {
            feedback.className = 'save-feedback error';
            feedback.innerText = data.message || 'Failed to save configuration.';
        }
    } catch (e) {
        feedback.className = 'save-feedback error';
        feedback.innerText = `Network error: ${e.message}`;
    }
}
