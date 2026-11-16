
// ==============================================================================
// TEST COVERAGE AND SPECIFICATION INSPECTOR
// ==============================================================================
function toggleTestCoverage(testId) {
    const el = document.getElementById(`cov-${testId}`);
    if (el) {
        const isHidden = (el.style.display === 'none' || !el.style.display);
        el.style.display = isHidden ? 'block' : 'none';
    }
}

function toggleAllMobileCoverage(expand) {
    document.querySelectorAll('.mobile-test-coverage').forEach(el => {
        el.style.display = expand ? 'block' : 'none';
    });
}

/* ==============================================================================
   ElectreeFi Unified Cockpit v3.0 - Frontend Orchestration Engine
   ============================================================================== */

let activeTab = 'dashboard';
let activeWebClient = 'chargein';
let webHeadless = true;
let webEventSource = null;
let currentWebModules = [];

// ==============================================================================
// 1. MASTER NAVIGATION TABS
// ==============================================================================
function switchTab(tabId) {
    activeTab = tabId;
    window.location.hash = tabId;
    document.querySelectorAll('.nav-tab').forEach(t => {
        t.classList.toggle('active', t.getAttribute('data-tab') === tabId);
    });
    document.querySelectorAll('.tab-content').forEach(c => {
        c.classList.toggle('active', c.id === `tabContent-${tabId}`);
    });

    if (tabId === 'bugs') {
        loadBugsTable();
    } else if (tabId === 'regression') {
        loadRegressionTests();
    } else if (tabId === 'vida') {
        loadVidaExcelData();
    }
}

// ==============================================================================
// 2. WEB AUTOMATION (ROBOT FRAMEWORK)
// ==============================================================================
function selectWebClient(clientKey) {
    activeWebClient = clientKey
    const sel = document.getElementById('webClientSelect')
    if (sel && sel.value !== clientKey) {
        sel.value = clientKey
    }
    document.querySelectorAll('#webClientChips .chip-btn').forEach(btn => {
        const matches = (btn.getAttribute('data-client') === clientKey) || btn.textContent.toLowerCase().includes(clientKey)
        btn.classList.toggle('active', matches)
    })
    if (clientKey === 'chargein' || clientKey === 'vida' || clientKey === 'mahindra') {
        setWebHeadless(false)
    }
    loadWebTests(clientKey)
}

function onWebBrowserChange(val) {
    setWebHeadless(val === 'headless')
}

function setWebHeadless(val) {
    webHeadless = val
    const bSel = document.getElementById('webBrowserSelect')
    if (bSel) {
        bSel.value = val ? 'headless' : 'chrome'
    }
    const bHead = document.getElementById('btnWebHeadless')
    const bVis = document.getElementById('btnWebVisible')
    if (bHead) bHead.classList.toggle('active', val)
    if (bVis) bVis.classList.toggle('active', !val)
}

async function loadWebTests(client = 'chargein') {
    const listEl = document.getElementById('webTestsList') || document.getElementById('webTestsContainer');
    if (!listEl) return;
    listEl.innerHTML = '<div class="loading-shimmer" style="padding: 20px; color: #38bdf8;">Scanning Robot test suites from D:\\ElectreeFi\\automation\\tests...</div>';

    try {
        const res = await fetch(`/api/web/tests?client=${client}`);
        const data = await res.json();
        currentWebModules = data.modules || [];
        const total = data.total_tests || 0;
        const badge = document.getElementById('webCountBadge');
        if (badge) {
            badge.textContent = total;
        }
        const modBadge = document.getElementById('webModuleCountBadge');
        if (modBadge) {
            modBadge.textContent = `${total} Tests`;
        }
        updateWebModuleDropdown(currentWebModules, total);
        renderWebModules(currentWebModules);
        updateWebSelectedCount();
    } catch (e) {
        if (listEl) listEl.innerHTML = `<div class="term-line text-danger" style="padding: 16px;">Failed to discover web tests: ${e}</div>`;
    }
}

function getWebSuiteCategory(suiteName) {
    const s = (suiteName || '').toLowerCase().replace(/_/g, ' ');
    if (s.includes('login') || s.includes('auth')) return 'login';
    if (s.includes('alert')) return 'alert';
    if (s.includes('energy') || s.includes('meter')) return 'energy';
    if (s.includes('pos') || s.includes('rfid')) return 'pos';
    if (s.includes('end user edit') || s.includes('corporate') || s.includes('cms admin')) return 'corporate';
    if (s.includes('menu') || s.includes('navigation') || s.includes('link')) return 'menu';
    if (s.includes('smoke')) return 'smoke';
    if (s.includes('station') || s.includes('charger') || s.includes('onboarding') || s.includes('toggle') || s.includes('deletion')) return 'station';
    return 'other';
}

function updateWebModuleDropdown(modules, totalTests) {
    const sel = document.getElementById('webModuleSelect');
    if (!sel) return;
    const counts = { all: totalTests || 0, login: 0, station: 0, alert: 0, energy: 0, pos: 0, corporate: 0, menu: 0, smoke: 0 };
    (modules || []).forEach(mod => {
        const cat = getWebSuiteCategory(mod.name || mod.module_name || '');
        const n = (mod.tests || []).length;
        if (counts.hasOwnProperty(cat)) {
            counts[cat] += n;
        }
    });

    const optMap = {
        'all': `📋 All Modules (${counts.all})`,
        'login': `🔐 Login & Auth (${counts.login})`,
        'station': `⚡ Stations & Chargers (${counts.station})`,
        'alert': `🔔 Alerts & Alarms (${counts.alert})`,
        'energy': `🔋 Energy & Metering (${counts.energy})`,
        'pos': `💳 POS & RFID (${counts.pos})`,
        'corporate': `🏢 Corporate & CMS (${counts.corporate})`,
        'menu': `🌐 Menu & Navigation (${counts.menu})`,
        'smoke': `🔥 Smoke Suite (${counts.smoke})`
    };

    Array.from(sel.options).forEach(opt => {
        if (optMap[opt.value]) {
            opt.textContent = optMap[opt.value];
        }
    });
}

function renderWebModules(modules) {
    const listEl = document.getElementById('webTestsList') || document.getElementById('webTestsContainer');
    if (!listEl) return;
    if (!modules || modules.length === 0) {
        listEl.innerHTML = '<div class="term-line dim" style="padding: 20px;">No test suites found for this client.</div>';
        return;
    }

    let html = '';
    modules.forEach((mod, mIdx) => {
        const tests = mod.tests || [];
        const modName = mod.module_name || mod.name || 'Test Module';
        const modIcon = mod.icon || '📁';
        const modKey = modName.toLowerCase();
        const modCat = getWebSuiteCategory(modName);

        html += `
        <div class="web-mod-group" data-module="${modKey}" data-category="${modCat}" style="margin-bottom: 10px; background: rgba(15, 23, 42, 0.65); border: 1px solid rgba(56, 189, 248, 0.2); border-radius: 8px; overflow: hidden;">
            <div class="web-mod-header" onclick="toggleModuleAccordion('${mIdx}')" style="display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; cursor: pointer; user-select: none; background: rgba(255,255,255,0.02); transition: background 0.15s ease;" onmouseover="this.style.background='rgba(56, 189, 248, 0.08)'" onmouseout="this.style.background='rgba(255,255,255,0.02)'" title="Click to collapse or expand ${modName}">
                <div style="display: flex; align-items: center; gap: 10px;">
                    <label class="chk-wrap" onclick="event.stopPropagation()" style="margin: 0; display: flex; align-items: center; cursor: pointer;">
                        <input type="checkbox" class="web-suite-chk" data-suite="${modName}" data-category="${modCat}" onchange="toggleSuiteTests(this, '${modName}')" checked>
                        <span class="checkmark"></span>
                    </label>
                    <span id="web-mod-chevron-${mIdx}" style="font-size: 11px; color: #38bdf8; display: inline-block; transition: transform 0.2s ease;">▶</span>
                    <span style="font-weight: 700; color: #38bdf8; font-size: 13.5px; display: flex; align-items: center; gap: 8px;">
                        ${modIcon} ${modName}
                    </span>
                    <span style="font-size: 11px; background: rgba(56, 189, 248, 0.15); color: #7dd3fc; padding: 2px 8px; border-radius: 10px; font-weight: 700;">${tests.length}</span>
                </div>
                <div style="display: flex; align-items: center; gap: 8px;" onclick="event.stopPropagation()">
                    <button type="button" class="btn-sm" onclick="toggleSuiteGroupCoverage('${mIdx}', this)" style="font-size: 10.5px; padding: 3px 8px; background: rgba(255,255,255,0.05); color: #94a3b8; border: 1px solid rgba(255,255,255,0.1); border-radius: 4px; cursor: pointer;" title="Toggle test coverage drawers inside this module">All Details</button>
                </div>
            </div>
            <div class="web-tests-sublist" id="web-mod-sublist-${mIdx}" style="display: none; flex-direction: column; gap: 6px; padding: 10px 12px; border-top: 1px solid rgba(255,255,255,0.06); background: rgba(8, 12, 22, 0.4);">
        `;

        tests.forEach((t, tIdx) => {
            const testName = t.name || t.test_name || 'Test';
            const tId = `wt-${mIdx}-${tIdx}`;
            const testSev = t.severity || 'P1';
            const sevClass = (testSev === 'Critical' || testSev === 'P0') ? 'critical' : (testSev === 'P1' ? 'p1' : 'p2');
            const doc = t.doc || t.description || testName;
            const steps = (t.steps && t.steps.length) ? t.steps : ['Verify module page loads with HTTP 200', 'Validate critical UI components and data grids', 'Execute user actions and verify database state'];
            const prereqs = (t.prerequisites && t.prerequisites.length) ? t.prerequisites : ['Target Web Portal accessible in Chrome / Headless', 'CPO Administrator session credentials provided'];
            const expected = t.expected_result || doc;
            const tags = t.tags || [];

            html += `
                <div class="mobile-test-item web-test-item" data-id="${tId}" data-module="${modKey}" data-category="${modCat}" style="border: 1px solid rgba(255,255,255,0.06); border-radius: 6px; background: rgba(10, 15, 29, 0.55); transition: background 0.15s ease;">
                    <div class="mobile-test-item-main" onclick="toggleWebCoverage('${tId}')" style="cursor: pointer; display: flex; align-items: center; justify-content: space-between; padding: 8px 10px; gap: 10px;">
                        <label class="chk-wrap" onclick="event.stopPropagation()" style="margin: 0; display: flex; align-items: center; cursor: pointer;">
                            <input type="checkbox" class="web-chk web-test-chk" data-suite="${modName}" data-category="${modCat}" value="${testName}" checked onchange="updateWebSelectedCount()">
                            <span class="checkmark"></span>
                        </label>
                        <div class="test-meta" style="flex: 1; min-width: 0;">
                            <div class="test-top" style="display: flex; align-items: center; gap: 8px; margin-bottom: 3px;">
                                <span class="test-id" style="font-size: 11px; color: #94a3b8; font-family: monospace;">${tId.toUpperCase()}</span>
                                <span class="test-sev sev-${sevClass}" style="font-size: 10.5px; padding: 2px 7px; border-radius: 4px; font-weight: 700;">${testSev}</span>
                                <span class="test-type-badge" style="font-size: 10.5px; color: #38bdf8; background: rgba(56, 189, 248, 0.1); padding: 2px 6px; border-radius: 4px;">${modName}</span>
                            </div>
                            <div class="test-title" style="font-size: 12.5px; font-weight: 600; color: #f1f5f9; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="${testName}">${testName}</div>
                        </div>
                        <div class="test-actions" onclick="event.stopPropagation()" style="display: flex; align-items: center; gap: 6px;">
                            <button type="button" class="btn-inspect-coverage" onclick="toggleWebCoverage('${tId}')" title="Click to view test objective, preconditions, and steps" style="background: rgba(56, 189, 248, 0.12); border: 1px solid rgba(56, 189, 248, 0.3); color: #38bdf8; border-radius: 5px; padding: 4px 9px; font-size: 11px; cursor: pointer; font-weight: 600; display: flex; align-items: center; gap: 4px;">
                                <span>👁️</span> Details
                            </button>
                            <button type="button" class="btn-single-run" onclick="runSingleWebTest('${testName}')" title="Run only this web test" style="background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.35); color: #10b981; border-radius: 5px; padding: 4px 8px; font-size: 11px; cursor: pointer; font-weight: 700;">▶</button>
                        </div>
                    </div>

                    <!-- Test Specification & Coverage Accordion Drawer -->
                    <div class="mobile-test-coverage" id="webcov-${tId}" style="display: none; padding: 10px 14px 12px 14px; background: rgba(10, 15, 29, 0.85); border-top: 1px solid rgba(56, 189, 248, 0.2); border-radius: 0 0 6px 6px;">
                        <div class="cov-item" style="margin-bottom: 8px;">
                            <span class="cov-lbl" style="font-size: 10.5px; font-weight: 700; color: #38bdf8; text-transform: uppercase; letter-spacing: 0.5px;">🎯 Objective / What It Covers</span>
                            <div class="cov-val" style="color: #e2e8f0; font-size: 12px; margin-top: 2px;">${doc}</div>
                        </div>
                        <div class="cov-item" style="margin-bottom: 8px;">
                            <span class="cov-lbl" style="font-size: 10.5px; font-weight: 700; color: #38bdf8; text-transform: uppercase; letter-spacing: 0.5px;">📋 Preconditions</span>
                            <ul class="cov-list" style="margin: 3px 0 0 0; padding-left: 18px; color: #cbd5e1; font-size: 11.5px;">
                                ${prereqs.map(p => `<li>${p}</li>`).join('')}
                            </ul>
                        </div>
                        <div class="cov-item" style="margin-bottom: 8px;">
                            <span class="cov-lbl" style="font-size: 10.5px; font-weight: 700; color: #38bdf8; text-transform: uppercase; letter-spacing: 0.5px;">👣 Verification Steps</span>
                            <ol class="cov-list-num" style="margin: 3px 0 0 0; padding-left: 18px; color: #cbd5e1; font-size: 11.5px;">
                                ${steps.map(s => `<li>${s}</li>`).join('')}
                            </ol>
                        </div>
                        <div class="cov-item expected-box" style="background: rgba(16, 185, 129, 0.08); border-left: 3px solid #10b981; padding: 6px 10px; border-radius: 0 4px 4px 0; margin-top: 6px;">
                            <span class="cov-lbl" style="color: #10b981; font-size: 10.5px; font-weight: 700; text-transform: uppercase;">✓ Expected Result</span>
                            <div class="cov-val" style="color: #e2e8f0; font-size: 12px; margin-top: 2px;">${expected}</div>
                        </div>
                        ${tags.length ? `
                        <div class="cov-tags" style="display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; padding-top: 6px; border-top: 1px solid rgba(255,255,255,0.06);">
                            ${tags.map(tag => `<span style="background: rgba(148, 163, 184, 0.12); color: #94a3b8; font-size: 10px; padding: 2px 6px; border-radius: 4px; font-family: monospace;">#${tag}</span>`).join('')}
                        </div>` : ''}
                    </div>
                </div>
            `;
        });
        html += `</div></div>`;
    });
    listEl.innerHTML = html;
}

function toggleModuleAccordion(mIdx) {
    const sublist = document.getElementById(`web-mod-sublist-${mIdx}`);
    const chev = document.getElementById(`web-mod-chevron-${mIdx}`);
    if (!sublist) return;
    const isHidden = (sublist.style.display === 'none' || !sublist.style.display);
    sublist.style.display = isHidden ? 'flex' : 'none';
    if (chev) {
        chev.textContent = isHidden ? '▼' : '▶';
    }
}

function toggleAllWebAccordions(open) {
    document.querySelectorAll('.web-tests-sublist').forEach(sublist => {
        sublist.style.display = open ? 'flex' : 'none';
    });
    document.querySelectorAll('[id^="web-mod-chevron-"]').forEach(chev => {
        chev.textContent = open ? '▼' : '▶';
    });
    if (!open) {
        document.querySelectorAll('.mobile-test-coverage').forEach(cov => cov.style.display = 'none');
    }
}

function toggleSuiteGroupCoverage(mIdx, btn) {
    const sublist = document.getElementById(`web-mod-sublist-${mIdx}`);
    const chev = document.getElementById(`web-mod-chevron-${mIdx}`);
    if (!sublist) return;
    if (sublist.style.display === 'none' || !sublist.style.display) {
        sublist.style.display = 'flex';
        if (chev) chev.textContent = '▼';
    }
    const drawers = sublist.querySelectorAll('.mobile-test-coverage');
    if (drawers.length === 0) return;
    const anyHidden = Array.from(drawers).some(d => d.style.display === 'none' || !d.style.display);
    drawers.forEach(d => d.style.display = anyHidden ? 'block' : 'none');
}

function toggleSuiteTests(suiteChk, suiteName) {
    const checked = suiteChk.checked;
    const grp = suiteChk.closest('.web-mod-group');
    if (grp) {
        grp.querySelectorAll('.web-test-chk').forEach(chk => chk.checked = checked);
    } else {
        document.querySelectorAll(`.web-test-chk[data-suite="${suiteName}"]`).forEach(chk => chk.checked = checked);
    }
    updateWebSelectedCount();
}

function selectAllWebTests(checked) {
    const masterChk = document.getElementById('masterWebSelectAll');
    if (masterChk && masterChk.checked !== checked) {
        masterChk.checked = checked;
    }
    document.querySelectorAll('.web-mod-group').forEach(grp => {
        if (grp.style.display !== 'none') {
            const suiteChk = grp.querySelector('.web-suite-chk');
            if (suiteChk) suiteChk.checked = checked;
            grp.querySelectorAll('.web-test-chk').forEach(chk => {
                const item = chk.closest('.web-test-item');
                if (!item || item.style.display !== 'none') {
                    chk.checked = checked;
                }
            });
        }
    });
    document.querySelectorAll('.web-chk').forEach(chk => {
        const item = chk.closest('.web-test-item');
        if (!item || item.style.display !== 'none') {
            chk.checked = checked;
        }
    });
    updateWebSelectedCount();
}

function updateWebSelectedCount() {
    let count = 0;
    let visibleTotal = 0;
    document.querySelectorAll('.web-mod-group').forEach(grp => {
        if (grp.style.display !== 'none') {
            grp.querySelectorAll('.web-test-chk').forEach(chk => {
                const item = chk.closest('.web-test-item');
                if (!item || item.style.display !== 'none') {
                    visibleTotal++;
                    if (chk.checked) count++;
                }
            });
        }
    });
    const metricQueued = document.getElementById('webMetricQueued');
    if (metricQueued) metricQueued.textContent = count;

    const masterChk = document.getElementById('masterWebSelectAll');
    if (masterChk) {
        masterChk.checked = (visibleTotal > 0 && count === visibleTotal);
        masterChk.indeterminate = (count > 0 && count < visibleTotal);
    }
}

function selectWebPreset(preset) {
    selectAllWebTests(false);
    const kw = preset.toLowerCase();
    document.querySelectorAll('.web-test-chk, .web-chk').forEach(chk => {
        if (chk.value.toLowerCase().includes(kw) || (chk.getAttribute('data-suite') || '').toLowerCase().includes(kw)) {
            chk.checked = true;
            const pSuite = document.querySelector(`.web-suite-chk[data-suite="${chk.getAttribute('data-suite')}"]`);
            if (pSuite) pSuite.checked = true;
        }
    });
    updateWebSelectedCount();
}

function filterWebTests() {
    filterWebCards();
}

async function runWebTests() {
    const selected = [];
    document.querySelectorAll('.web-test-chk:checked, .web-chk:checked').forEach(c => {
        if (!selected.includes(c.value)) selected.push(c.value);
    });
    if (selected.length === 0) {
        alert('Please select at least one web test scenario.');
        return;
    }

    const payload = {
        tests: selected,
        headless: webHeadless,
        env: document.getElementById('webEnvSelect').value,
        client: activeWebClient,
        browser: 'chrome'
    };

    document.getElementById('btnRunWeb').disabled = true;
    document.getElementById('btnStopWeb').disabled = false;
    document.getElementById('webTerminalBody').innerHTML = '';

    try {
        const res = await fetch('/api/web/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (!d.success) {
            alert(d.message || 'Error launching web run.');
        } else {
            connectWebSSE();
        }
    } catch (e) {
        alert(`Failed to trigger web tests: ${e}`);
    }
}

async function stopWebTests() {
    const btnRun = document.getElementById('btnRunWeb');
    const btnStop = document.getElementById('btnStopWeb');
    if (btnRun) btnRun.disabled = false;
    if (btnStop) btnStop.disabled = true;

    const term = document.getElementById('webTerminalBody');
    if (term) {
        const line = document.createElement('div');
        line.className = 'term-line';
        line.style.color = '#ef4444';
        line.textContent = '⏹️ [STOP] Execution stop requested by user. Terminating process and closing browser...';
        term.appendChild(line);
        term.scrollTop = term.scrollHeight;
    }

    const badge = document.getElementById('webStatusBadge');
    if (badge) {
        badge.className = 'status-indicator-badge cancelled';
        badge.textContent = 'STOPPED';
    }

    try {
        await fetch('/api/web/stop', { method: 'POST' });
    } catch (e) {
        console.error('Stop error:', e);
    }
}

function connectWebSSE() {
    if (webEventSource) {
        webEventSource.close();
    }
    webEventSource = new EventSource('/api/web/stream');
    const term = document.getElementById('webTerminalBody');

    webEventSource.onmessage = (e) => {
        if (!e.data || e.data.startsWith(': ping')) return;
        try {
            const parsed = JSON.parse(e.data);
            if (parsed.type === 'done') {
                document.getElementById('btnRunWeb').disabled = false;
                document.getElementById('btnStopWeb').disabled = true;
            }
        } catch (_) {}

        const line = document.createElement('div');
        line.className = 'term-line';
        line.textContent = e.data;
        term.appendChild(line);
        term.scrollTop = term.scrollHeight;
    };
}

async function pollWebStatus() {
    try {
        const res = await fetch('/api/web/status');
        const d = await res.json();
        const badge = document.getElementById('webStatusBadge');
        const title = document.getElementById('webStatusTitle');
        const sub = document.getElementById('webStatusSub');

        if (d.is_running) {
            badge.className = 'status-indicator-badge running';
            badge.textContent = 'RUNNING';
            title.textContent = 'Robot Framework Executing...';
            sub.textContent = `Streaming live console logs (${d.log_lines} lines logged)`;
            document.getElementById('btnRunWeb').disabled = true;
            document.getElementById('btnStopWeb').disabled = false;
        } else {
            document.getElementById('btnRunWeb').disabled = false;
            document.getElementById('btnStopWeb').disabled = true;
            if (d.status === 'completed') {
                badge.className = 'status-indicator-badge completed';
                badge.textContent = 'PASSED';
                title.textContent = 'Execution Complete';
            } else if (d.status === 'failed') {
                badge.className = 'status-indicator-badge failed';
                badge.textContent = 'FAILED';
                title.textContent = 'Execution Failed';
            } else {
                badge.className = 'status-indicator-badge idle';
                badge.textContent = 'IDLE';
                title.textContent = 'Robot Framework Engine Idle';
            }
        }

        document.getElementById('webMetricDuration').textContent = `${d.duration}s`;
        document.getElementById('webMetricExit').textContent = d.exit_code !== null ? d.exit_code : '-';
    } catch (_) {}
}

function clearWebLogs() { document.getElementById('webTerminalBody').innerHTML = ''; }
async function copyWebLogs(btnElement) {
    const term = document.getElementById('webTerminalBody');
    if (!term) return;
    const text = term.innerText || term.textContent || '';
    if (!text.trim()) {
        if (typeof showToast === 'function') {
            showToast('No terminal logs to copy.', 'warning');
        }
        return;
    }

    let copied = false;
    if (navigator.clipboard && window.isSecureContext) {
        try {
            await navigator.clipboard.writeText(text);
            copied = true;
        } catch (e) {
            copied = false;
        }
    }

    if (!copied) {
        try {
            const ta = document.createElement('textarea');
            ta.value = text;
            ta.style.position = 'fixed';
            ta.style.left = '-9999px';
            ta.style.top = '0';
            ta.setAttribute('readonly', '');
            document.body.appendChild(ta);
            ta.focus();
            ta.select();
            copied = document.execCommand('copy');
            document.body.removeChild(ta);
        } catch (err) {
            console.error('Fallback copy failed', err);
        }
    }

    const copyBtns = btnElement ? [btnElement] : Array.from(document.querySelectorAll('.term-btn-copy, #btnCopyWebLogs, [onclick*="copyWebLogs"]'));
    copyBtns.forEach(btn => {
        const origText = btn.innerHTML;
        btn.innerHTML = copied ? '✅ Copied!' : '❌ Copy Failed';
        btn.style.borderColor = copied ? '#10b981' : '#f43f5e';
        btn.style.color = copied ? '#10b981' : '#f43f5e';
        setTimeout(() => {
            btn.innerHTML = origText;
            btn.style.borderColor = '';
            btn.style.color = '';
        }, 2200);
    });

    if (typeof showToast === 'function') {
        showToast(copied ? 'Web logs successfully copied to clipboard!' : 'Failed to copy logs to clipboard', copied ? 'success' : 'error');
    }
}
function openWebReport() { window.open('/reports/executive', '_blank'); }

// ==============================================================================
// 3. MOBILE AUTOMATION (APPIUM & CLIENT ROUTER)
// ==============================================================================
let currentMobileClient = 'chargein_android';

const MOBILE_CLIENT_CONFIGS = {
    'chargein_android': {
        name: 'Charge_IN Android',
        platform: 'Android ADB',
        platformBadgeClass: 'running',
        total: 98,
        pills: [
            { key: 'all', label: 'All (98)', icon: '📋' },
            { key: 'history', label: 'History (20)', icon: '📜' },
            { key: 'pin', label: 'PIN (13)', icon: '🔢' },
            { key: 'vehicle', label: 'Vehicles (12)', icon: '🚗' },
            { key: 'route', label: 'Saved Routes (12)', icon: '🗺️' },
            { key: 'legal', label: 'Legal (9)', icon: '📄' },
            { key: 'profile', label: 'Profile (8)', icon: '👤' },
            { key: 'login', label: 'Login (6)', icon: '🔐' },
            { key: 'filter', label: 'Discovery & Filters (18)', icon: '🔍' }
        ]
    },
    'chargein_ios': {
        name: 'Charge_IN iOS',
        platform: 'iOS WebDriverAgent',
        platformBadgeClass: 'passed',
        total: 18,
        pills: [
            { key: 'all', label: 'All (18)', icon: '📋' },
            { key: 'map', label: 'Map & Stations (5)', icon: '⚡' },
            { key: 'filter', label: 'Filters (3)', icon: '🔍' },
            { key: 'login', label: 'Login & Auth (2)', icon: '🔐' },
            { key: 'launch', label: 'App Launch (1)', icon: '🚀' },
            { key: 'profile', label: 'Profile & More (1)', icon: '👤' },
            { key: 'pin', label: 'PIN (1)', icon: '🔢' },
            { key: 'vehicle', label: 'Vehicles (1)', icon: '🚗' },
            { key: 'history', label: 'History (1)', icon: '📜' },
            { key: 'scan', label: 'Scan QR (1)', icon: '📷' },
            { key: 'wallet', label: 'Wallet (1)', icon: '💳' },
            { key: 'notify', label: 'Notifications (1)', icon: '🔔' }
        ]
    },
    'electreefi_android': {
        name: 'ElectreeFi Android',
        platform: 'Android ADB',
        platformBadgeClass: 'running',
        total: 674,
        pills: [
            { key: 'all', label: 'All (674)', icon: '📋' },
            { key: 'map', label: 'Map & Station Discovery (196)', icon: '⚡' },
            { key: 'scan', label: 'Scan QR & Charge (118)', icon: '📷' },
            { key: 'signup', label: 'Sign Up (77)', icon: '📝' },
            { key: 'login', label: 'Login & Auth (65)', icon: '🔐' },
            { key: 'pin', label: 'PIN Management (55)', icon: '🔢' },
            { key: 'legal', label: 'Legal & Settings (34)', icon: '📄' },
            { key: 'wallet', label: 'Wallet & Payments (27)', icon: '💳' },
            { key: 'rfid', label: 'RFID & Plug/Charge (22)', icon: '🏷️' },
            { key: 'profile', label: 'Profile & Account (22)', icon: '👤' },
            { key: 'vehicle', label: 'Vehicles (15)', icon: '🚗' },
            { key: 'history', label: 'History (20)', icon: '📜' },
            { key: 'route', label: 'Routes & Booking (8)', icon: '🗺️' },
            { key: 'support', label: 'Support & Help (9)', icon: '📋' },
            { key: 'general', label: 'General Mobile (26)', icon: '📱' }
        ]
    },
    'electreefi_ios': {
        name: 'ElectreeFi iOS',
        platform: 'iOS WebDriverAgent',
        platformBadgeClass: 'passed',
        total: 18,
        pills: [
            { key: 'all', label: 'All (18)', icon: '📋' },
            { key: 'map', label: 'Map & Stations (5)', icon: '⚡' },
            { key: 'filter', label: 'Filters (3)', icon: '🔍' },
            { key: 'login', label: 'Login & Auth (2)', icon: '🔐' },
            { key: 'launch', label: 'App Launch (1)', icon: '🚀' },
            { key: 'profile', label: 'Profile & More (1)', icon: '👤' },
            { key: 'pin', label: 'PIN (1)', icon: '🔢' },
            { key: 'vehicle', label: 'Vehicles (1)', icon: '🚗' },
            { key: 'history', label: 'History (1)', icon: '📜' },
            { key: 'scan', label: 'Scan QR (1)', icon: '📷' },
            { key: 'wallet', label: 'Wallet (1)', icon: '💳' },
            { key: 'notify', label: 'Notifications (1)', icon: '🔔' }
        ]
    },
    'all': {
        name: 'All Mobile Apps',
        platform: 'Cross-Platform',
        platformBadgeClass: 'running',
        total: 808,
        pills: [
            { key: 'all', label: 'All (808)', icon: '📋' },
            { key: 'map', label: 'Map & Stations (206)', icon: '⚡' },
            { key: 'scan', label: 'Scan QR & Charge (120)', icon: '📷' },
            { key: 'signup', label: 'Sign Up (77)', icon: '📝' },
            { key: 'login', label: 'Login & Auth (73)', icon: '🔐' },
            { key: 'pin', label: 'PIN Management (69)', icon: '🔢' },
            { key: 'legal', label: 'Legal & Settings (43)', icon: '📄' },
            { key: 'profile', label: 'Profile & Account (31)', icon: '👤' },
            { key: 'vehicle', label: 'Vehicles (28)', icon: '🚗' },
            { key: 'wallet', label: 'Wallet & Payments (28)', icon: '💳' },
            { key: 'rfid', label: 'RFID & Plug/Charge (22)', icon: '🏷️' },
            { key: 'history', label: 'History (22)', icon: '📜' },
            { key: 'route', label: 'Routes & Booking (20)', icon: '🗺️' },
            { key: 'filter', label: 'Discovery & Filters (24)', icon: '🔍' },
            { key: 'support', label: 'Support & Help (9)', icon: '📋' }
        ]
    }
};

function renderMobileModuleSelect(clientKey) {
    const sel = document.getElementById('mobileModuleSelect');
    if (!sel) return;
    const cfg = MOBILE_CLIENT_CONFIGS[clientKey] || MOBILE_CLIENT_CONFIGS['chargein_android'];
    let html = '';
    cfg.pills.forEach((p) => {
        html += `<option value="${p.key}">${p.icon} ${p.label}</option>`;
    });
    sel.innerHTML = html;
    sel.value = 'all';
}
function renderMobileModulePills(clientKey) {
    renderMobileModuleSelect(clientKey);
}

function onMobileClientChanged(clientKey) {
    currentMobileClient = clientKey;
    const cfg = MOBILE_CLIENT_CONFIGS[clientKey] || MOBILE_CLIENT_CONFIGS['chargein_android'];

    // Update Platform badge
    const pBadge = document.getElementById('mobileClientPlatformBadge');
    if (pBadge) {
        pBadge.textContent = cfg.platform;
        pBadge.className = `step-badge ${cfg.platformBadgeClass}`;
    }

    // Update Client Count badge
    const cBadge = document.getElementById('mobileClientCountBadge');
    if (cBadge) {
        cBadge.textContent = `${cfg.total} Automated`;
    }

    // Update Metric Completed text
    const metricCompleted = document.getElementById('mobileMetricCompleted');
    if (metricCompleted) {
        metricCompleted.textContent = `0 / ${cfg.total}`;
    }

    // Update Mobile Count badge in Navbar
    const navBadge = document.getElementById('mobileCountBadge');
    if (navBadge) {
        navBadge.textContent = cfg.total;
    }

    // Render Pills
    renderMobileModuleSelect(clientKey);

    // Filter cards for this client
    filterMobileCategory('all');
}

function updateRunButtonCount() {
    let count = 0;
    document.querySelectorAll('.mobile-test-item').forEach(item => {
        if (item.style.display !== 'none') {
            const chk = item.querySelector('.mobile-chk');
            if (chk && chk.checked) count++;
        }
    });
    const btn = document.getElementById('btnRunMobile');
    if (btn) {
        btn.innerHTML = `<span>⚡</span> Run Selected Mobile Tests (${count})`;
    }
}

function filterMobileCategory(cat) {
    const sel = document.getElementById('mobileModuleSelect');
    if (sel && sel.value !== cat) {
        sel.value = cat;
    }

    let matchCount = 0;
    document.querySelectorAll('#mobileTestsContainer .mobile-test-item').forEach(item => {
        const itemClient = item.getAttribute('data-client') || '';
        
        // Client match check
        const clientMatches = (currentMobileClient === 'all' || itemClient === currentMobileClient);
        if (!clientMatches) {
            item.style.display = 'none';
            const chk = item.querySelector('.mobile-chk');
            if (chk) chk.checked = false;
            return;
        }

        const mod = (item.getAttribute('data-module') || '').toLowerCase();
        let matches = false;
        if (cat === 'all') matches = true;
        else if (cat === 'map') matches = mod.includes('map') || mod.includes('station') || mod.includes('discovery');
        else if (cat === 'scan') matches = mod.includes('scan') || mod.includes('qr');
        else if (cat === 'signup') matches = mod.includes('sign up') || mod.includes('signup');
        else if (cat === 'login') matches = mod.includes('login') || mod.includes('auth');
        else if (cat === 'pin') matches = mod.includes('pin');
        else if (cat === 'legal') matches = mod.includes('legal') || mod.includes('static') || mod.includes('document') || mod.includes('setting');
        else if (cat === 'profile') matches = mod.includes('profile') || mod.includes('more') || mod.includes('account');
        else if (cat === 'vehicle') matches = mod.includes('vehicle');
        else if (cat === 'wallet') matches = mod.includes('wallet') || mod.includes('payment');
        else if (cat === 'rfid') matches = mod.includes('rfid') || mod.includes('plug');
        else if (cat === 'history') matches = mod.includes('history');
        else if (cat === 'route') matches = mod.includes('route') || mod.includes('schedule') || mod.includes('booking');
        else if (cat === 'discovery' || cat === 'filter') matches = mod.includes('filter') || mod.includes('discovery') || mod.includes('phase 3');
        else if (cat === 'support') matches = mod.includes('support') || mod.includes('complaint') || mod.includes('subscription');
        else if (cat === 'launch') matches = mod.includes('launch') || mod.includes('start');
        else if (cat === 'notify') matches = mod.includes('notif');
        else if (cat === 'general') matches = mod.includes('general') || mod.includes('feature');
        else matches = mod.includes(cat);

        item.style.display = matches ? 'flex' : 'none';
        
        // Auto-check visible cards and uncheck hidden ones for the active filter
        const chk = item.querySelector('.mobile-chk');
        if (chk) {
            chk.checked = matches;
        }
        if (matches) matchCount++;
    });

    const mBadge = document.getElementById('mobileModuleCountBadge');
    if (mBadge) {
        mBadge.textContent = `${matchCount} Tests`;
    }

    if (typeof updateRunButtonCount === 'function') {
        updateRunButtonCount();
    }
}

// Web Automation Card & Module Handlers
function filterWebCategory(cat) {
    const sel = document.getElementById('webModuleSelect');
    if (sel && sel.value !== cat) {
        sel.value = cat;
    }

    let totalVisible = 0;
    const groups = document.querySelectorAll('.web-mod-group');
    if (groups.length === 0) {
        document.querySelectorAll('.web-test-item').forEach(item => {
            const itemCat = item.getAttribute('data-category') || getWebSuiteCategory(item.getAttribute('data-module') || '');
            const matches = (cat === 'all' || itemCat === cat);
            item.style.display = matches ? 'block' : 'none';
            const chk = item.querySelector('.web-chk, .web-test-chk');
            if (chk) chk.checked = matches;
            if (matches) totalVisible++;
        });
    } else {
        groups.forEach(group => {
            const suiteName = (group.querySelector('.web-suite-chk')?.getAttribute('data-suite') || group.getAttribute('data-module') || '');
            const groupCat = group.getAttribute('data-category') || getWebSuiteCategory(suiteName);
            const matches = (cat === 'all' || groupCat === cat);

            group.style.display = matches ? 'block' : 'none';
            const suiteChk = group.querySelector('.web-suite-chk');
            if (suiteChk) suiteChk.checked = matches;

            const sublist = group.querySelector('.web-tests-sublist');
            const chev = group.querySelector('[id^="web-mod-chevron-"]');
            if (sublist && chev) {
                if (matches && cat !== 'all') {
                    sublist.style.display = 'flex';
                    chev.textContent = '▼';
                } else if (cat === 'all') {
                    sublist.style.display = 'none';
                    chev.textContent = '▶';
                }
            }

            group.querySelectorAll('.web-test-item').forEach(item => {
                item.style.display = matches ? 'block' : 'none';
                const chk = item.querySelector('.web-chk, .web-test-chk');
                if (chk) chk.checked = matches;
                if (matches) totalVisible++;
            });
        });
    }

    const wBadge = document.getElementById('webModuleCountBadge');
    if (wBadge) {
        wBadge.textContent = `${totalVisible} Tests`;
    }
    updateWebSelectedCount();
}

function filterWebCards() {
    const q = (document.getElementById('webSearchInput').value || '').toLowerCase().trim();
    let totalVisible = 0;
    const groups = document.querySelectorAll('.web-mod-group');
    if (groups.length === 0) {
        document.querySelectorAll('.web-test-item').forEach(item => {
            const title = (item.querySelector('.test-title')?.textContent || '').toLowerCase();
            const id = (item.getAttribute('data-id') || '').toLowerCase();
            const matches = !q || title.includes(q) || id.includes(q);
            item.style.display = matches ? 'block' : 'none';
            if (matches) totalVisible++;
        });
    } else {
        groups.forEach(group => {
            let groupMatch = 0;
            group.querySelectorAll('.web-test-item').forEach(item => {
                const title = (item.querySelector('.test-title')?.textContent || '').toLowerCase();
                const id = (item.getAttribute('data-id') || '').toLowerCase();
                const doc = (item.querySelector('.cov-val')?.textContent || '').toLowerCase();
                const matches = !q || title.includes(q) || id.includes(q) || doc.includes(q);
                item.style.display = matches ? 'block' : 'none';
                if (matches) {
                    groupMatch++;
                    totalVisible++;
                }
            });
            group.style.display = (groupMatch > 0 || !q) ? 'block' : 'none';
        });
    }
    const wBadge = document.getElementById('webModuleCountBadge');
    if (wBadge) {
        wBadge.textContent = `${totalVisible} Tests`;
    }
    updateWebSelectedCount();
}

function openContextualWebEnvModal() {
    const clientSelect = document.getElementById('webClientSelect');
    const envSelect = document.getElementById('webEnvSelect');
    const clientVal = clientSelect ? clientSelect.value : 'chargein';
    const envName = envSelect ? envSelect.value : 'Staging';

    const clientToEnvKeyMap = {
        'electreefi': 'electreefi_cms',
        'chargein': 'chargein_web',
        'mahindra': 'chargein_web',
        'vida': 'vida_prod',
        'evuat': 'ev_uat',
        'eks_staging': 'eks_staging'
    };

    const targetKey = clientToEnvKeyMap[clientVal.toLowerCase()] || 'chargein_web';
    openEnvConfigModal(targetKey);

    const clientLabelMap = {
        'electreefi': 'ElectreeFi CMS Staging',
        'chargein': 'Mahindra Charge_IN',
        'vida': 'Hero MotoCorp VIDA CPO',
        'evuat': 'EV_UAT (Kubernetes Staging)',
        'eks_staging': 'EKS Staging (emonitoring)'
    };
    const cName = clientLabelMap[clientVal.toLowerCase()] || clientVal.toUpperCase();
    const sub = document.querySelector('.env-cfg-subtitle');
    if (sub) {
        sub.innerHTML = `<span style="color: #38bdf8; font-weight: 700;">🎯 Selected Target:</span> <strong>${cName}</strong> (${envName} Environment) &mdash; Verify or update portal endpoint URL, User ID, and Password below.`;
    }
}

function toggleWebCoverage(testId) {
    const el = document.getElementById(`webcov-${testId}`);
    if (el) {
        el.style.display = (el.style.display === 'none' || !el.style.display) ? 'block' : 'none';
    }
}

function toggleAllWebCoverage(open) {
    toggleAllWebAccordions(open);
    document.querySelectorAll('.web-test-item .mobile-test-coverage').forEach(el => {
        el.style.display = open ? 'block' : 'none';
    });
}

async function runSingleWebTest(testId) {
    const payload = {
        tests: [testId],
        headless: webHeadless,
        env: document.getElementById('webEnvSelect')?.value || 'Staging',
        client: activeWebClient,
        browser: 'chrome'
    };

    const runBtn = document.getElementById('btnRunWeb');
    const stopBtn = document.getElementById('btnStopWeb');
    if (runBtn) runBtn.disabled = true;
    if (stopBtn) stopBtn.disabled = false;
    const term = document.getElementById('webTerminalBody');
    if (term) term.innerHTML = `<div class="term-line" style="color: #38bdf8;">[INIT] Launching single web test: ${testId}...</div>`;

    try {
        const res = await fetch('/api/web/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (!d.success) {
            alert(d.message || 'Web execution error.');
        }
    } catch (e) {
        alert(`Failed to launch web execution: ${e}`);
    }
}

function filterMobileCards() {
    const q = (document.getElementById('mobileSearchInput').value || '').toLowerCase().trim();
    document.querySelectorAll('#mobileTestsContainer .mobile-test-item').forEach(item => {
        const itemClient = item.getAttribute('data-client') || '';
        if (currentMobileClient !== 'all' && itemClient !== currentMobileClient) {
            item.style.display = 'none';
            const chk = item.querySelector('.mobile-chk');
            if (chk) chk.checked = false;
            return;
        }
        const text = (item.innerText || '').toLowerCase();
        const matches = !q || text.includes(q);
        item.style.display = matches ? 'flex' : 'none';
        const chk = item.querySelector('.mobile-chk');
        if (chk) {
            chk.checked = matches;
        }
    });
    updateRunButtonCount();
}

function selectAllMobileTests(checked) {
    document.querySelectorAll('.mobile-chk').forEach(c => {
        const item = c.closest('.mobile-test-item');
        if (item && item.style.display !== 'none') {
            c.checked = checked;
        }
    });
    updateRunButtonCount();
}

// Device Offline Modal & Connectivity Checkers
function showDeviceOfflineModal(customMsg) {
    const modal = document.getElementById('modalDeviceOffline');
    if (!modal) return;
    const feedback = document.getElementById('deviceScanFeedback');
    if (feedback) {
        if (customMsg) {
            feedback.style.display = 'block';
            feedback.style.background = 'rgba(244, 63, 94, 0.15)';
            feedback.style.color = '#fca5a5';
            feedback.style.border = '1px solid rgba(244, 63, 94, 0.3)';
            feedback.innerHTML = `⚠️ ${customMsg}`;
        } else {
            feedback.style.display = 'none';
        }
    }
    modal.style.display = 'flex';
}

function closeDeviceOfflineModal(event) {
    if (event && event.target && event.target.id !== 'modalDeviceOffline' && !event.target.classList.contains('modal-close')) {
        return;
    }
    const modal = document.getElementById('modalDeviceOffline');
    if (modal) modal.style.display = 'none';
}

async function rescanAttachedDevices() {
    const btn = document.getElementById('btnRescanDevices');
    const feedback = document.getElementById('deviceScanFeedback');
    if (btn) btn.disabled = true;
    if (feedback) {
        feedback.style.display = 'block';
        feedback.style.background = 'rgba(56, 189, 248, 0.15)';
        feedback.style.color = '#7dd3fc';
        feedback.style.border = '1px solid rgba(56, 189, 248, 0.3)';
        feedback.innerHTML = '<span class="spinner" style="display:inline-block;width:12px;height:12px;border-width:2px;margin-right:6px;"></span> Querying ADB daemon for connected devices...';
    }

    try {
        const res = await fetch('/api/mobile/device');
        const d = await res.json();
        await checkGlobalDevice();

        if (d.connected && d.active_device) {
            if (feedback) {
                feedback.style.background = 'rgba(16, 185, 129, 0.15)';
                feedback.style.color = '#6ee7b7';
                feedback.style.border = '1px solid rgba(16, 185, 129, 0.3)';
                feedback.innerHTML = `✅ Found Online Device: <strong>${d.active_device.name || d.active_device.id}</strong> (ADB Status: ${d.active_device.status})`;
            }
            setTimeout(() => {
                closeDeviceOfflineModal();
            }, 1300);
        } else {
            if (feedback) {
                feedback.style.background = 'rgba(244, 63, 94, 0.15)';
                feedback.style.color = '#fca5a5';
                feedback.style.border = '1px solid rgba(244, 63, 94, 0.3)';
                feedback.innerHTML = '❌ No active device detected by ADB. Please ensure phone is connected via USB with USB debugging enabled, and tap Allow on device.';
            }
        }
    } catch (err) {
        if (feedback) {
            feedback.style.background = 'rgba(244, 63, 94, 0.15)';
            feedback.style.color = '#fca5a5';
            feedback.innerHTML = `⚠️ Error querying ADB: ${err}`;
        }
    } finally {
        if (btn) btn.disabled = false;
    }
}

async function isDeviceConnected() {
    try {
        const res = await fetch('/api/mobile/device');
        const d = await res.json();
        return !!(d.connected && d.active_device);
    } catch (_) {
        return false;
    }
}

async function runSelectedMobileTests() {
    // 1. Mandatory Device Check before execution
    const connected = await isDeviceConnected();
    if (!connected) {
        showDeviceOfflineModal('Android / iOS Device Not Connected. Real mobile automation requires an attached physical phone with USB debugging enabled.');
        return;
    }

    const tests = [];
    document.querySelectorAll('.mobile-test-item').forEach(item => {
        if (item.style.display !== 'none') {
            const chk = item.querySelector('.mobile-chk');
            if (chk && chk.checked) {
                tests.push(chk.value);
            }
        }
    });
    if (tests.length === 0) {
        alert('Please select at least one visible mobile test case.');
        return;
    }
    executeMobile(tests);
}

async function runSingleMobileTest(testId) {
    // Mandatory Device Check before execution
    const connected = await isDeviceConnected();
    if (!connected) {
        showDeviceOfflineModal(`Cannot run ${testId}: Android / iOS Device Not Connected. Please connect a test phone to this workstation.`);
        return;
    }
    executeMobile([testId]);
}

async function executeMobile(tests) {
    document.getElementById('btnRunMobile').disabled = true;
    document.getElementById('btnStopMobile').disabled = false;
    document.getElementById('mobileTerminalBody').innerHTML = '';

    // Clear previous card status tags
    document.querySelectorAll('.mobile-test-item').forEach(item => {
        item.classList.remove('item-executing', 'item-passed', 'item-failed');
        const tag = item.querySelector('.test-status-tag');
        if (tag) tag.remove();
        const playBtn = item.querySelector('.btn-single-run');
        if (playBtn) playBtn.textContent = '▶';
    });

    try {
        const res = await fetch('/api/mobile/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tests })
        });
        const d = await res.json();
        if (d.status !== 'ok') {
            document.getElementById('btnRunMobile').disabled = false;
            document.getElementById('btnStopMobile').disabled = true;
            if (d.device_offline || (d.message && d.message.includes('Device Not Connected'))) {
                showDeviceOfflineModal(d.message);
            } else {
                alert(d.message || 'Mobile execution error.');
            }
        }
    } catch (e) {
        document.getElementById('btnRunMobile').disabled = false;
        document.getElementById('btnStopMobile').disabled = true;
        alert(`Failed to launch mobile execution: ${e}`);
    }
}

async function abortMobileTests() {
    const stopBtn = document.getElementById('btnStopMobile');
    if (stopBtn) stopBtn.disabled = true;
    try {
        await fetch('/api/mobile/abort', { method: 'POST' });
        // Immediately reflect aborted state on UI without waiting for next poll tick
        const badge = document.getElementById('mobileStatusBadge');
        if (badge) {
            badge.className = 'status-indicator-badge aborted';
            badge.textContent = 'ABORTED';
        }
        const title = document.getElementById('mobileStatusTitle');
        if (title) title.textContent = 'Execution Aborted Immediately';
        const sub = document.getElementById('mobileStatusSub');
        if (sub) sub.textContent = 'Mobile suite halted by user request.';
        document.getElementById('btnRunMobile').disabled = false;
        
        document.querySelectorAll('.mobile-test-item').forEach(item => {
            if (item.classList.contains('item-executing')) {
                item.classList.remove('item-executing');
                const tag = item.querySelector('.test-status-tag');
                if (tag) {
                    tag.className = 'test-status-tag aborted';
                    tag.textContent = '🛑 ABORTED';
                }
                const playBtn = item.querySelector('.btn-single-run');
                if (playBtn) playBtn.textContent = '▶';
            }
        });
    } catch (e) {
        console.error('Abort mobile error:', e);
    }
}

async function pollMobileStatus() {
    try {
        const res = await fetch('/api/mobile/status');
        const d = await res.json();
        const badge = document.getElementById('mobileStatusBadge');
        const title = document.getElementById('mobileStatusTitle');
        const sub = document.getElementById('mobileStatusSub');
        const currentRunningId = d.current_test_id || '';

        if (d.is_running) {
            badge.className = 'status-indicator-badge running';
            badge.textContent = 'RUNNING';
            title.textContent = `Running: ${currentRunningId || 'Mobile Test'}`;
            sub.textContent = d.current_test || 'Appium driver executing gestures & assertions...';
            document.getElementById('btnRunMobile').disabled = true;
            document.getElementById('btnStopMobile').disabled = false;
        } else {
            document.getElementById('btnRunMobile').disabled = false;
            document.getElementById('btnStopMobile').disabled = true;
            if (d.status === 'completed') {
                badge.className = 'status-indicator-badge completed';
                badge.textContent = 'COMPLETE';
                title.textContent = 'Mobile Run Complete';
            } else if (d.status === 'aborted') {
                badge.className = 'status-indicator-badge aborted';
                badge.textContent = 'ABORTED';
                title.textContent = 'Mobile Run Aborted';
            } else {
                badge.className = 'status-indicator-badge idle';
                badge.textContent = 'IDLE';
                title.textContent = 'Appium Mobile Engine Idle';
            }
        }

        document.getElementById('mobileMetricCompleted').textContent = `${d.completed} / ${d.total}`;
        document.getElementById('mobileMetricPassed').textContent = d.passed;
        document.getElementById('mobileMetricFailed').textContent = d.failed;
        document.getElementById('mobileMetricDuration').textContent = `${d.duration}s`;

        // Update Card Highlights and Execution Badges in the Left Explorer
        document.querySelectorAll('.mobile-test-item').forEach(item => {
            const tid = item.getAttribute('data-id');
            const playBtn = item.querySelector('.btn-single-run');
            let statusTag = item.querySelector('.test-status-tag');
            if (!statusTag) {
                statusTag = document.createElement('span');
                statusTag.className = 'test-status-tag';
                const metaTop = item.querySelector('.test-top');
                if (metaTop) metaTop.appendChild(statusTag);
            }

            if (d.is_running && tid === currentRunningId) {
                item.classList.add('item-executing');
                statusTag.className = 'test-status-tag running';
                statusTag.textContent = '⏳ RUNNING';
                if (playBtn) playBtn.textContent = '⏳';
                // Auto-scroll into view smoothly if not visible
                if (!item.hasAttribute('data-scrolled-active')) {
                    item.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
                    item.setAttribute('data-scrolled-active', 'true');
                }
            } else {
                item.classList.remove('item-executing');
                item.removeAttribute('data-scrolled-active');
                if (playBtn && playBtn.textContent === '⏳') playBtn.textContent = '▶';

                // Check completed result from test_results
                if (d.test_results && d.test_results[tid]) {
                    const r = d.test_results[tid];
                    if (r === 'PASSED') {
                        item.classList.add('item-passed');
                        item.classList.remove('item-failed');
                        statusTag.className = 'test-status-tag passed';
                        statusTag.textContent = '✓ PASS';
                    } else if (r === 'FAILED') {
                        item.classList.add('item-failed');
                        item.classList.remove('item-passed');
                        statusTag.className = 'test-status-tag failed';
                        statusTag.textContent = '✗ FAIL';
                    } else if (r === 'ABORTED') {
                        statusTag.className = 'test-status-tag aborted';
                        statusTag.textContent = '🛑 ABORTED';
                    }
                }
            }
        });

        // Update logs
        const logRes = await fetch('/api/mobile/logs');
        const logData = await logRes.json();
        const term = document.getElementById('mobileTerminalBody');
        term.innerHTML = logData.logs.map(l => `<div class="term-line">${l}</div>`).join('');
        term.scrollTop = term.scrollHeight;
    } catch (_) {}
}

function clearMobileLogs() { document.getElementById('mobileTerminalBody').innerHTML = ''; }
function copyMobileLogs() {
    navigator.clipboard.writeText(document.getElementById('mobileTerminalBody').innerText);
    alert('Mobile logs copied to clipboard.');
}
function openMobileReport() { window.open('/report', '_blank'); }

// ==============================================================================
// 4. E2E WORKFLOWS (CROSS-PLATFORM PIPELINE)
// ==============================================================================
let e2eIsHeadless = false;

function setE2EHeadless(headless) {
    e2eIsHeadless = headless;
    const btnVis = document.getElementById('btnE2EVisible');
    const btnHdl = document.getElementById('btnE2EHeadless');
    if (btnVis) btnVis.classList.toggle('active', !headless);
    if (btnHdl) btnHdl.classList.toggle('active', headless);
}

function onWorkflowChange() {
    const wfSelect = document.getElementById('e2eWorkflowSelect');
    const subtitle = document.getElementById('e2eWorkflowSubtitle');
    if (wfSelect && subtitle) {
        if (wfSelect.value === 'WF-01') {
            subtitle.textContent = 'WF-01: End-to-End Charger Onboarding, OCPP 1.6-J Handshake & Appium Verification';
        } else if (wfSelect.value === 'WF-02') {
            subtitle.textContent = 'WF-02: Remote In-App RFID & Mobile Charging Session (Coming Soon)';
        } else if (wfSelect.value === 'WF-03') {
            subtitle.textContent = 'WF-03: Dynamic Tariff Update & Mobile App Price Sync (Coming Soon)';
        }
    }
}

async function refreshMobileDevices() {
    const btn = document.getElementById('btnRefreshE2EDevices');
    if (btn) btn.classList.add('rotating');
    try {
        const res = await fetch('/api/mobile/device');
        const data = await res.json();
        const sel = document.getElementById('e2eDeviceSelect');
        if (sel) {
            sel.innerHTML = '';
            if (data.devices && data.devices.length > 0) {
                data.devices.forEach(d => {
                    const opt = document.createElement('option');
                    opt.value = d.id;
                    opt.textContent = `📱 ${d.name} (${d.id}) - ONLINE`;
                    sel.appendChild(opt);
                });
            } else {
                const opt1 = document.createElement('option');
                opt1.value = 'OnePlus 11R 5G';
                opt1.textContent = '📱 OnePlus 11R 5G (Android 14) - Preset';
                sel.appendChild(opt1);
            }
            const optIos = document.createElement('option');
            optIos.value = 'iOS Device';
            optIos.textContent = '🍎 iPhone / iPad (iOS 17)';
            sel.appendChild(optIos);
        }
    } catch (e) {
        console.error('Failed to refresh devices:', e);
    } finally {
        if (btn) setTimeout(() => btn.classList.remove('rotating'), 600);
    }
}

function openE2EReport() {
    window.open('/reports/e2e_step1/report.html', '_blank');
}

function openEvidenceModal(src, title) {
    const modal = document.getElementById('evidenceModalOverlay');
    const img = document.getElementById('evidenceModalImg');
    const titleEl = document.getElementById('evidenceModalTitle');
    const captionEl = document.getElementById('evidenceModalCaption');
    const linkEl = document.getElementById('evidenceModalOpenLink');
    if (modal && img) {
        img.src = src;
        if (titleEl) titleEl.textContent = title || 'Verification Evidence Proof';
        if (captionEl) captionEl.textContent = src;
        if (linkEl) linkEl.href = src;
        modal.style.display = 'flex';
    }
}

function closeEvidenceModal(e) {
    const modal = document.getElementById('evidenceModalOverlay');
    if (modal) modal.style.display = 'none';
}

function renderE2EStepsTable(steps) {
    const tbody = document.getElementById('e2eStepsTableBody');
    if (!tbody || !steps) return;

    let html = '';
    let passedCount = 0;
    let runningCount = 0;
    let pendingCount = 0;

    steps.forEach(s => {
        if (s.status === 'passed') passedCount++;
        else if (s.status === 'running') runningCount++;
        else pendingCount++;

        let phaseClass = 'phase-web';
        if (s.platform && s.platform.includes('IoT')) phaseClass = 'phase-iot';
        else if (s.platform && s.platform.includes('Mobile')) phaseClass = 'phase-mobile';

        let statusIcon = '';
        if (s.status === 'running') {
            statusIcon = '<span class="spinner" style="width:10px;height:10px;border-width:2px;display:inline-block;margin-right:4px;"></span>';
        } else if (s.status === 'passed') {
            statusIcon = '✓ ';
        } else if (s.status === 'failed') {
            statusIcon = '✗ ';
        }

        let proofHtml = '<span class="no-evidence">Awaiting Step</span>';
        if (s.screenshot) {
            proofHtml = `
                <a class="step-thumb-link" onclick="openEvidenceModal('${s.screenshot}', '${(s.title || '').replace(/'/g, "\\'")}')" title="Click to view verification screenshot">
                    <img class="step-thumb" src="${s.screenshot}" alt="Proof" onerror="this.parentElement.innerHTML='<span class=\\'no-evidence\\'>Evidence saved</span>';">
                    <span class="thumb-label">🔍 Proof</span>
                </a>
            `;
        }

        const isRunning = s.status === 'running';

        html += `
            <tr class="e2e-step-row ${isRunning ? 'step-row-running' : ''}" id="e2eStepRow-${s.index}">
                <td class="step-num-col">${s.index}</td>
                <td><span class="step-phase-badge ${phaseClass}">${s.platform || s.phase}</span></td>
                <td>
                    <div class="step-title-cell">
                        <span class="step-title-text">${s.title}</span>
                        <span class="step-summary-text">${s.summary}</span>
                    </div>
                </td>
                <td>
                    <span class="step-badge ${s.status}">${statusIcon}${s.status.toUpperCase()}</span>
                </td>
                <td>${proofHtml}</td>
                <td style="text-align: right;">
                    <button class="btn-step-run" id="btnRunStepRow-${s.index}" onclick="launchE2EStep(${s.step_group || s.index})" title="Execute Step">
                        ▶ Run
                    </button>
                </td>
            </tr>
        `;
    });

    tbody.innerHTML = html;

    const elTotal = document.getElementById('e2eTotalCount');
    const elPassed = document.getElementById('e2ePassedCount');
    const elRunningPill = document.getElementById('e2eRunningPill');
    const elRunning = document.getElementById('e2eRunningCount');
    const elPending = document.getElementById('e2ePendingCount');

    if (elTotal) elTotal.textContent = steps.length;
    if (elPassed) elPassed.textContent = passedCount;
    if (elRunning) elRunning.textContent = runningCount;
    if (elRunningPill) elRunningPill.style.display = runningCount > 0 ? 'inline-flex' : 'none';
    if (elPending) elPending.textContent = pendingCount;

    // Dynamically update visual workflow progress bar
    const progressBar = document.getElementById('e2eWorkflowProgressBar');
    if (progressBar && steps.length > 0) {
        const pct = Math.round((passedCount / steps.length) * 100);
        progressBar.style.width = `${pct}%`;
    }
}

async function launchE2EWorkflow() {
    return launchE2EStep(0);
}

async function launchE2EStep(stepNum) {
    const citySelect = document.getElementById('e2eCitySelect');
    const wfSelect = document.getElementById('e2eWorkflowSelect');
    const devSelect = document.getElementById('e2eDeviceSelect');

    const payload = {
        workflow_id: wfSelect ? wfSelect.value : 'WF-01',
        step: stepNum,
        city: citySelect ? citySelect.value : '',
        client: 'chargein',
        headless: e2eIsHeadless,
        device: devSelect ? devSelect.value : ''
    };

    const launchBtn = document.getElementById('btnLaunchE2E');
    const stopBtn = document.getElementById('btnStopE2E');
    if (launchBtn) launchBtn.disabled = true;
    if (stopBtn) stopBtn.disabled = false;

    // Disable all run buttons
    document.querySelectorAll('.btn-step-run').forEach(b => b.disabled = true);

    try {
        const res = await fetch('/api/e2e/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (d.status !== 'ok') {
            alert(d.message || 'Error launching E2E pipeline.');
            if (launchBtn) launchBtn.disabled = false;
            if (stopBtn) stopBtn.disabled = true;
            document.querySelectorAll('.btn-step-run').forEach(b => b.disabled = false);
        }
    } catch (e) {
        alert(`Failed to launch E2E: ${e}`);
        if (launchBtn) launchBtn.disabled = false;
        if (stopBtn) stopBtn.disabled = true;
        document.querySelectorAll('.btn-step-run').forEach(b => b.disabled = false);
    }
}

async function stopE2EWorkflow() {
    try {
        await fetch('/api/e2e/stop', { method: 'POST' });
    } catch (e) {
        console.error('Stop E2E error:', e);
    }
}

async function pollE2EStatus() {
    try {
        const res = await fetch('/api/e2e/status');
        const d = await res.json();

        // Render granular steps table & progress
        renderE2EStepsTable(d.steps || []);

        // Update live data bus cards
        const ctx = d.context || {};
        const stationName = ctx.station_name || ctx.station_title || '--';
        const stationId = ctx.station_id || '--';
        const chargerCode = ctx.charger_code || ctx.charger_id || '--';
        const city = ctx.city || '--';
        const lat = ctx.latitude ? parseFloat(ctx.latitude).toFixed(8) : null;
        const lon = ctx.longitude ? parseFloat(ctx.longitude).toFixed(8) : null;
        const ocppStatus = ctx.ocpp_status || (ctx.step2_status === 'PASSED' ? 'ONLINE' : 'STANDBY');
        const mapEnabled = ctx.map_enabled || ctx.step3_status === 'PASSED';
        const mobileVerified = ctx.mobile_verified || ctx.step4_status === 'PASSED';

        const elStName = document.getElementById('ctxStationName');
        const elStId = document.getElementById('ctxStationId');
        const elChCode = document.getElementById('ctxChargerCode');
        const elCity = document.getElementById('ctxCity');
        const elCoords = document.getElementById('ctxCoordinates');
        const elOcpp = document.getElementById('ctxOcppStatus');
        const elMap = document.getElementById('ctxMapStatus');
        const elMob = document.getElementById('ctxMobileStatus');

        if (elStName) elStName.textContent = stationName;
        if (elStId) elStId.textContent = stationId;
        if (elChCode) elChCode.textContent = chargerCode;
        if (elCity) elCity.textContent = city;
        if (elCoords) elCoords.textContent = (lat && lon) ? `${lat}, ${lon}` : '--';
        
        if (elOcpp) {
            const isOnline = ocppStatus === 'ONLINE';
            elOcpp.innerHTML = `<span class="pulse-dot ${isOnline ? 'green' : 'amber'}"></span> ${ocppStatus}`;
        }
        if (elMap) {
            elMap.textContent = mapEnabled ? 'ACTIVE (Visible on Map)' : 'DISABLED (Pending Toggle)';
            elMap.style.color = mapEnabled ? 'var(--accent-green)' : 'var(--text-dim)';
        }
        if (elMob) {
            elMob.textContent = mobileVerified ? 'VERIFIED (Green Pin)' : 'Standby for Appium';
            elMob.style.color = mobileVerified ? 'var(--accent-green)' : 'var(--text-muted)';
        }

        // Update live data bus raw JSON
        const rawPre = document.getElementById('e2eDataBusJson');
        if (rawPre) rawPre.textContent = JSON.stringify(ctx, null, 2);

        // Update buttons
        const launchBtn = document.getElementById('btnLaunchE2E');
        const stopBtn = document.getElementById('btnStopE2E');
        if (launchBtn) launchBtn.disabled = d.is_running;
        if (stopBtn) stopBtn.disabled = !d.is_running;
        document.querySelectorAll('.btn-step-run').forEach(b => b.disabled = d.is_running);

        // Update terminal logs
        const term = document.getElementById('e2eTerminalBody');
        if (term && d.logs) {
            term.innerHTML = d.logs.map(l => `<div class="term-line">${l}</div>`).join('');
            term.scrollTop = term.scrollHeight;
        }
    } catch (_) {}
}

function clearE2ELogs() { 
    const term = document.getElementById('e2eTerminalBody');
    if (term) term.innerHTML = ''; 
}

// ==============================================================================
// 5. DEFECT COCKPIT (BUGS & SHAREPOINT)
// ==============================================================================
let cachedCockpitBugs = [];
try {
    const _initEl = document.getElementById('initialBugsData');
    if (_initEl && _initEl.textContent) {
        cachedCockpitBugs = JSON.parse(_initEl.textContent);
    }
} catch (_) {}
let activeCockpitBugFilter = 'all';
let cockpitBugSearchText = '';
let currentBugSortCol = 'bug_id';
let currentBugSortDir = 'desc';

function sortCockpitBugs(col) {
    if (currentBugSortCol === col) {
        currentBugSortDir = (currentBugSortDir === 'asc') ? 'desc' : 'asc';
    } else {
        currentBugSortCol = col;
        currentBugSortDir = (col === 'actions' || col === 'title' || col === 'module') ? 'asc' : 'desc';
    }
    updateBugSortHeaderIndicators();
    renderCockpitBugsTable();
}

function updateBugSortHeaderIndicators() {
    const cols = ['bug_id', 'title', 'module', 'priority', 'sharepoint_id', 'actions'];
    const map = {
        'bug_id': { th: 'thBugId', icon: 'sortIconBugId' },
        'title': { th: 'thTitle', icon: 'sortIconTitle' },
        'module': { th: 'thModule', icon: 'sortIconModule' },
        'priority': { th: 'thPriority', icon: 'sortIconPriority' },
        'sharepoint_id': { th: 'thSpId', icon: 'sortIconSpId' },
        'actions': { th: 'thActions', icon: 'sortIconActions' }
    };

    cols.forEach(c => {
        const item = map[c];
        if (!item) return;
        const thEl = document.getElementById(item.th);
        const iconEl = document.getElementById(item.icon);
        if (!thEl || !iconEl) return;

        if (c === currentBugSortCol) {
            thEl.classList.add('active-sort');
            iconEl.textContent = (currentBugSortDir === 'asc') ? '▲' : '▼';
            iconEl.style.opacity = '1';
        } else {
            thEl.classList.remove('active-sort');
            iconEl.textContent = '↕';
            iconEl.style.opacity = '0.5';
        }
    });
}

async function setBugStatus(bugId, newStatus) {
    try {
        const res = await fetch(`/api/bugs/${bugId}/set_status`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: newStatus })
        });
        const d = await res.json();
        if (d.status === 'ok') {
            await loadBugsTable();
            if (typeof loadRegressionTests === 'function') {
                loadRegressionTests();
            }
        } else {
            alert(d.message || 'Error updating bug status');
        }
    } catch (err) {
        alert(`Failed to set bug status: ${err}`);
    }
}

function renderCockpitBugsTable() {
    const tbody = document.getElementById('bugsTableBody');
    if (!tbody) return;

    const q = cockpitBugSearchText.toLowerCase().trim();
    let visibleRows = '';
    let visibleCount = 0;

    // 1. Filter bugs matching search and category filter
    const filteredBugs = cachedCockpitBugs.filter(b => {
        const isFixed = b.status === 'fixed' || b.status === 'verified_fixed';
        const isDiscarded = b.status === 'discarded';
        const isSp = (!!b.sharepoint_item_id || b.status === 'logged') && !isFixed && !isDiscarded;
        const isDraft = !isSp && !isDiscarded && !isFixed;

        let match = false;
        if (activeCockpitBugFilter === 'all') match = true;
        else if (activeCockpitBugFilter === 'logged') match = isSp;
        else if (activeCockpitBugFilter === 'fixed') match = isFixed;
        else if (activeCockpitBugFilter === 'draft') match = isDraft;
        else if (activeCockpitBugFilter === 'discarded') match = isDiscarded;

        if (!match) return false;

        const text = `${b.bug_id || ''} ${b.title || ''} ${b.module || ''} ${b.sharepoint_item_id || ''} ${b.status || ''} ${b.priority || ''}`.toLowerCase();
        if (q && !text.includes(q)) return false;

        return true;
    });

    // 2. Sort filteredBugs by active column
    const priorityWeight = {
        'critical': 4,
        'high': 3,
        'medium': 2,
        'low': 1
    };

    filteredBugs.sort((a, b) => {
        let diff = 0;
        if (currentBugSortCol === 'bug_id') {
            const numA = parseInt((a.bug_id || '').replace(/\D/g, ''), 10) || 0;
            const numB = parseInt((b.bug_id || '').replace(/\D/g, ''), 10) || 0;
            diff = numA - numB;
        } else if (currentBugSortCol === 'priority') {
            const pA = priorityWeight[(a.priority || 'medium').toLowerCase()] || 0;
            const pB = priorityWeight[(b.priority || 'medium').toLowerCase()] || 0;
            diff = pA - pB;
        } else if (currentBugSortCol === 'sharepoint_id') {
            const idA = parseInt(a.sharepoint_item_id || 0, 10) || 0;
            const idB = parseInt(b.sharepoint_item_id || 0, 10) || 0;
            diff = idA - idB;
        } else if (currentBugSortCol === 'actions') {
            const getRank = b => {
                if (b.status === 'fixed' || b.status === 'verified_fixed') return 1;
                if (b.sharepoint_item_id || b.status === 'logged') return 2;
                if (b.status === 'discarded') return 4;
                return 3;
            };
            diff = getRank(a) - getRank(b);
        } else if (currentBugSortCol === 'title') {
            diff = (a.title || '').localeCompare(b.title || '');
        } else if (currentBugSortCol === 'module') {
            diff = (a.module || '').localeCompare(b.module || '');
        }

        return (currentBugSortDir === 'asc') ? diff : -diff;
    });

    // 3. Render rows
    filteredBugs.forEach(b => {
        const isFixed = b.status === 'fixed' || b.status === 'verified_fixed';
        const isDiscarded = b.status === 'discarded';
        const isSp = (!!b.sharepoint_item_id || b.status === 'logged') && !isFixed && !isDiscarded;

        visibleCount++;

        const spDisplay = (b.sharepoint_item_id)
            ? `<a href="https://technologyperspective.sharepoint.com/electreefi/Lists/PortalIssuesV2/DispForm.aspx?ID=${b.sharepoint_item_id}" target="_blank" class="sp-id-link">#${b.sharepoint_item_id}</a>`
            : (isDiscarded ? `<span style="color: var(--accent-rose); opacity: 0.85; font-size: 12px;">Discarded</span>` : `<span style="color: var(--text-dim);">Local Only</span>`);

        let actionBtn = '';
        if (isFixed) {
            actionBtn = `
            <div style="display: flex; gap: 6px; align-items: center;">
                <span style="color: #10b981; font-weight: 700; font-size: 12px;">✅ Fixed</span>
                <button class="btn-restore-bug" onclick="event.stopPropagation(); setBugStatus('${b.bug_id}', 'logged')" style="background: rgba(56,189,248,0.12); color: #38bdf8; border: 1px solid rgba(56,189,248,0.35); padding: 4px 8px; border-radius: 6px; font-size: 11px; cursor: pointer; font-weight: 600;" title="Reopen this bug">↩ Reopen</button>
            </div>`;
        } else if (isSp) {
            actionBtn = `
            <div style="display: flex; gap: 6px; align-items: center;">
                <span style="color: var(--accent-green); font-weight:700;">✓ Synced</span>
                <button onclick="event.stopPropagation(); setBugStatus('${b.bug_id}', 'fixed')" style="background: rgba(16,185,129,0.16); color: #10b981; border: 1px solid rgba(16,185,129,0.4); padding: 4px 8px; border-radius: 6px; font-size: 11px; cursor: pointer; font-weight: 700;" title="Mark as fixed after re-testing">✅ Fixed</button>
            </div>`;
        } else if (isDiscarded) {
            actionBtn = `
            <div style="display: flex; gap: 6px; align-items: center;">
                <span style="color: var(--accent-rose); font-weight: 700; font-size: 11.5px;">Discarded</span>
                <button class="btn-restore-bug" onclick="event.stopPropagation(); restoreBug('${b.bug_id}')" style="background: rgba(56,189,248,0.12); color: #38bdf8; border: 1px solid rgba(56,189,248,0.35); padding: 4px 8px; border-radius: 6px; font-size: 11px; cursor: pointer; font-weight: 600;" title="Restore back to draft">↩ Restore</button>
            </div>`;
        } else {
            actionBtn = `
            <div style="display: flex; gap: 6px; align-items: center;">
                <button class="btn-sp-sync" onclick="event.stopPropagation(); openDryRunModal('${b.bug_id}')" title="Validate and log to SharePoint">Log to SharePoint</button>
                <button class="btn-discard-bug" onclick="event.stopPropagation(); discardBug('${b.bug_id}')" style="background: rgba(244,63,94,0.14); color: #f43f5e; border: 1px solid rgba(244,63,94,0.45); padding: 5px 9px; border-radius: 6px; font-size: 11.5px; cursor: pointer; font-weight: 700; white-space: nowrap; transition: all 0.15s ease;" onmouseover="this.style.background='rgba(244,63,94,0.28)'" onmouseout="this.style.background='rgba(244,63,94,0.14)'" title="Discard this bug if not real">🗑️ Discard</button>
            </div>`;
        }

        let badgeClass = 'running';
        let statusText = (b.status || 'DRAFT').toUpperCase();
        if (isFixed) {
            badgeClass = 'passed';
            statusText = 'VERIFIED FIXED';
        } else if (isSp) {
            badgeClass = 'passed';
            statusText = 'SP LOCKED';
        } else if (isDiscarded) {
            badgeClass = 'failed';
            statusText = 'DISCARDED';
        }

        const rowStyle = isDiscarded ? 'opacity: 0.65;' : '';

        visibleRows += `
        <tr style="cursor: pointer; transition: background 0.15s ease; ${rowStyle}" onmouseover="this.style.background='rgba(56, 189, 248, 0.06)'" onmouseout="this.style.background=''" onclick="if (!event.target.closest('button, a')) window.open('/bugs/${b.bug_id}', '_blank')">
            <td style="font-family: var(--font-mono); font-weight: 700;"><a href="/bugs/${b.bug_id}" target="_blank" style="color: #38bdf8; text-decoration: none;" title="View details for ${b.bug_id}">${b.bug_id} ↗</a></td>
            <td><span class="step-badge ${badgeClass}" style="${isFixed ? 'border: 1px solid #10b981; color: #6ee7b7; background: rgba(16, 185, 129, 0.2);' : ''}">${statusText}</span></td>
            <td style="font-weight: 600;"><a href="/bugs/${b.bug_id}" target="_blank" style="color: #f1f5f9; text-decoration: none;" onmouseover="this.style.color='#38bdf8'" onmouseout="this.style.color='#f1f5f9'" title="View details for ${b.bug_id}">${b.title}</a></td>
            <td style="color: var(--text-muted);">${b.module || '--'}</td>
            <td><span class="test-sev sev-${(b.priority || 'medium').toLowerCase()}">${b.priority || 'Medium'}</span></td>
            <td>${spDisplay}</td>
            <td>${actionBtn}</td>
        </tr>
        `;
    });

    tbody.innerHTML = visibleRows || '<tr><td colspan="7" style="text-align:center; padding: 24px; color: var(--text-dim);">No bugs matching the selected filter.</td></tr>';
}

async function setCockpitBugFilter(filterType) {
    activeCockpitBugFilter = filterType;
    document.querySelectorAll('.filter-tabs .cockpit-filter-pill').forEach(btn => {
        const targetId = 'pillBug' + (
            filterType === 'all' ? 'All' :
            (filterType === 'logged' ? 'Logged' :
            (filterType === 'fixed' ? 'Fixed' :
            (filterType === 'draft' ? 'Draft' : 'Discarded')))
        );
        btn.classList.toggle('active', btn.id === targetId);
    });
    const statusSelect = document.getElementById('thStatusFilter');
    if (statusSelect) statusSelect.value = filterType;

    if (!cachedCockpitBugs || cachedCockpitBugs.length === 0) {
        await loadBugsTable();
    } else {
        renderCockpitBugsTable();
    }
}

function onCockpitBugSearch() {
    const input = document.getElementById('cockpitBugSearchInput');
    const clearBtn = document.getElementById('cockpitBugSearchClear');
    cockpitBugSearchText = input ? input.value : '';
    if (clearBtn) clearBtn.style.display = cockpitBugSearchText ? 'block' : 'none';
    renderCockpitBugsTable();
}

function clearCockpitBugSearch() {
    const input = document.getElementById('cockpitBugSearchInput');
    if (input) input.value = '';
    cockpitBugSearchText = '';
    const clearBtn = document.getElementById('cockpitBugSearchClear');
    if (clearBtn) clearBtn.style.display = 'none';
    renderCockpitBugsTable();
}

async function loadBugsTable() {
    const tbody = document.getElementById('bugsTableBody');
    tbody.innerHTML = '<tr><td colspan="7" class="loading-td">Fetching bugs from registry...</td></tr>';

    try {
        const res = await fetch('/api/bugs');
        const bugs = await res.json();

        // Sort newest bugs first (descending by BUG ID integer)
        bugs.sort((a, b) => {
            const numA = parseInt((a.bug_id || '').replace(/\D/g, ''), 10) || 0;
            const numB = parseInt((b.bug_id || '').replace(/\D/g, ''), 10) || 0;
            return numB - numA;
        });

        cachedCockpitBugs = bugs;

        let localDrafts = 0;
        let spLogged = 0;
        let fixedCount = 0;
        let discarded = 0;

        bugs.forEach(b => {
            const isFixed = b.status === 'fixed' || b.status === 'verified_fixed';
            const isDiscarded = b.status === 'discarded';
            const isSp = (!!b.sharepoint_item_id || b.status === 'logged') && !isFixed && !isDiscarded;
            if (isFixed) fixedCount++;
            else if (isSp) spLogged++;
            else if (isDiscarded) discarded++;
            else localDrafts++;
        });

        const bTotal = document.getElementById('bugTotalCount'); if (bTotal) bTotal.textContent = bugs.length;
        const bLocal = document.getElementById('bugLocalCount'); if (bLocal) bLocal.textContent = localDrafts;
        const bSp = document.getElementById('bugSpCount'); if (bSp) bSp.textContent = spLogged;
        const bFixed = document.getElementById('bugFixedCount'); if (bFixed) bFixed.textContent = fixedCount;

        const cAll = document.getElementById('cockpitCountAll'); if (cAll) cAll.textContent = bugs.length;
        const cLogged = document.getElementById('cockpitCountLogged'); if (cLogged) cLogged.textContent = spLogged;
        const cFixed = document.getElementById('cockpitCountFixed'); if (cFixed) cFixed.textContent = fixedCount;
        const cDraft = document.getElementById('cockpitCountDraft'); if (cDraft) cDraft.textContent = localDrafts;
        const cDiscarded = document.getElementById('cockpitCountDiscarded'); if (cDiscarded) cDiscarded.textContent = discarded;

        const hBugs = document.getElementById('headerBugsCount'); if (hBugs) hBugs.textContent = bugs.length;
        const bBadge = document.getElementById('bugsCountBadge'); if (bBadge) bBadge.textContent = spLogged;

        renderCockpitBugsTable();
    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="7" class="text-danger">Failed to load bugs: ${e}</td></tr>`;
    }
}

async function openDryRunModal(bugId) {
    const modal = document.getElementById('spModalOverlay');
    const body = document.getElementById('spModalBody');
    const footer = document.getElementById('spModalFooter');

    modal.style.display = 'flex';
    body.innerHTML = '<div class="term-line dim">⏳ Running SharePoint schema dry-run validation for ' + bugId + '...</div>';
    footer.innerHTML = '<button class="btn-secondary" onclick="closeSpModal()">Close</button>';

    try {
        const res = await fetch(`/api/bugs/${bugId}/sharepoint/preview`, { method: 'POST' });
        const d = await res.json();

        if (d.status === 'ok') {
            body.innerHTML = `
                <div style="color: var(--accent-green); font-weight: 700; margin-bottom: 10px;">✅ Dry-Run Validation Passed (0 Schema Errors)</div>
                <pre style="background: #060913; padding: 12px; border-radius: 6px; color: #94a3b8; overflow-x: auto;">${d.output}</pre>
            `;
            footer.innerHTML = `
                <button class="btn-secondary" onclick="closeSpModal()">Cancel</button>
                <button class="btn-run-master" style="background: var(--accent-green);" onclick="confirmLogBug('${bugId}')">Confirm & Push to SharePoint</button>
            `;
        } else {
            body.innerHTML = `
                <div style="color: var(--accent-rose); font-weight: 700; margin-bottom: 10px;">❌ Validation Error</div>
                <div style="color: #cbd5e1;">${d.message || d.output}</div>
            `;
        }
    } catch (e) {
        body.innerHTML = `<div class="text-danger">Error: ${e}</div>`;
    }
}

async function confirmLogBug(bugId) {
    const body = document.getElementById('spModalBody');
    const footer = document.getElementById('spModalFooter');
    body.innerHTML = '<div class="term-line dim">🚀 Pushing ' + bugId + ' and uploading attachments to SharePoint...</div>';
    footer.innerHTML = '';

    try {
        const res = await fetch(`/api/bugs/${bugId}/sharepoint/log`, { method: 'POST' });
        const d = await res.json();
        if (d.status === 'ok') {
            body.innerHTML = `
                <div style="color: var(--accent-green); font-weight: 800; font-size: 15px; margin-bottom: 10px;">🎉 Successfully Created on SharePoint!</div>
                <pre style="background: #060913; padding: 12px; border-radius: 6px; color: #94a3b8;">${d.output}</pre>
            `;
            footer.innerHTML = '<button class="btn-secondary" onclick="closeSpModal(); loadBugsTable();">Done</button>';
        } else {
            body.innerHTML = `<div class="text-danger">Log Error: ${d.message || d.output}</div>`;
            footer.innerHTML = '<button class="btn-secondary" onclick="closeSpModal()">Close</button>';
        }
    } catch (e) {
        body.innerHTML = `<div class="text-danger">Request Failed: ${e}</div>`;
        footer.innerHTML = '<button class="btn-secondary" onclick="closeSpModal()">Close</button>';
    }
}

function closeSpModal() {
    document.getElementById('spModalOverlay').style.display = 'none';
}

async function discardBug(bugId) {
    if (!confirm(`Are you sure you want to discard ${bugId}?\nThis marks the defect as not genuine / discarded.`)) return;
    try {
        const res = await fetch(`/api/bugs/${bugId}/discard`, { method: 'POST' });
        const d = await res.json();
        if (d.status === 'ok') {
            loadBugsTable();
        } else {
            alert(d.message || `Failed to discard ${bugId}`);
        }
    } catch (e) {
        alert(`Error: ${e}`);
    }
}

async function restoreBug(bugId) {
    if (!confirm(`Restore ${bugId} back to active draft?`)) return;
    try {
        const res = await fetch(`/api/bugs/${bugId}/restore`, { method: 'POST' });
        const d = await res.json();
        if (d.status === 'ok') {
            loadBugsTable();
        } else {
            alert(d.message || `Failed to restore ${bugId}`);
        }
    } catch (e) {
        alert(`Error: ${e}`);
    }
}

// ==============================================================================
// 6. GLOBAL ADB DEVICE HEARTBEAT
// ==============================================================================
async function pollAdbDevice() {
    try {
        const res = await fetch('/api/mobile/device');
        const d = await res.json();
        const lbl = document.getElementById('globalDeviceName');
        if (d.connected && d.active_device) {
            lbl.textContent = `${d.active_device.name} (Online)`;
            document.getElementById('globalDevicePill').style.borderColor = 'rgba(16, 185, 129, 0.4)';
        } else {
            lbl.textContent = 'No Device (Offline)';
            document.getElementById('globalDevicePill').style.borderColor = 'rgba(244, 63, 94, 0.4)';
        }
    } catch (_) {}
}

// Global Polling Loop
function initCockpit() {
    const hash = window.location.hash.replace('#', '');
    if (hash && ['dashboard', 'web', 'mobile', 'e2e', 'evuat', 'bugs', 'regression', 'reports', 'vida'].includes(hash)) {
        switchTab(hash);
    } else {
        switchTab('dashboard');
    }
    loadWebTests('chargein');
    if (typeof onMobileClientChanged === 'function') {
        onMobileClientChanged('chargein_android');
    }

    // Always fetch bugs and regression tests immediately
    loadBugsTable();
    loadRegressionTests();
    pollAdbDevice();

    setInterval(() => {
        if (activeTab === 'web') pollWebStatus();
        if (activeTab === 'mobile') pollMobileStatus();
        if (activeTab === 'e2e') pollE2EStatus();
        if (activeTab === 'regression') pollRegressionStatus();
        if (activeTab === 'evuat') pollEvuatStatus();
    }, 1500);

    setInterval(pollAdbDevice, 8000);
}

if (document.readyState === 'loading') {
    window.addEventListener('DOMContentLoaded', initCockpit);
} else {
    initCockpit();
}


// ==============================================================================
// 7. REGRESSION TEST CASES & LIVE RE-VERIFICATION (ALL 22 SHAREPOINT DEFECTS)
// ==============================================================================
let regressionPolling = false;
let cachedRegressionTests = [];
let activeRegressionFilter = 'all'; // 'all', 'pending', 'fixed'
let regressionSearchText = '';

async function loadRegressionTests() {
    const container = document.getElementById('regressionCardsContainer');
    if (!container) return;

    try {
        const res = await fetch('/api/regression/tests');
        const tests = await res.json();

        if (!tests || tests.length === 0) {
            container.innerHTML = '<div style="color: var(--text-dim); padding: 20px;">No regression test cases defined.</div>';
            return;
        }

        cachedRegressionTests = tests;

        let pendingCount = 0;
        let passedCount = 0;

        tests.forEach(t => {
            const isFixed = t.status === 'verified_fixed' || t.last_result === 'PASSED';
            if (isFixed) passedCount++;
            else pendingCount++;
        });

        const elTotal = document.getElementById('regTotalCount');
        const elPending = document.getElementById('regPendingCount');
        const elPassed = document.getElementById('regPassedCount');
        const elBadge = document.getElementById('regressionCountBadge');

        const pillAll = document.getElementById('regPillCountAll');
        const pillPending = document.getElementById('regPillCountPending');
        const pillFixed = document.getElementById('regPillCountFixed');

        if (elTotal) elTotal.textContent = tests.length;
        if (elPending) elPending.textContent = pendingCount;
        if (elPassed) elPassed.textContent = passedCount;
        if (elBadge) elBadge.textContent = tests.length;

        if (pillAll) pillAll.textContent = tests.length;
        if (pillPending) pillPending.textContent = pendingCount;
        if (pillFixed) pillFixed.textContent = passedCount;

        renderRegressionCards();
    } catch (e) {
        container.innerHTML = `<div class="text-danger" style="padding: 20px;">Failed to load regression test cases: ${e}</div>`;
    }
}

function renderRegressionCards() {
    const container = document.getElementById('regressionCardsContainer');
    if (!container) return;

    const q = regressionSearchText.toLowerCase().trim();
    let visibleCount = 0;
    let html = '';

    cachedRegressionTests.forEach(t => {
        const isFixed = t.status === 'verified_fixed' || t.last_result === 'PASSED';

        let match = false;
        if (activeRegressionFilter === 'all') match = true;
        else if (activeRegressionFilter === 'fixed') match = isFixed;
        else if (activeRegressionFilter === 'pending') match = !isFixed;

        if (!match) return;

        const hay = `${t.id || ''} ${t.test_case_id || ''} ${t.bug_id || ''} ${t.title || ''} ${t.module || ''} ${t.sharepoint_item_id || ''}`.toLowerCase();
        if (q && !hay.includes(q)) return;

        visibleCount++;

        const badgeClass = isFixed ? 'passed' : 'running';
        const statusLabel = isFixed ? 'VERIFIED FIXED' : 'PENDING DEV FIX';
        const statusColor = isFixed ? '#10b981' : '#f59e0b';

        const stepsList = (t.steps || []).map(s => `<li style="margin-bottom: 4px; color: #cbd5e1;">${s}</li>`).join('');
        const preList = (t.precondition || []).map(p => `<li style="margin-bottom: 2px; color: #94a3b8;">${p}</li>`).join('');

        const spLink = t.sharepoint_item_id
            ? `<a href="https://technologyperspective.sharepoint.com/electreefi/Lists/PortalIssuesV2/DispForm.aspx?ID=${t.sharepoint_item_id}" target="_blank" style="display:inline-flex; align-items:center; gap:4px; font-weight:700; color:#38bdf8; background:rgba(56,189,248,0.12); padding:2px 8px; border-radius:4px; text-decoration:none; border: 1px solid rgba(56,189,248,0.3); font-size: 11.5px;" title="Open locked issue in SharePoint">🔒 SharePoint #${t.sharepoint_item_id} ↗</a>`
            : '';

        const toggleBtn = isFixed
            ? `<button class="btn-secondary" onclick="toggleRegressionFixed('${t.id}', 'pending_fix')" style="font-size: 13px; color: #f59e0b; border-color: rgba(245,158,11,0.4);" title="Mark back to pending dev fix"><span>↩</span> Reopen / Mark Pending</button>`
            : `<button class="btn-run-master" onclick="toggleRegressionFixed('${t.id}', 'verified_fixed')" style="background: linear-gradient(135deg, #10b981, #059669); padding: 8px 18px; font-size: 13px;" title="Mark defect as verified fixed after re-testing"><span>✅</span> Mark Verified Fixed</button>`;

        html += `
        <div class="regression-card" style="background: rgba(15, 23, 42, 0.7); border: 1px solid ${isFixed ? 'rgba(16, 185, 129, 0.35)' : 'rgba(56, 189, 248, 0.25)'}; border-radius: 12px; padding: 20px; margin-bottom: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.4); transition: border-color 0.2s ease;">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 15px; margin-bottom: 12px;">
                <div>
                    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 6px; flex-wrap: wrap;">
                        <span style="font-family: var(--font-mono); font-weight: 800; font-size: 14px; color: #38bdf8; background: rgba(56, 189, 248, 0.15); padding: 3px 8px; border-radius: 6px; border: 1px solid rgba(56, 189, 248, 0.3);">${t.test_case_id || t.id}</span>
                        <span style="font-family: var(--font-mono); font-size: 13px; color: var(--text-dim);">Linked Bug: <a href="/bugs/${t.bug_id}" target="_blank" style="color: #f43f5e; font-weight: 700; text-decoration: none;">${t.bug_id} ↗</a></span>
                        ${spLink}
                        <span style="font-size: 12px; color: #94a3b8; background: rgba(255,255,255,0.06); padding: 2px 8px; border-radius: 4px;">Platform: ${t.platform || 'Android'}</span>
                        <span style="font-size: 12px; color: #a5b4fc; background: rgba(99, 102, 241, 0.15); padding: 2px 8px; border-radius: 4px;">Module: ${t.module || 'General'}</span>
                    </div>
                    <h3 style="font-size: 16px; font-weight: 700; color: #f8fafc; margin: 0 0 6px 0;">${t.title}</h3>
                    <p style="font-size: 13px; color: #94a3b8; margin: 0 0 10px 0; line-height: 1.5;">${t.description}</p>
                </div>
                <div style="text-align: right; flex-shrink: 0;">
                    <span class="step-badge ${badgeClass}" style="font-size: 12px; padding: 5px 12px; display: inline-block; margin-bottom: 6px; border: 1px solid ${statusColor};">${statusLabel}</span>
                    <div style="font-size: 11.5px; color: var(--text-dim); font-family: var(--font-mono);">Last Checked: ${t.last_run || 'Pending Re-test'}</div>
                </div>
            </div>

            <!-- Preconditions -->
            <div style="background: rgba(0, 0, 0, 0.25); border-left: 3px solid #38bdf8; padding: 10px 14px; border-radius: 0 6px 6px 0; margin-bottom: 14px;">
                <div style="font-size: 11.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; color: #38bdf8; margin-bottom: 4px;">Preconditions</div>
                <ul style="margin: 0; padding-left: 18px; font-size: 12.5px;">${preList}</ul>
            </div>

            <!-- Steps to Re-verify -->
            <div style="background: rgba(0, 0, 0, 0.2); border: 1px solid rgba(255,255,255,0.08); padding: 12px 14px; border-radius: 8px; margin-bottom: 14px;">
                <div style="font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; color: #f1f5f9; margin-bottom: 6px;">Steps to Re-verify Defect Fix</div>
                <ol style="margin: 0; padding-left: 20px; font-size: 13px; line-height: 1.6;">${stepsList}</ol>
            </div>

            <!-- Expected vs Actual Result -->
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 16px;">
                <div style="background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.25); border-radius: 8px; padding: 10px 12px;">
                    <div style="color: #10b981; font-weight: 700; font-size: 12px; margin-bottom: 4px;">✓ Expected Result (When Fixed)</div>
                    <div style="color: #cbd5e1; font-size: 12.5px; line-height: 1.4;">${t.expected_result}</div>
                </div>
                <div style="background: rgba(244, 63, 94, 0.08); border: 1px solid rgba(244, 63, 94, 0.25); border-radius: 8px; padding: 10px 12px;">
                    <div style="color: #f43f5e; font-weight: 700; font-size: 12px; margin-bottom: 4px;">✕ Current Defect Behavior</div>
                    <div style="color: #cbd5e1; font-size: 12.5px; line-height: 1.4;">${t.actual_result}</div>
                </div>
            </div>

            <!-- Action Toolbar -->
            <div style="display: flex; gap: 10px; align-items: center; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 14px; flex-wrap: wrap;">
                <button class="btn-run-master" id="btnRun-${t.id}" onclick="runRegressionTest('${t.id}')" style="background: linear-gradient(135deg, #0284c7, #0369a1); padding: 8px 18px; font-size: 13px;">
                    <span>▶</span> Re-verify On Device
                </button>
                ${toggleBtn}
                <a href="/bugs/${t.bug_id}" target="_blank" class="btn-secondary" style="margin-left: auto; text-decoration: none; font-size: 13px; color: #38bdf8;">
                    <span>🐞</span> View Full Bug Entry ↗
                </a>
            </div>
        </div>
        `;
    });

    container.innerHTML = html || '<div style="color: var(--text-dim); padding: 24px; text-align: center;">No regression test cases match the active filter.</div>';
}

function setRegressionFilter(type) {
    activeRegressionFilter = type;
    document.querySelectorAll('#tabContent-regression .cockpit-filter-pill').forEach(btn => {
        const targetId = 'pillReg' + (type === 'all' ? 'All' : (type === 'fixed' ? 'Fixed' : 'Pending'));
        btn.classList.toggle('active', btn.id === targetId);
    });
    renderRegressionCards();
}

function onRegressionSearch() {
    const input = document.getElementById('regressionSearchInput');
    regressionSearchText = input ? input.value : '';
    renderRegressionCards();
}

async function toggleRegressionFixed(rtcId, targetStatus) {
    try {
        const res = await fetch(`/api/regression/${rtcId}/toggle_fixed`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: targetStatus })
        });
        const d = await res.json();
        if (d.status === 'ok') {
            await loadRegressionTests();
            await loadBugsTable();
        } else {
            alert(d.message || 'Error updating regression status');
        }
    } catch (err) {
        alert(`Failed to toggle regression status: ${err}`);
    }
}

async function runRegressionTest(testId) {
    // Check device connection before launch
    const connected = await isDeviceConnected();
    if (!connected) {
        showDeviceOfflineModal(`Cannot launch ADB re-verification for ${testId}: Android / iOS Device Not Connected.`);
        return;
    }

    const btn = document.getElementById(`btnRun-${testId}`) || document.getElementById('btnRunRegressionAll');
    if (btn) btn.disabled = true;

    const term = document.getElementById('regressionTerminalBody');
    if (term) {
        term.innerHTML = `<div class="term-line" style="color: #38bdf8;">[INIT] Launching live ADB re-verification for ${testId} on connected device...</div>`;
    }

    try {
        const res = await fetch('/api/regression/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ test_id: testId })
        });
        const d = await res.json();
        if (d.status !== 'ok') {
            alert(d.message || 'Failed to start regression re-verification.');
            if (btn) btn.disabled = false;
        } else {
            regressionPolling = true;
        }
    } catch (e) {
        alert(`Error starting re-verification: ${e}`);
        if (btn) btn.disabled = false;
    }
}

async function runAllRegressionTests() {
    const connected = await isDeviceConnected();
    if (!connected) {
        showDeviceOfflineModal('Cannot launch automated re-verification suite: Android / iOS Device Not Connected.');
        return;
    }
    runRegressionTest('RTC-032');
}

async function pollRegressionStatus() {
    try {
        const res = await fetch('/api/regression/status');
        const d = await res.json();

        const term = document.getElementById('regressionTerminalBody');
        if (term && d.logs && d.logs.length > 0) {
            let logHtml = '';
            d.logs.forEach(line => {
                let color = '#94a3b8';
                if (line.includes('[PASS]') || line.includes('PASSED')) color = '#10b981';
                else if (line.includes('[FAIL]') || line.includes('FAILED') || line.includes('Discrepancies Found')) color = '#f43f5e';
                else if (line.includes('[Step') || line.includes('AUTOMATED')) color = '#38bdf8';
                logHtml += `<div class="term-line" style="color: ${color};">${line}</div>`;
            });
            term.innerHTML = logHtml;
            term.scrollTop = term.scrollHeight;
        }

        const allBtn = document.getElementById('btnRunRegressionAll');
        if (d.status === 'running') {
            if (allBtn) allBtn.disabled = true;
        } else {
            if (allBtn) allBtn.disabled = false;
            if (regressionPolling && (d.status === 'completed' || d.status === 'failed')) {
                regressionPolling = false;
                loadRegressionTests();
            }
        }
    } catch (_) {}
}

function clearRegressionLogs() {
    const term = document.getElementById('regressionTerminalBody');
    if (term) {
        term.innerHTML = '<div class="term-line dim">Terminal cleared. Ready for re-verification.</div>';
    }
}

// ==============================================================================
// EV_UAT AUTOMATION (KUBERNETES STAGING RUNNER & TELEMETRY)
// ==============================================================================
let evuatHeadless = true;
let evuatEventSource = null;

function setEvuatHeadless(isHeadless) {
    evuatHeadless = isHeadless;
    const btnHeadless = document.getElementById('btnEvuatHeadless');
    const btnVisible = document.getElementById('btnEvuatVisible');
    if (btnHeadless) btnHeadless.classList.toggle('active', isHeadless);
    if (btnVisible) btnVisible.classList.toggle('active', !isHeadless);
}

async function runEvuatTests() {
    const selected = [];
    document.querySelectorAll('.evuat-chk:checked').forEach(c => selected.push(c.value));
    if (selected.length === 0) {
        alert('Please select at least one EV_UAT test scenario.');
        return;
    }

    const payload = {
        tests: selected,
        headless: evuatHeadless,
        browser: 'chrome',
        env_key: (cachedEnvConfig && cachedEnvConfig.active_web_env) ? cachedEnvConfig.active_web_env : 'eks_staging'
    };

    const btnRun = document.getElementById('btnRunEvuat');
    const btnStop = document.getElementById('btnStopEvuat');
    if (btnRun) btnRun.disabled = true;
    if (btnStop) btnStop.disabled = false;
    const term = document.getElementById('evuatTerminalBody');
    if (term) term.innerHTML = '';

    try {
        const res = await fetch('/api/evuat/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (!d.success) {
            alert(d.message || 'Error launching EV_UAT run.');
            if (btnRun) btnRun.disabled = false;
            if (btnStop) btnStop.disabled = true;
        } else {
            connectEvuatSSE();
        }
    } catch (e) {
        alert(`Failed to trigger EV_UAT tests: ${e}`);
        if (btnRun) btnRun.disabled = false;
        if (btnStop) btnStop.disabled = true;
    }
}

async function runSingleEvuatTest(testId) {
    const payload = {
        tests: [testId],
        headless: evuatHeadless,
        browser: 'chrome'
    };

    const btnRun = document.getElementById('btnRunEvuat');
    const btnStop = document.getElementById('btnStopEvuat');
    if (btnRun) btnRun.disabled = true;
    if (btnStop) btnStop.disabled = false;
    const term = document.getElementById('evuatTerminalBody');
    if (term) term.innerHTML = '';

    try {
        const res = await fetch('/api/evuat/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (!d.success) {
            alert(d.message || 'Error launching EV_UAT test.');
            if (btnRun) btnRun.disabled = false;
            if (btnStop) btnStop.disabled = true;
        } else {
            connectEvuatSSE();
        }
    } catch (e) {
        alert(`Failed to trigger single test: ${e}`);
        if (btnRun) btnRun.disabled = false;
        if (btnStop) btnStop.disabled = true;
    }
}

async function stopEvuatTests() {
    const btnRun = document.getElementById('btnRunEvuat');
    const btnStop = document.getElementById('btnStopEvuat');
    if (btnRun) btnRun.disabled = false;
    if (btnStop) btnStop.disabled = true;

    const term = document.getElementById('evuatTerminalBody');
    if (term) {
        const line = document.createElement('div');
        line.className = 'term-line';
        line.style.color = '#ef4444';
        line.textContent = '⏹️ [STOP] Execution stop requested by user. Terminating process and closing browser...';
        term.appendChild(line);
        term.scrollTop = term.scrollHeight;
    }

    const badge = document.getElementById('evuatStatusBadge');
    if (badge) {
        badge.className = 'status-indicator-badge cancelled';
        badge.textContent = 'STOPPED';
    }

    try {
        await fetch('/api/evuat/stop', { method: 'POST' });
    } catch (e) {
        console.error('Stop error:', e);
    }
}

function connectEvuatSSE() {
    if (evuatEventSource) {
        evuatEventSource.close();
    }
    evuatEventSource = new EventSource('/api/evuat/stream');
    const term = document.getElementById('evuatTerminalBody');

    evuatEventSource.onmessage = (e) => {
        if (!e.data || e.data.startsWith(': keep-alive')) return;
        try {
            const parsed = JSON.parse(e.data);
            if (parsed.type === 'done') {
                const btnRun = document.getElementById('btnRunEvuat');
                const btnStop = document.getElementById('btnStopEvuat');
                if (btnRun) btnRun.disabled = false;
                if (btnStop) btnStop.disabled = true;
            }
        } catch (_) {}

        if (term) {
            const line = document.createElement('div');
            line.className = 'term-line';
            line.textContent = e.data;
            term.appendChild(line);
            term.scrollTop = term.scrollHeight;
        }
    };
}

async function pollEvuatStatus() {
    try {
        const res = await fetch('/api/evuat/status');
        const d = await res.json();
        const badge = document.getElementById('evuatStatusBadge');
        const title = document.getElementById('evuatStatusTitle');
        const btnRun = document.getElementById('btnRunEvuat');
        const btnStop = document.getElementById('btnStopEvuat');
        const pEl = document.getElementById('evuatStatPassed');
        const fEl = document.getElementById('evuatStatFailed');
        const durEl = document.getElementById('evuatStatDuration');

        if (pEl) pEl.textContent = d.passed || 0;
        if (fEl) fEl.textContent = d.failed || 0;
        if (durEl) durEl.textContent = `${d.duration || 0}s`;

        if (d.is_running) {
            if (badge) {
                badge.className = 'status-indicator-badge running';
                badge.textContent = 'RUNNING';
            }
            if (title) title.textContent = 'Kubernetes Staging Executing...';
            if (btnRun) btnRun.disabled = true;
            if (btnStop) btnStop.disabled = false;
        } else {
            if (btnRun) btnRun.disabled = false;
            if (btnStop) btnStop.disabled = true;
            if (d.status === 'completed') {
                if (badge) {
                    badge.className = 'status-indicator-badge completed';
                    badge.textContent = 'PASSED';
                }
                if (title) title.textContent = 'EV_UAT Execution Complete';
            } else if (d.status === 'failed') {
                if (badge) {
                    badge.className = 'status-indicator-badge failed';
                    badge.textContent = 'FAILED';
                }
                if (title) title.textContent = 'EV_UAT Execution Completed with Errors';
            } else {
                if (badge) {
                    badge.className = 'status-indicator-badge idle';
                    badge.textContent = 'IDLE';
                }
                if (title) title.textContent = 'Kubernetes Staging Engine Idle';
            }
        }
    } catch (_) {}
}

function clearEvuatTerminal() {
    const term = document.getElementById('evuatTerminalBody');
    if (term) term.innerHTML = '';
}

function copyEvuatTerminal() {
    const term = document.getElementById('evuatTerminalBody');
    if (term) {
        navigator.clipboard.writeText(term.innerText).then(() => {
            alert('EV_UAT terminal logs copied to clipboard.');
        });
    }
}

function selectAllEvuatTests(checked) {
    document.querySelectorAll('.evuat-chk').forEach(c => c.checked = checked);
}

function toggleEvuatCoverage(testId) {
    const el = document.getElementById(`coverage-evuat-${testId}`);
    if (el) {
        el.style.display = (el.style.display === 'none') ? 'block' : 'none';
    }
}

function toggleAllEvuatCoverage(expand) {
    document.querySelectorAll('[id^="coverage-evuat-"]').forEach(el => {
        el.style.display = expand ? 'block' : 'none';
    });
}

function filterEvuatCards() {
    const q = (document.getElementById('evuatSearchInput').value || '').toLowerCase();
    document.querySelectorAll('.evuat-test-item').forEach(card => {
        const text = card.textContent.toLowerCase();
        card.style.display = text.includes(q) ? 'flex' : 'none';
    });
}

function filterEvuatCategory(cat) {
    const items = document.querySelectorAll('.evuat-test-item');
    let count = 0;
    items.forEach(it => {
        const mod = (it.getAttribute('data-module') || '').toLowerCase();
        let match = false;
        if (cat === 'all') match = true;
        else if (cat === 'pvc' && (mod.includes('pvc') || mod.includes('storage') || mod.includes('cdn'))) match = true;
        else if (cat === 'auth' && (mod.includes('auth') || mod.includes('login') || mod.includes('api'))) match = true;
        else if (cat === 'pos' && mod.includes('pos')) match = true;
        else if (cat === 'station' && (mod.includes('station') || mod.includes('cms'))) match = true;
        else if (cat === 'ingress' && (mod.includes('ingress') || mod.includes('ocpp') || mod.includes('dns'))) match = true;
        else if (cat === 'core' && (mod.includes('core') || mod.includes('health') || mod.includes('framework'))) match = true;

        it.style.display = match ? 'flex' : 'none';
        if (match) count += 1;
    });
    const b = document.getElementById('evuatModuleCountBadge');
    if (b) b.textContent = `${count} Tests`;
}

function openEvuatReport() {
    window.open('/reports/evuat', '_blank');
}


// ==============================================================================
// VIDA END USER EDIT STUDIO
// ==============================================================================
let vidaRecords = [];
let vidaEventSource = null;
let vidaPollingInterval = null;

async function loadVidaExcelData(force = false) {
    const tbody = document.getElementById('vidaTableBody');
    if (!tbody) return;
    if (!force && vidaRecords.length > 0) {
        renderVidaTable(vidaRecords);
        return;
    }
    tbody.innerHTML = '<tr><td colspan="8" style="text-align: center; padding: 25px; color: var(--text-muted);"><div class="spinner"></div> Loading records from VIDA_Subscribe.xlsx...</td></tr>';
    try {
        const res = await fetch(`/api/vida/excel_data?force=${force}`);
        const data = await res.json();
        if (data.success) {
            vidaRecords = data.records || [];
            const badge = document.getElementById('vidaCountBadge');
            if (badge) badge.textContent = vidaRecords.length;
            renderVidaTable(vidaRecords);
            const inputVal = document.getElementById('vidaSerialInput')?.value || '1';
            onVidaSerialInputChanged(inputVal);
        } else {
            tbody.innerHTML = `<tr><td colspan="8" style="text-align: center; color: #ef4444; padding: 20px;">Error: ${data.message}</td></tr>`;
        }
    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="8" style="text-align: center; color: #ef4444; padding: 20px;">Failed to load Excel data: ${e}</td></tr>`;
    }
}

function renderVidaTable(records) {
    const tbody = document.getElementById('vidaTableBody');
    if (!tbody) return;
    if (!records || records.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" style="text-align: center; padding: 25px; color: var(--text-muted);">No records found in VIDA_Subscribe.xlsx</td></tr>';
        return;
    }
    const html = records.map(r => `
        <tr id="vida-row-${r.sno}" data-status="${r.status || 'READY'}" style="border-bottom: 1px solid rgba(255, 255, 255, 0.05); transition: background 0.15s;">
            <td style="text-align: center; padding: 10px 12px;">
                <input type="checkbox" class="vida-row-chk" value="${r.sno}" onchange="onVidaRowCheckboxChanged()">
            </td>
            <td style="padding: 10px 8px; font-weight: 700; color: #fb923c; font-family: var(--font-mono);">${r.sno}</td>
            <td style="padding: 10px 8px; font-family: var(--font-mono); font-weight: 600; color: #fff;">${r.vin}</td>
            <td style="padding: 10px 8px; color: #38bdf8;">${r.email}</td>
            <td style="padding: 10px 8px; color: #cbd5e1;">${r.customer_name ? r.customer_name : r.username}</td>
            <td style="padding: 10px 8px; color: #fbbf24; font-family: var(--font-mono); font-weight: 600; font-size: 11.5px;">${r.phone || '-'}</td>
            <td style="padding: 10px 8px; text-align: center;">
                <span class="step-badge ${r.status === 'DONE' ? 'passed' : (r.status === 'RUNNING' ? 'running' : (r.status === 'FAILED' ? 'failed' : 'pending'))}" id="vida-badge-${r.sno}" style="font-size: 10.5px; padding: 3px 8px;">
                    ${r.status === 'DONE' ? 'DONE' : (r.status === 'RUNNING' ? 'RUNNING' : (r.status === 'FAILED' ? 'FAILED' : 'READY'))}
                </span>
            </td>
            <td style="padding: 10px 8px; text-align: center;" id="vida-proof-${r.sno}">
                ${r.screenshot ? `<button type="button" class="btn-micro" onclick="openEvidenceModal('${r.screenshot}', 'S.No ${r.sno} Success Proof (${r.vin})')" title="Click to view verified success screenshot" style="color: #4ade80; border-color: rgba(74, 222, 128, 0.4); font-size: 11px; padding: 2px 7px; background: rgba(74, 222, 128, 0.1);">📷 Proof</button>` : `<span style="color: rgba(255, 255, 255, 0.25); font-size: 11px;">-</span>`}
            </td>
            <td style="padding: 10px 8px; text-align: center;">
                <button class="btn-single-run" onclick="runSingleVidaUser(${r.sno})" title="Update only S.No ${r.sno}" style="width: 26px; height: 26px; font-size: 11px;">▶</button>
            </td>
        </tr>
    `).join('');
    tbody.innerHTML = html;
    updateVidaFilterCounts();
    filterVidaTable();
}

function parseVidaSerialInput(val) {
    if (!val || !val.trim()) return [];
    const parts = val.split(',');
    const snos = new Set();
    for (let part of parts) {
        part = part.trim();
        if (!part) continue;
        if (part.includes('-')) {
            const range = part.split('-');
            const start = parseInt(range[0].trim(), 10);
            const end = parseInt(range[1].trim(), 10);
            if (!isNaN(start) && !isNaN(end)) {
                for (let i = Math.min(start, end); i <= Math.max(start, end); i++) {
                    snos.add(i);
                }
            }
        } else {
            const num = parseInt(part, 10);
            if (!isNaN(num)) {
                snos.add(num);
            }
        }
    }
    return Array.from(snos).sort((a, b) => a - b);
}

function onVidaSerialInputChanged(val) {
    const selectedSnos = parseVidaSerialInput(val);
    const chks = document.querySelectorAll('.vida-row-chk');
    chks.forEach(chk => {
        const sno = parseInt(chk.value, 10);
        const isSelected = selectedSnos.includes(sno);
        chk.checked = isSelected;
        const row = document.getElementById(`vida-row-${sno}`);
        if (row) {
            row.style.background = isSelected ? 'rgba(249, 115, 22, 0.12)' : '';
        }
    });
    const badge = document.getElementById('vidaSelectedBadge');
    if (badge) {
        badge.textContent = `${selectedSnos.length} Selected`;
    }
}

function onVidaRowCheckboxChanged() {
    const chks = document.querySelectorAll('.vida-row-chk:checked');
    const snos = Array.from(chks).map(c => parseInt(c.value, 10)).sort((a, b) => a - b);
    const input = document.getElementById('vidaSerialInput');
    if (input) {
        input.value = snos.join(', ');
    }
    document.querySelectorAll('.vida-row-chk').forEach(chk => {
        const sno = parseInt(chk.value, 10);
        const row = document.getElementById(`vida-row-${sno}`);
        if (row) {
            row.style.background = chk.checked ? 'rgba(249, 115, 22, 0.12)' : '';
        }
    });
    const badge = document.getElementById('vidaSelectedBadge');
    if (badge) {
        badge.textContent = `${snos.length} Selected`;
    }
}

function selectVidaQuick(mode) {
    const input = document.getElementById('vidaSerialInput');
    if (!input) return;
    if (mode === '1') {
        const visibleRows = Array.from(document.querySelectorAll('#vidaTableBody tr')).filter(tr => tr.style.display !== 'none');
        if (visibleRows.length > 0) {
            const firstChk = visibleRows[0].querySelector('.vida-row-chk');
            input.value = firstChk ? firstChk.value : '1';
        } else {
            input.value = '1';
        }
    } else if (mode === 'all') {
        const visibleRows = Array.from(document.querySelectorAll('#vidaTableBody tr')).filter(tr => tr.style.display !== 'none');
        if (visibleRows.length > 0 && (currentVidaStatusFilter !== 'all' || visibleRows.length < vidaRecords.length)) {
            const snos = visibleRows.map(tr => tr.querySelector('.vida-row-chk')?.value).filter(Boolean);
            input.value = snos.join(', ');
        } else {
            input.value = '1-' + (vidaRecords.length || 68);
        }
    } else if (mode === 'ready') {
        const readySnos = vidaRecords.filter(r => (r.status || 'READY').toUpperCase() !== 'DONE').map(r => r.sno);
        input.value = readySnos.join(', ');
    } else if (mode === 'done') {
        const doneSnos = vidaRecords.filter(r => (r.status || 'READY').toUpperCase() === 'DONE').map(r => r.sno);
        input.value = doneSnos.join(', ');
    } else if (mode === 'clear') {
        input.value = '';
    }
    onVidaSerialInputChanged(input.value);
}

function toggleVidaSelectAll(checked) {
    selectVidaQuick(checked ? 'all' : 'clear');
}

let currentVidaStatusFilter = 'all';

function setVidaStatusFilter(filterType) {
    currentVidaStatusFilter = filterType;
    ['all', 'ready', 'done'].forEach(f => {
        // Toolbar filter pills
        const btn = document.getElementById(`filterVida${f.charAt(0).toUpperCase() + f.slice(1)}`);
        if (btn) {
            if (f === filterType) {
                btn.classList.add('active');
                if (f === 'ready') {
                    btn.style.background = 'rgba(56, 189, 248, 0.2)';
                    btn.style.color = '#38bdf8';
                    btn.style.borderColor = '#38bdf8';
                } else if (f === 'done') {
                    btn.style.background = 'rgba(16, 185, 129, 0.2)';
                    btn.style.color = '#10b981';
                    btn.style.borderColor = '#10b981';
                } else {
                    btn.style.background = 'rgba(255, 255, 255, 0.12)';
                    btn.style.color = '#fff';
                    btn.style.borderColor = 'rgba(255, 255, 255, 0.25)';
                }
            } else {
                btn.classList.remove('active');
                btn.style.background = 'transparent';
                btn.style.color = '#94a3b8';
                btn.style.borderColor = 'transparent';
            }
        }

        // Table Card header filter pills
        const tblBtn = document.getElementById(`tableFilter${f.charAt(0).toUpperCase() + f.slice(1)}`);
        if (tblBtn) {
            if (f === filterType) {
                tblBtn.classList.add('active');
                tblBtn.style.background = f === 'ready' ? 'rgba(56, 189, 248, 0.25)' : (f === 'done' ? 'rgba(16, 185, 129, 0.25)' : 'rgba(255, 255, 255, 0.2)');
                tblBtn.style.color = f === 'ready' ? '#38bdf8' : (f === 'done' ? '#10b981' : '#fff');
                tblBtn.style.borderColor = f === 'ready' ? '#38bdf8' : (f === 'done' ? '#10b981' : 'rgba(255, 255, 255, 0.3)');
            } else {
                tblBtn.classList.remove('active');
                tblBtn.style.background = 'transparent';
                tblBtn.style.color = '#94a3b8';
                tblBtn.style.borderColor = 'transparent';
            }
        }
    });

    // Sync Status column dropdown
    const colSelect = document.getElementById('vidaStatusColumnSelect');
    if (colSelect && colSelect.value !== filterType) {
        colSelect.value = filterType;
    }

    filterVidaTable();
}

function updateVidaFilterCounts() {
    let allCount = vidaRecords.length;
    let doneCount = 0;
    let readyCount = 0;
    vidaRecords.forEach(r => {
        const badge = document.getElementById(`vida-badge-${r.sno}`);
        const st = badge ? badge.textContent.trim().toUpperCase() : (r.status || 'READY').toUpperCase();
        if (st === 'DONE') {
            doneCount++;
        } else {
            readyCount++;
        }
    });

    ['cntVidaAll', 'tableCntAll'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.textContent = allCount;
    });
    ['cntVidaReady', 'tableCntReady', 'quickCntReady'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.textContent = readyCount;
    });
    ['cntVidaDone', 'tableCntDone', 'quickCntDone'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.textContent = doneCount;
    });
}

function filterVidaTable() {
    const query = document.getElementById('vidaSearchInput')?.value.toLowerCase().trim() || '';
    document.querySelectorAll('#vidaTableBody tr').forEach(tr => {
        const badge = tr.querySelector('.step-badge');
        const status = badge ? badge.textContent.trim().toLowerCase() : (tr.dataset.status || 'ready').toLowerCase();
        
        let matchesStatus = true;
        if (currentVidaStatusFilter === 'ready') {
            matchesStatus = (status !== 'done');
        } else if (currentVidaStatusFilter === 'done') {
            matchesStatus = (status === 'done');
        }

        let matchesQuery = true;
        if (query) {
            const text = tr.textContent.toLowerCase();
            matchesQuery = text.includes(query);
        }

        tr.style.display = (matchesStatus && matchesQuery) ? '' : 'none';
    });
}

function clearVidaTerminal() {
    const term = document.getElementById('vidaTerminal');
    if (term) term.innerHTML = '<div class="term-line dim">Terminal logs cleared.</div>';
}

function appendVidaTerminalLog(msg) {
    const term = document.getElementById('vidaTerminal');
    if (!term) return;
    const line = document.createElement('div');
    line.className = 'term-line';
    if (msg.includes('[ERROR]')) {
        line.style.color = '#ef4444';
        line.style.fontWeight = 'bold';
    } else if (msg.includes('[VERIFIED]') || msg.includes('successfully') || msg.includes('reCAPTCHA tick confirmed')) {
        line.style.color = '#10b981';
        line.style.fontWeight = 'bold';
    } else if (msg.includes('PLEASE CLICK THE GOOGLE RECAPTCHA')) {
        line.style.color = '#fbbf24';
        line.style.fontWeight = 'bold';
    } else if (msg.includes('[ACTIVITY]') || msg.includes('[FORM]') || msg.includes('[GRID]')) {
        line.style.color = '#38bdf8';
    } else if (msg.includes('=')) {
        line.style.color = 'rgba(255, 255, 255, 0.3)';
    }
    line.textContent = msg;
    term.appendChild(line);
    term.scrollTop = term.scrollHeight;
}

function runSingleVidaUser(sno) {
    const input = document.getElementById('vidaSerialInput');
    if (input) input.value = sno.toString();
    onVidaSerialInputChanged(sno.toString());
    runVidaEndUserEdit();
}


function updateVidaRowStatus(sno, status, screenshot) {
    const badge = document.getElementById(`vida-badge-${sno}`)
    const row = document.getElementById(`vida-row-${sno}`)
    if (!badge) return

    if (status === 'RUNNING') {
        badge.className = 'step-badge running'
        badge.textContent = 'RUNNING'
        if (row) row.style.background = 'rgba(56, 189, 248, 0.15)'
        const rec = vidaRecords.find(r => r.sno === sno)
        const activeCard = document.getElementById('vidaActiveUserCard')
        if (activeCard && rec) {
            activeCard.style.display = 'block'
            const vinEl = document.getElementById('vidaActiveVin')
            const emailEl = document.getElementById('vidaActiveEmail')
            const ab = document.getElementById('vidaActiveStepBadge')
            if (vinEl) vinEl.textContent = rec.vin
            if (emailEl) emailEl.textContent = rec.email
            if (ab) {
                ab.className = 'step-badge running'
                ab.textContent = 'RUNNING'
            }
        }
    } else if (status === 'DONE') {
        badge.className = 'step-badge passed'
        badge.textContent = 'DONE'
        if (row) {
            row.style.background = 'rgba(16, 185, 129, 0.12)'
            row.dataset.status = 'DONE'
        }
        const ab = document.getElementById('vidaActiveStepBadge')
        if (ab) {
            ab.className = 'step-badge passed'
            ab.textContent = 'DONE'
        }
        if (screenshot) {
            const proofCell = document.getElementById(`vida-proof-${sno}`)
            if (proofCell) {
                proofCell.innerHTML = `<button type="button" class="btn-micro" onclick="openEvidenceModal('${screenshot}', 'S.No ${sno} Success Proof')" title="Click to view verified success screenshot" style="color: #4ade80; border-color: rgba(74, 222, 128, 0.4); font-size: 11px; padding: 2px 7px; background: rgba(74, 222, 128, 0.1);">📷 Proof</button>`
            }
        }
        const rec = vidaRecords.find(r => r.sno === sno)
        if (rec) {
            rec.status = 'DONE'
            if (screenshot) rec.screenshot = screenshot
        }
        updateVidaFilterCounts()
        if (currentVidaStatusFilter !== 'all') {
            filterVidaTable()
        }
    } else if (status === 'FAILED') {
        badge.className = 'step-badge failed'
        badge.textContent = 'FAILED'
        if (row) {
            row.style.background = 'rgba(239, 68, 68, 0.12)'
            row.dataset.status = 'FAILED'
        }
        const ab = document.getElementById('vidaActiveStepBadge')
        if (ab) {
            ab.className = 'step-badge failed'
            ab.textContent = 'FAILED'
        }
        const rec = vidaRecords.find(r => r.sno === sno)
        if (rec) rec.status = 'FAILED'
        updateVidaFilterCounts()
        if (currentVidaStatusFilter !== 'all') {
            filterVidaTable()
        }
    } else if (status === 'READY') {
        badge.className = 'step-badge pending'
        badge.textContent = 'READY'
        if (row) {
            row.style.background = ''
            row.dataset.status = 'READY'
        }
        const ab = document.getElementById('vidaActiveStepBadge')
        if (ab) {
            ab.className = 'step-badge pending'
            ab.textContent = 'READY'
        }
        const rec = vidaRecords.find(r => r.sno === sno)
        if (rec) rec.status = 'READY'
        updateVidaFilterCounts()
        if (currentVidaStatusFilter !== 'all') {
            filterVidaTable()
        }
    }
}

async function runVidaEndUserEdit() {
    const input = document.getElementById('vidaSerialInput')
    const snos = parseVidaSerialInput(input ? input.value : '1')
    if (!snos || snos.length === 0) {
        alert('Please enter at least one S.No (e.g. 1 or 1, 2, 5)')
        return
    }

    const btnRun = document.getElementById('btnRunVida')
    const btnStop = document.getElementById('btnStopVida')
    if (btnRun) btnRun.disabled = true
    if (btnStop) btnStop.disabled = false

    const badge = document.getElementById('vidaStatusBadge')
    if (badge) {
        badge.className = 'status-indicator-badge running'
        badge.textContent = 'RUNNING'
    }
    const title = document.getElementById('vidaStatusTitle')
    if (title) title.textContent = `Processing ${snos.length} Users (${snos.join(', ')})`

    clearVidaTerminal()
    appendVidaTerminalLog(`[LAUNCH] Initiating batch End User update for S.No: ${snos.join(', ')}...`)

    if (vidaEventSource) {
        vidaEventSource.close()
    }
    vidaEventSource = new EventSource('/api/vida/stream')
    vidaEventSource.onmessage = function(e) {
        if (!e.data || e.data === ': ping') return
        try {
            const parsed = JSON.parse(e.data)
            if (parsed.type === 'status_update') {
                if (parsed.sno && parsed.status) {
                    updateVidaRowStatus(parsed.sno, parsed.status, parsed.screenshot)
                }
                return
            }
            if (parsed.type === 'execution_finished') {
                if (btnRun) btnRun.disabled = false
                if (btnStop) btnStop.disabled = true
                if (badge) {
                    if (parsed.status === 'stopped') {
                        badge.className = 'status-indicator-badge stopped'
                        badge.textContent = 'STOPPED'
                    } else {
                        badge.className = 'status-indicator-badge passed'
                        badge.textContent = 'COMPLETED'
                    }
                }
                if (title && parsed.status === 'stopped') {
                    title.textContent = 'Execution Stopped by User'
                }
                loadVidaExcelData(true)
                return
            }
        } catch (err) {}
        appendVidaTerminalLog(e.data)
    }

    try {
        const res = await fetch('/api/vida/run', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({serial_numbers: snos})
        })
        const data = await res.json()
        if (!data.success) {
            appendVidaTerminalLog(`[ERROR] Server responded: ${data.message}`)
            if (btnRun) btnRun.disabled = false
            if (btnStop) btnStop.disabled = true
            return
        }
    } catch (err) {
        appendVidaTerminalLog(`[ERROR] Request failed: ${err}`)
        if (btnRun) btnRun.disabled = false
        if (btnStop) btnStop.disabled = true
        return
    }

    if (vidaPollingInterval) clearInterval(vidaPollingInterval)
    vidaPollingInterval = setInterval(async () => {
        try {
            const sRes = await fetch('/api/vida/status')
            const sData = await sRes.json()
            const prog = document.getElementById('vidaProgressText')
            if (prog) prog.textContent = `${sData.completed} / ${sData.total} Completed`
            const timer = document.getElementById('vidaTimerText')
            if (timer) timer.textContent = `${sData.duration}s`
            if (sData.user_statuses) {
                for (const [sno, st] of Object.entries(sData.user_statuses)) {
                    updateVidaRowStatus(parseInt(sno, 10), st)
                }
            }

            if (!sData.is_running) {
                clearInterval(vidaPollingInterval)
                vidaPollingInterval = null
                if (btnRun) btnRun.disabled = false
                if (btnStop) btnStop.disabled = true
                if (badge) {
                    if (sData.status === 'stopped') {
                        badge.className = 'status-indicator-badge stopped'
                        badge.textContent = 'STOPPED'
                    } else {
                        badge.className = 'status-indicator-badge passed'
                        badge.textContent = 'COMPLETED'
                    }
                }
                if (title) {
                    if (sData.status === 'stopped') {
                        title.textContent = 'Execution Stopped by User'
                    } else {
                        title.textContent = `Completed ${sData.completed}/${sData.total} Users`
                    }
                }
                loadVidaExcelData(true)
            }
        } catch (e) {
        }
    }, 1500)
}

async function stopVidaExecution() {
    const btnRun = document.getElementById('btnRunVida')
    const btnStop = document.getElementById('btnStopVida')
    if (btnStop) btnStop.disabled = true
    appendVidaTerminalLog('[STOP] Stop button clicked. Requesting immediate halt...')

    try {
        const res = await fetch('/api/vida/stop', {method: 'POST'})
        const data = await res.json()
        appendVidaTerminalLog(`[STOP] Server responded: ${data.message || 'Stop signaled.'}`)
    } catch (e) {
        appendVidaTerminalLog(`[WARN] Stop request error: ${e}`)
    }

    if (btnRun) btnRun.disabled = false
    const badge = document.getElementById('vidaStatusBadge')
    if (badge) {
        badge.className = 'status-indicator-badge stopped'
        badge.textContent = 'STOPPED'
    }
    const title = document.getElementById('vidaStatusTitle')
    if (title) title.textContent = 'Execution Stopped by User'

    if (vidaPollingInterval) {
        clearInterval(vidaPollingInterval)
        vidaPollingInterval = null
    }

    document.querySelectorAll('.step-badge.running').forEach(b => {
        b.className = 'step-badge pending'
        b.textContent = 'READY'
    })
    document.querySelectorAll('#vidaTableBody tr').forEach(tr => {
        if (tr.style.background && tr.style.background.includes('56, 189, 248')) {
            tr.style.background = ''
        }
    })

    setTimeout(() => {
        loadVidaExcelData(true)
    }, 500)
}

async function reloadVidaExcelData() {
    appendVidaTerminalLog('[RELOAD] Reloading records from VIDA_Subscribe.xlsx...');
    await loadVidaExcelData(true);
    appendVidaTerminalLog(`[RELOAD] Successfully reloaded ${vidaRecords.length} records.`);
}

async function resetVidaRecords() {
    if (!confirm('Are you sure you want to reset all records to READY status (not done yet)?')) return;
    appendVidaTerminalLog('[RESET] Resetting all records to READY status...');
    try {
        const res = await fetch('/api/vida/reset', { method: 'POST' });
        const data = await res.json();
        if (data.success) {
            appendVidaTerminalLog(`[RESET] ${data.message}`);
            await loadVidaExcelData(true);
        } else {
            appendVidaTerminalLog(`[ERROR] Reset failed: ${data.message}`);
        }
    } catch (err) {
        appendVidaTerminalLog(`[ERROR] Reset request failed: ${err}`);
    }
}

// Auto-load Vida data when page loads
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => loadVidaExcelData());
} else {
    loadVidaExcelData();
}


// ==============================================================================
// TEST ENVIRONMENT AND CREDENTIALS CONFIGURATION MODAL CONTROLLER
// ==============================================================================

let cachedEnvConfig = null
let currentEditingEnv = 'eks_staging'
let currentEditingMobilePlatform = 'android'

async function openEnvConfigModal(targetKey) {
    const modal = document.getElementById('envConfigModalOverlay')
    if (!modal) return

    try {
        const resp = await fetch('/api/config/env')
        const data = await resp.json()
        if (data.success && data.config) {
            cachedEnvConfig = data.config
        }
    } catch (e) {
        console.warn('Failed to load env config from server, using defaults', e)
    }

    if (!cachedEnvConfig) {
        cachedEnvConfig = {
            environments: {
                eks_staging: {
                    name: 'EKS Staging (emonitoring)',
                    url: 'https://emonitoring.electreefi.com/',
                    user_id: 'AnupAdmin',
                    password: 'AnupAdmin@1195',
                    two_factor_auth: 'Yes'
                },
                ev_uat: {
                    name: 'EV_UAT (Kubernetes Staging)',
                    url: 'https://evuat.electreefi.com/',
                    user_id: 'LakshyaAdmin',
                    password: 'AdminPassword@123',
                    two_factor_auth: 'No'
                }
            },
            mobile_apps: {
                android: {
                    login_number: '8824444866',
                    login_pin: '2233',
                    two_factor_auth: 'No',
                    app_package: 'com.mahendra.chargin'
                },
                ios: {
                    login_number: '8824444866',
                    login_pin: '1234',
                    two_factor_auth: 'No',
                    bundle_id: 'com.chargein.techperspect'
                }
            }
        }
    }

    if (targetKey === 'mobile' || targetKey === 'android' || targetKey === 'ios') {
        switchEnvModalTab('mobile')
        if (targetKey === 'ios') {
            document.getElementById('modalMobilePlatformSelector').value = 'ios'
            onModalMobilePlatformChanged('ios')
        } else {
            document.getElementById('modalMobilePlatformSelector').value = 'android'
            onModalMobilePlatformChanged('android')
        }
    } else {
        switchEnvModalTab('web')
        const envSelect = document.getElementById('modalEnvSelector')
        const activeWebEnv = (cachedEnvConfig && cachedEnvConfig.active_web_env) ? cachedEnvConfig.active_web_env : 'eks_staging'
        const desiredKey = (targetKey && targetKey !== 'web') ? targetKey : activeWebEnv
        if (envSelect && envSelect.querySelector(`option[value="${desiredKey}"]`)) {
            envSelect.value = desiredKey
        }
        onModalEnvChanged(envSelect ? envSelect.value : activeWebEnv)
    }

    updateRawJsonTextarea()
    modal.style.display = 'flex'
}

function closeEnvConfigModal(event) {
    if (event && event.target && event.target.id !== 'envConfigModalOverlay' && !event.target.classList.contains('modal-close') && !event.target.classList.contains('btn-secondary')) {
        return
    }
    if (document.activeElement && typeof document.activeElement.blur === 'function') {
        document.activeElement.blur()
    }
    const modal = document.getElementById('envConfigModalOverlay')
    if (modal) modal.style.display = 'none'
}

function switchEnvModalTab(tabKey) {
    const tabs = ['web', 'mobile', 'json']
    tabs.forEach(t => {
        const btn = document.getElementById(`modalTabBtn${t.charAt(0).toUpperCase() + t.slice(1)}`)
        const pane = document.getElementById(`modalPane${t.charAt(0).toUpperCase() + t.slice(1)}`)
        if (btn) btn.classList.toggle('active', t === tabKey)
        if (pane) {
            pane.style.display = (t === tabKey) ? 'block' : 'none'
            pane.classList.toggle('active', t === tabKey)
        }
    })
    if (tabKey === 'mobile') {
        const sel = document.getElementById('modalMobilePlatformSelector')
        onModalMobilePlatformChanged(sel ? sel.value : 'android')
    } else if (tabKey === 'web') {
        const sel = document.getElementById('modalEnvSelector')
        onModalEnvChanged(sel ? sel.value : 'eks_staging')
    } else if (tabKey === 'json') {
        commitCurrentFormValuesToConfig()
        updateRawJsonTextarea()
    }
}

function onModalEnvChanged(envKey) {
    currentEditingEnv = envKey
    if (!cachedEnvConfig || !cachedEnvConfig.environments) return
    const envData = cachedEnvConfig.environments[envKey] || {}
    
    const urlEl = document.getElementById('cfgWebUrl')
    const userEl = document.getElementById('cfgWebUserId')
    const pwdEl = document.getElementById('cfgWebPassword')
    const twoFaEl = document.getElementById('cfgWeb2FA')

    if (urlEl) urlEl.value = envData.url || ''
    if (userEl) userEl.value = envData.user_id || ''
    if (pwdEl) pwdEl.value = envData.password || ''
    if (twoFaEl) twoFaEl.value = (envData.two_factor_auth === 'Yes' || envData.two_factor_auth === true) ? 'Yes' : 'No'
}

function onModalMobilePlatformChanged(platform) {
    currentEditingMobilePlatform = platform
    if (!cachedEnvConfig || !cachedEnvConfig.mobile_apps) return
    const mobData = cachedEnvConfig.mobile_apps[platform] || {}

    const numEl = document.getElementById('cfgMobLoginNumber')
    const pinEl = document.getElementById('cfgMobLoginPin')
    const twoFaEl = document.getElementById('cfgMob2FA')
    const pkgEl = document.getElementById('cfgMobPackage')

    if (numEl) numEl.value = mobData.login_number || ''
    if (pinEl) pinEl.value = mobData.login_pin || ''
    if (twoFaEl) twoFaEl.value = (mobData.two_factor_auth === 'Yes' || mobData.two_factor_auth === true) ? 'Yes' : 'No'
    if (pkgEl) pkgEl.value = mobData.app_package || mobData.bundle_id || ''
}

function togglePasswordVisibility(inputId, btn) {
    const el = document.getElementById(inputId)
    if (!el) return
    const isMasked = (el.style.webkitTextSecurity === 'disc' || el.type === 'password')
    if (isMasked) {
        el.style.webkitTextSecurity = 'none'
        el.type = 'text'
        if (btn) btn.textContent = '🔒'
    } else {
        el.style.webkitTextSecurity = 'disc'
        el.type = 'text'
        if (btn) btn.textContent = '👁️'
    }
}

function commitCurrentFormValuesToConfig() {
    if (!cachedEnvConfig) return
    if (!cachedEnvConfig.environments) cachedEnvConfig.environments = {}
    if (!cachedEnvConfig.mobile_apps) cachedEnvConfig.mobile_apps = {}

    if (!cachedEnvConfig.environments[currentEditingEnv]) {
        cachedEnvConfig.environments[currentEditingEnv] = {}
    }
    const envObj = cachedEnvConfig.environments[currentEditingEnv]
    const urlEl = document.getElementById('cfgWebUrl')
    const userEl = document.getElementById('cfgWebUserId')
    const pwdEl = document.getElementById('cfgWebPassword')
    const twoFaEl = document.getElementById('cfgWeb2FA')

    if (urlEl) envObj.url = urlEl.value.trim()
    if (userEl) envObj.user_id = userEl.value.trim()
    if (pwdEl) envObj.password = pwdEl.value.trim()
    if (twoFaEl) envObj.two_factor_auth = twoFaEl.value

    if (!cachedEnvConfig.mobile_apps[currentEditingMobilePlatform]) {
        cachedEnvConfig.mobile_apps[currentEditingMobilePlatform] = {}
    }
    const mobObj = cachedEnvConfig.mobile_apps[currentEditingMobilePlatform]
    const numEl = document.getElementById('cfgMobLoginNumber')
    const pinEl = document.getElementById('cfgMobLoginPin')
    const mobTwoFaEl = document.getElementById('cfgMob2FA')

    if (numEl) mobObj.login_number = numEl.value.trim()
    if (pinEl) mobObj.login_pin = pinEl.value.trim()
    if (mobTwoFaEl) mobObj.two_factor_auth = mobTwoFaEl.value
}

function updateRawJsonTextarea() {
    const txtArea = document.getElementById('cfgRawJsonText')
    if (txtArea && cachedEnvConfig) {
        txtArea.value = JSON.stringify(cachedEnvConfig, null, 2)
    }
}

async function copyConfigJson() {
    const txtArea = document.getElementById('cfgRawJsonText')
    if (!txtArea) return
    try {
        await navigator.clipboard.writeText(txtArea.value)
        const btn = document.querySelector('.btn-copy-json')
        if (btn) {
            btn.textContent = '✅ Copied!'
            setTimeout(() => { btn.textContent = '📋 Copy JSON' }, 1800)
        }
    } catch (e) {
        txtArea.select()
        document.execCommand('copy')
    }
}

async function saveEnvConfiguration() {
    const saveBtn = document.getElementById('btnSaveEnvConfig')
    const originalText = saveBtn ? saveBtn.innerHTML : ''
    if (saveBtn) {
        saveBtn.innerHTML = '<span>⏳ Saving...</span>'
        saveBtn.disabled = true
    }

    const activeJsonPane = document.getElementById('modalPaneJson')
    if (activeJsonPane && activeJsonPane.style.display !== 'none') {
        const txtArea = document.getElementById('cfgRawJsonText')
        if (txtArea) {
            try {
                cachedEnvConfig = JSON.parse(txtArea.value)
            } catch (err) {
                alert('Invalid JSON formatting in editor: ' + err.message)
                if (saveBtn) {
                    saveBtn.innerHTML = originalText
                    saveBtn.disabled = false
                }
                return
            }
        }
    } else {
        commitCurrentFormValuesToConfig()
    }
    if (cachedEnvConfig) {
        cachedEnvConfig.active_web_env = currentEditingEnv
        if (currentEditingMobilePlatform) {
            cachedEnvConfig.active_mobile_platform = currentEditingMobilePlatform
        }
    }

    try {
        const resp = await fetch('/api/config/env', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(cachedEnvConfig)
        })
        const result = await resp.json()
        if (result.success) {
            closeEnvConfigModal()
            updateEnvDisplayRibbons(cachedEnvConfig)
            openSuccessAlertModal('Test Configuration', 'Record saved successfully.')
        } else {
            alert('Failed to save configuration: ' + (result.message || 'Unknown error'))
        }
    } catch (ex) {
        alert('Server communication error: ' + ex.message)
    } finally {
        if (saveBtn) {
            saveBtn.innerHTML = originalText
            saveBtn.disabled = false
        }
    }
}

function updateEnvDisplayRibbons(cfg) {
    if (!cfg || !cfg.environments) return
    const activeKey = cfg.active_web_env || 'eks_staging'
    const activeEnv = cfg.environments[activeKey] || cfg.environments['eks_staging'] || cfg.environments['ev_uat'] || {}

    const ribbonUrl = document.getElementById('evuatRibbonUrl')
    const ribbonUser = document.getElementById('evuatRibbonUser')
    const ribbon2Fa = document.getElementById('evuatRibbon2Fa')

    if (ribbonUrl && activeEnv.url) {
        try {
            const urlObj = new URL(activeEnv.url)
            ribbonUrl.textContent = urlObj.hostname || activeEnv.url
        } catch (_) {
            ribbonUrl.textContent = activeEnv.url.replace(/^https?:\/\//, '').replace(/\/.*$/, '')
        }
        ribbonUrl.href = activeEnv.url
    }
    if (ribbonUser && activeEnv.user_id) {
        ribbonUser.textContent = activeEnv.user_id
    }
    if (ribbon2Fa) {
        const is2Fa = (activeEnv.two_factor_auth === 'Yes' || activeEnv.two_factor_auth === true)
        ribbon2Fa.textContent = is2Fa ? '2FA: Yes' : '2FA: No'
        ribbon2Fa.style.color = is2Fa ? '#fbbf24' : '#94a3b8'
        ribbon2Fa.style.borderColor = is2Fa ? 'rgba(245, 158, 11, 0.3)' : 'rgba(148, 163, 184, 0.2)'
    }
}

async function initEnvRibbons() {
    try {
        const res = await fetch('/api/config/env')
        const data = await res.json()
        if (data.success && data.config) {
            cachedEnvConfig = data.config
            updateEnvDisplayRibbons(data.config)
        }
    } catch (e) {
        console.warn('Could not initialize ribbons from server config:', e)
    }
}
document.addEventListener('DOMContentLoaded', initEnvRibbons)
if (document.readyState === 'complete' || document.readyState === 'interactive') {
    initEnvRibbons()
}

function openSuccessAlertModal(title, message) {
    const cfgModal = document.getElementById('envConfigModalOverlay')
    if (cfgModal) cfgModal.style.display = 'none'
    const modal = document.getElementById('successAlertModalOverlay')
    const tEl = document.getElementById('successPopupTitle')
    const mEl = document.getElementById('successPopupMsg')
    if (tEl && title) tEl.textContent = title
    if (mEl && message) mEl.textContent = message
    if (modal) modal.style.display = 'flex'
}

function closeSuccessAlertModal(event) {
    if (event && event.target && event.target.id !== 'successAlertModalOverlay' && !event.target.classList.contains('btn-success-popup-ok')) {
        return
    }
    const modal = document.getElementById('successAlertModalOverlay')
    if (modal) modal.style.display = 'none'
}
