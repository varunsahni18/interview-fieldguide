'use strict';
(() => {
  const { problems, source, validation } = window.FIELDGUIDE;
  const bySlug = new Map(problems.map(problem => [problem.slug, problem]));
  const categories = [...new Set(problems.map(problem => problem.category))];
  const storageKey = 'interview-fieldguide-v1';
  const blankState = () => ({ version: 1, problems: {}, lastProblem: null, language: 'cpp' });
  let state = blankState();
  let storageAvailable = true;
  try { const saved = JSON.parse(localStorage.getItem(storageKey) || 'null'); if (saved) state = validateState(saved); } catch { storageAvailable = false; }
  const filters = { scope: 'all', category: '', tab: 'all', difficulty: '', topic: '', query: '', sort: 'plan' };
  let activeProblem = null;
  let activeTab = 'statement';
  let activeLanguage = state.language || 'cpp';
  let listScroll = 0;
  let toastTimer;
  let noteTimer;
  const $ = selector => document.querySelector(selector);
  const $$ = selector => [...document.querySelectorAll(selector)];
  const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
  const bookmarkIcon = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3h10v14l-5-3-5 3z"/></svg>';
  const entry = slug => state.problems[slug] || { status: 'unstarted', bookmark: false, notes: '', tags: [] };
  const statusLabels = { unstarted: 'Not started', review: 'To review', solved: 'Completed' };
  const scopeLabels = { all: 'Problem library', bookmarked: 'Bookmarks', review: 'To review', solved: 'Completed' };
  const tabLabels = { statement: 'Statement', reasoning: 'Reasoning', code: 'Code', variations: 'Variations' };
  const searchable = new Map(problems.map(problem => [problem.slug, [problem.title, problem.id, problem.category, ...problem.tags, problem.guide?.pattern || '', problem.searchText].join(' ').toLowerCase()]));

  function validateState(candidate) {
    if (!candidate || typeof candidate !== 'object' || candidate.version !== 1 || !candidate.problems || typeof candidate.problems !== 'object' || Array.isArray(candidate.problems)) throw new Error('This is not a Fieldguide progress backup.');
    const clean = blankState();
    for (const [slug, value] of Object.entries(candidate.problems)) {
      if (!bySlug.has(slug) || !value || typeof value !== 'object') continue;
      clean.problems[slug] = {
        status: ['unstarted', 'review', 'solved'].includes(value.status) ? value.status : 'unstarted',
        bookmark: value.bookmark === true,
        notes: typeof value.notes === 'string' ? value.notes.slice(0, 50000) : '',
        tags: Array.isArray(value.tags) ? [...new Set(value.tags.filter(tag => typeof tag === 'string').map(tag => tag.trim().slice(0, 50)).filter(Boolean))].slice(0, 12) : [],
      };
    }
    clean.lastProblem = bySlug.has(candidate.lastProblem) ? candidate.lastProblem : null;
    clean.language = candidate.language === 'python' ? 'python' : 'cpp';
    return clean;
  }

  function save() {
    try {
      localStorage.setItem(storageKey, JSON.stringify(state));
      storageAvailable = true;
      $('#save-state').textContent = 'Saved on this device';
    } catch {
      storageAvailable = false;
      $('#save-state').textContent = 'Storage unavailable';
      toast('Browser storage is unavailable. Back up your progress before closing.');
    }
  }

  function updateEntry(slug, patch) {
    state.problems[slug] = { ...entry(slug), ...patch };
    save();
    updateProgress();
  }

  function toast(message) {
    clearTimeout(toastTimer);
    const box = $('#toast');
    box.textContent = message;
    box.hidden = false;
    toastTimer = setTimeout(() => { box.hidden = true; }, 3500);
  }

  function updateProgress() {
    const solved = problems.filter(problem => entry(problem.slug).status === 'solved').length;
    const reviewed = problems.filter(problem => entry(problem.slug).status === 'review').length;
    const bookmarked = problems.filter(problem => entry(problem.slug).bookmark).length;
    $('#progress-value').innerHTML = `${solved} <span>/ ${problems.length}</span>`;
    $('#solved-count').textContent = solved;
    $('#review-count').textContent = reviewed;
    $('#bookmark-count').textContent = bookmarked;
    $('#progress-hint').textContent = solved ? `${Math.round(solved / problems.length * 100)}% complete. Keep building the connections.` : 'One square, one problem. Your map starts here.';
    $('#progress-map').innerHTML = problems.map(problem => `<button class="map-cell ${entry(problem.slug).status === 'solved' ? 'complete' : entry(problem.slug).status === 'review' ? 'review' : ''}" data-open="${problem.slug}" tabindex="${problem.order === 1 ? 0 : -1}" title="${problem.order}. ${escapeHtml(problem.title)} · ${statusLabels[entry(problem.slug).status]}" aria-label="${problem.order}. ${escapeHtml(problem.title)}, ${statusLabels[entry(problem.slug).status]}"></button>`).join('');
    const next = state.lastProblem ? bySlug.get(state.lastProblem) : problems.find(problem => entry(problem.slug).status !== 'solved');
    $('#continue-button').textContent = state.lastProblem ? 'Continue studying' : 'Start studying';
    $('#continue-button').dataset.open = next?.slug || problems[0].slug;
    $('#category-summary').textContent = `${categories.length} categories · ${problems.reduce((sum, problem) => sum + (problem.guide?.variations.length || 0), 0)} solved variations`;
  }

  function populateTopics() {
    const selected = $('#topic').value;
    const topics = [...new Set(problems.flatMap(problem => problem.tags))].sort();
    const personal = [...new Set(problems.flatMap(problem => entry(problem.slug).tags))].sort();
    $('#topic').innerHTML = '<option value="">All topics &amp; tags</option><optgroup label="LeetCode topics">' + topics.map(topic => `<option value="topic:${escapeHtml(topic)}">${escapeHtml(topic)}</option>`).join('') + '</optgroup>' + (personal.length ? '<optgroup label="Your tags">' + personal.map(tag => `<option value="personal:${escapeHtml(tag)}">${escapeHtml(tag)}</option>`).join('') + '</optgroup>' : '');
    $('#topic').value = selected;
    if (!$('#topic').value) filters.topic = '';
  }

  function matchingProblems() {
    const terms = filters.query.toLowerCase().trim().split(/\s+/).filter(Boolean);
    const list = problems.filter(problem => {
      const progress = entry(problem.slug);
      if (filters.category && problem.category !== filters.category) return false;
      if (filters.scope === 'bookmarked' && !progress.bookmark) return false;
      if (filters.scope === 'review' && progress.status !== 'review') return false;
      if (filters.scope === 'solved' && progress.status !== 'solved') return false;
      if (filters.tab !== 'all' && progress.status !== filters.tab) return false;
      if (filters.difficulty && problem.difficulty !== filters.difficulty) return false;
      if (filters.topic.startsWith('topic:') && !problem.tags.includes(filters.topic.slice(6))) return false;
      if (filters.topic.startsWith('personal:') && !progress.tags.includes(filters.topic.slice(9))) return false;
      const text = searchable.get(problem.slug) + ' ' + progress.tags.join(' ').toLowerCase() + ' ' + progress.notes.toLowerCase();
      return terms.every(term => text.includes(term));
    });
    return list.sort((first, second) => {
      if (filters.sort === 'title') return first.title.localeCompare(second.title);
      if (filters.sort === 'id') return first.id - second.id;
      if (filters.sort === 'difficulty') return ['Easy', 'Medium', 'Hard'].indexOf(first.difficulty) - ['Easy', 'Medium', 'Hard'].indexOf(second.difficulty) || first.order - second.order;
      return first.order - second.order;
    });
  }

  function renderList() {
    const list = matchingProblems();
    const title = filters.category || scopeLabels[filters.scope];
    $('#library-title').textContent = title;
    $('#breadcrumb-label').textContent = title;
    $('#library-subtitle').textContent = filters.category ? `${problems.filter(problem => problem.category === filters.category).length} problems in the official study plan. Trace the idea through each one.` : filters.scope === 'all' ? `${problems.length} problems. Learn the reasoning.` : filters.scope === 'bookmarked' ? 'Problems you saved to come back to.' : filters.scope === 'review' ? 'Revisit the ideas that need another pass.' : 'Your completed problems, ready for a refresher.';
    $('#results-count').textContent = `${list.length} ${list.length === 1 ? 'problem' : 'problems'}${list.length !== problems.length ? ` of ${problems.length}` : ''}`;
    $('#empty-state').hidden = list.length !== 0;
    $('#problem-list').hidden = list.length === 0;
    $('#clear-filters').hidden = !(filters.category || filters.scope !== 'all' || filters.tab !== 'all' || filters.difficulty || filters.topic || filters.query || filters.sort !== 'plan');
    $$('[data-scope]').forEach(button => { const active = button.dataset.scope === filters.scope && !filters.category; button.classList.toggle('active', active); button.setAttribute('aria-current', active ? 'page' : 'false'); });
    $$('.category-button').forEach(button => { const active = button.dataset.category === filters.category; button.classList.toggle('active', active); button.setAttribute('aria-current', active ? 'page' : 'false'); });
    $$('.library-tab').forEach(button => { const active = button.dataset.tab === filters.tab; button.classList.toggle('active', active); button.setAttribute('aria-pressed', String(active)); });
    $('#problem-list').innerHTML = '<div class="list-header" aria-hidden="true"><span></span><span class="number">No.</span><span>Problem / pattern</span><span>Difficulty</span><span>Category</span><span class="complexity-header" style="text-align:right">Time</span><span></span></div>' + list.map(problem => {
      const progress = entry(problem.slug);
      return `<div class="problem-row"><button class="status-button ${progress.status}" data-toggle-status="${problem.slug}" title="${statusLabels[progress.status]}. ${progress.status === 'solved' ? 'Mark not started' : 'Mark completed'}" aria-label="${escapeHtml(problem.title)}: ${statusLabels[progress.status]}. ${progress.status === 'solved' ? 'Mark not started' : 'Mark completed'}" aria-pressed="${progress.status === 'solved'}"></button><span class="number">${problem.id}</span><div class="problem-identity"><a class="problem-link" href="#p/${problem.slug}">${escapeHtml(problem.title)}<span class="problem-pattern">${escapeHtml(problem.guide?.pattern || problem.category)}</span></a></div><span class="difficulty ${problem.difficulty.toLowerCase()}">${problem.difficulty}</span><span class="row-category">${escapeHtml(problem.category)}</span><span class="row-complexity">${escapeHtml((state.language === 'cpp' ? problem.guide?.complexityCpp?.time : '') || problem.guide?.complexity.time || '—')}</span><button class="icon-button bookmark-button ${progress.bookmark ? 'bookmarked' : ''}" data-bookmark="${problem.slug}" aria-label="${progress.bookmark ? 'Remove bookmark for' : 'Bookmark'} ${escapeHtml(problem.title)}" aria-pressed="${progress.bookmark}">${bookmarkIcon}</button></div>`;
    }).join('');
  }

  function resetFilters() {
    Object.assign(filters, { scope: 'all', category: '', tab: 'all', difficulty: '', topic: '', query: '', sort: 'plan' });
    $('#search').value = ''; $('#difficulty').value = ''; $('#topic').value = ''; $('#sort').value = 'plan';
    renderList();
  }

  function paragraphs(text) { return String(text || '').split(/\n\s*\n/).map(paragraph => `<p>${escapeHtml(paragraph).replace(/\n/g, '<br>')}</p>`).join(''); }
  function listHtml(items, ordered = false, className = '') { const tag = ordered ? 'ol' : 'ul'; return `<${tag} class="${className}">${items.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</${tag}>`; }
  function complexityHtml(time, space) { return `<div class="complexity-pair"><span>Time <b>${escapeHtml(time)}</b></span><span>Space <b>${escapeHtml(space)}</b></span></div>`; }
  function explanationHtml(steps) {
    return Array.isArray(steps) && steps.length ? listHtml(steps, true, 'code-explanation-list') : '';
  }

  function traceHtml(trace, fallback = []) {
    if (!trace || !Array.isArray(trace.columns) || !Array.isArray(trace.rows)) return listHtml(fallback, true, 'walkthrough-list');
    return `<div class="trace-input"><span>Input</span><code>${escapeHtml(trace.input)}</code></div><div class="trace-table-wrap" tabindex="0" aria-label="Execution trace, scroll horizontally to read all columns"><table class="trace-table" data-columns="${trace.columns.length}"><thead><tr>${trace.columns.map(column => `<th scope="col">${escapeHtml(column)}</th>`).join('')}</tr></thead><tbody>${trace.rows.map(row => `<tr>${row.map((cell, index) => index === 0 ? `<th scope="row">${escapeHtml(cell)}</th>` : `<td>${escapeHtml(cell)}</td>`).join('')}</tr>`).join('')}</tbody></table></div><p class="trace-output"><strong>Result.</strong> ${escapeHtml(trace.output)}</p>`;
  }

  function variationHtml(variation, index, isCpp) {
    const complexity = isCpp ? variation.complexityCpp || variation : variation;
    const explanation = isCpp ? variation.codeExplanation : variation.codeExplanationPython;
    return `<section class="variation"><h3>${escapeHtml(variation.name)}</h3>${paragraphs(variation.description)}<h4>How the idea changes</h4>${paragraphs(variation.intuition)}${codeHtml(isCpp ? variation.codeCpp || '' : variation.code, 'variation_' + (index + 1) + (isCpp ? '.cpp' : '.py'), 'variation-' + index, isCpp ? variation.codeCppDisplay : variation.code)}${explanation?.length ? `<h4>Code explained</h4>${explanationHtml(explanation)}` : ''}<h4>Walk through the code</h4>${!isCpp && variation.trace ? '<p class="section-lead">The trace uses the C++ implementation’s variable names.</p>' : ''}${traceHtml(variation.trace, variation.walkthrough || [variation.example])}<div class="complexity-box">${complexityHtml(complexity.time, complexity.space)}${complexity.notes ? paragraphs(complexity.notes) : ''}</div></section>`;
  }

  function highlightPython(code) {
    const token = /("""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|#[^\n]*|\b(?:False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield)\b|\b\d+(?:\.\d+)?\b)/g;
    let cursor = 0;
    let result = '';
    for (const match of code.matchAll(token)) {
      result += escapeHtml(code.slice(cursor, match.index));
      const value = match[0];
      const kind = value[0] === '#' ? 'comment' : /^['"]/.test(value) ? 'string' : /^\d/.test(value) ? 'number' : 'keyword';
      result += `<span class="token-${kind}">${escapeHtml(value)}</span>`;
      cursor = match.index + value.length;
    }
    return result + escapeHtml(code.slice(cursor));
  }
  function highlightCpp(code) {
    const token = /(\/\/[^\n]*|\/\*[\s\S]*?\*\/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|^\s*#[^\n]*|\b(?:alignas|alignof|auto|bool|break|case|catch|char|class|const|constexpr|continue|decltype|default|delete|do|double|else|enum|explicit|false|float|for|friend|if|inline|int|long|namespace|new|noexcept|nullptr|operator|private|protected|public|return|short|signed|sizeof|static|static_cast|struct|switch|template|this|throw|true|try|typedef|typename|union|unsigned|using|virtual|void|volatile|while)\b|\b\d+(?:\.\d+)?(?:[uUlLfF]+)?\b)/gm;
    let cursor = 0;
    let result = '';
    for (const match of code.matchAll(token)) {
      result += escapeHtml(code.slice(cursor, match.index));
      const value = match[0];
      const kind = value.startsWith('//') || value.startsWith('/*') ? 'comment' : /^["']/.test(value) ? 'string' : /^\d/.test(value) ? 'number' : 'keyword';
      result += `<span class="token-${kind}">${escapeHtml(value)}</span>`;
      cursor = match.index + value.length;
    }
    return result + escapeHtml(code.slice(cursor));
  }
  function codeHtml(code, filename, key, displayCode = code) { return `<div class="code-toolbar"><span>${escapeHtml(filename)}</span><button class="text-button" data-copy-code="${key}">Copy code</button></div><pre class="code-block" tabindex="0" aria-label="${escapeHtml(filename)} code"><code>${activeLanguage === 'cpp' ? highlightCpp(displayCode) : highlightPython(displayCode)}</code></pre>`; }

  function renderProblem(problem, tab = 'statement') {
    activeProblem = problem;
    activeTab = tab;
    const guide = problem.guide;
    const progress = entry(problem.slug);
    state.lastProblem = problem.slug;
    save();
    const previous = problems[problem.order - 2];
    const next = problems[problem.order];
    activeLanguage = state.language === 'cpp' && problem.codeCpp ? 'cpp' : 'python';
    const isCpp = activeLanguage === 'cpp';
    const complexity = isCpp ? (guide?.complexityCpp || guide?.complexity) : guide?.complexity;
    const filename = problem.slug.replaceAll('-', '_') + (isCpp ? '.cpp' : '.py');
    $('#problem-view').innerHTML = `<div class="reader-topline"><button class="text-button" id="back-library">Back to library</button><div class="reader-nav"><span class="reader-order">${problem.order} of ${problems.length}</span><button class="button" id="previous-problem" ${previous ? `data-open="${previous.slug}"` : 'disabled'} aria-label="Previous problem">Previous</button><button class="button" id="next-problem" ${next ? `data-open="${next.slug}"` : 'disabled'} aria-label="Next problem">Next</button></div></div><header class="problem-heading"><div class="problem-meta"><span class="number">${problem.id}</span><span class="difficulty ${problem.difficulty.toLowerCase()}">${problem.difficulty}</span><span class="muted">${escapeHtml(problem.category)}</span></div><h1>${escapeHtml(problem.title)}</h1><p class="summary">${escapeHtml(guide?.summary || '')}</p></header><div class="reader-actions"><label class="sr-only" for="problem-status">Study status</label><select id="problem-status">${Object.entries(statusLabels).map(([value, label]) => `<option value="${value}" ${progress.status === value ? 'selected' : ''}>${label}</option>`).join('')}</select><button class="icon-button ${progress.bookmark ? 'bookmarked' : ''}" data-bookmark="${problem.slug}" aria-label="${progress.bookmark ? 'Remove bookmark' : 'Bookmark problem'}" aria-pressed="${progress.bookmark}">${bookmarkIcon}</button><a class="button" href="${problem.url}" target="_blank" rel="noopener noreferrer">Open on LeetCode</a><button class="button" id="download-code">Download code</button><div class="language-picker"><label for="code-language">Language</label><select id="code-language"><option value="cpp" ${isCpp ? 'selected' : ''} ${problem.codeCpp ? '' : 'disabled'}>C++ 17</option><option value="python" ${!isCpp ? 'selected' : ''}>Python 3</option></select></div></div><div class="reader-tags">${problem.tags.map(tag => `<span class="tag">${escapeHtml(tag)}</span>`).join('')}</div><div class="reader-tabs" role="tablist" aria-label="Problem study sections">${Object.entries(tabLabels).map(([key, label]) => `<button class="reader-tab" id="tab-${key}" role="tab" data-reader-tab="${key}" aria-controls="panel-${key}" aria-selected="${key === activeTab}" tabindex="${key === activeTab ? 0 : -1}">${label}${key === 'variations' ? ` (${guide?.variations.length || 0})` : ''}</button>`).join('')}</div><div class="reader-body"><section class="reader-panel" role="tabpanel" id="panel-statement" aria-labelledby="tab-statement" ${activeTab !== 'statement' ? 'hidden' : ''}><div class="statement">${problem.statementHtml}</div><div class="source-note">Statement, constraints, and examples © LeetCode. <a href="${problem.url}" target="_blank" rel="noopener noreferrer">View original problem</a> · Retrieved ${escapeHtml(source.fetchedAt.slice(0, 10))}.</div>${problem.hints.length ? `<details class="hint-box"><summary>Official hints (${problem.hints.length})</summary><div class="statement">${problem.hints.map(hint => `<p>${hint}</p>`).join('')}</div></details>` : ''}<div style="margin-top:24px"><button class="button primary" data-reader-tab="reasoning">Explore the reasoning</button></div></section>${guide ? `<section class="reader-panel" role="tabpanel" id="panel-reasoning" aria-labelledby="tab-reasoning" ${activeTab !== 'reasoning' ? 'hidden' : ''}><section><h2>Build the intuition</h2>${listHtml(guide.intuition, true, 'intuition-list')}</section><section><h2>From first approach to optimized solution</h2>${guide.approaches.map(approach => `<div class="approach"><h3>${escapeHtml(approach.name)}</h3>${paragraphs(isCpp ? approach.cppDescription || approach.description : approach.description)}${complexityHtml(isCpp ? approach.cppTime || approach.time : approach.time, isCpp ? approach.cppSpace || approach.space : approach.space)}</div>`).join('')}</section><section><h2>Walk through an example</h2>${!isCpp && guide.trace ? '<p class="section-lead">The trace uses the C++ implementation’s variable names.</p>' : ''}${traceHtml(guide.trace, guide.walkthrough)}</section><section><h2>Why it works</h2><div class="correctness">${paragraphs(guide.correctness)}</div></section><section><h2>Complexity</h2><div class="complexity-box">${complexityHtml(complexity.time, complexity.space)}${paragraphs(complexity.notes)}</div></section><section class="pitfalls"><h2>Watch for these cases</h2>${listHtml(guide.pitfalls)}</section><button class="button primary" style="margin-top:24px" data-reader-tab="code">Read the implementation</button></section><section class="reader-panel" role="tabpanel" id="panel-code" aria-labelledby="tab-code" ${activeTab !== 'code' ? 'hidden' : ''}><h2>${isCpp ? 'C++17' : 'Python'} implementation</h2><p class="section-lead">${isCpp ? 'C++17. Headers and namespace qualifiers are hidden here. Copy and download include the compilation setup. Use LeetCode’s provided node types when submitting.' : 'Standalone Python 3.10+. Required LeetCode method names are preserved. Supporting node definitions are included where needed.'}</p>${codeHtml(isCpp ? problem.codeCpp : problem.code, filename, 'original', isCpp ? problem.codeCppDisplay : problem.code)}${isCpp && guide.codeExplanation?.length ? `<section class="code-explained"><h2>Code explained</h2>${explanationHtml(guide.codeExplanation)}</section>` : ''}<div class="complexity-box">${complexityHtml(complexity.time, complexity.space)}${paragraphs(complexity.notes)}</div><div class="test-note"><strong>Validation.</strong> ${escapeHtml(isCpp ? (validation?.cppCompiledProblems === 150 ? 'This C++ implementation and both C++ extensions passed the project’s C++17 compilation and execution harnesses.' : 'C++ compilation checks are in progress for this draft.') : guide.testNotes)}<p style="margin-top:8px">${escapeHtml(validation?.label || 'Local validation in progress.')} These checks do not constitute LeetCode hidden-suite acceptance.</p></div></section><section class="reader-panel" role="tabpanel" id="panel-variations" aria-labelledby="tab-variations" ${activeTab !== 'variations' ? 'hidden' : ''}><h2>Change the contract</h2><p class="section-lead">Two selected extensions, each with a changed contract, reasoning, code, and complexity. Any dependency on original classes or a preceding snippet is stated below. Copy code includes these prerequisites. Possible variations are open-ended.</p>${guide.variations.map((variation, index) => variationHtml(variation, index, isCpp)).join('')}</section>` : '<p>Draft preview: this guide is still being authored.</p>'}</div><section class="personal-notes"><h2>Your study notes</h2><p>Record the invariant you missed, an alternative approach, or what to revisit. Saved on this device.</p><label for="problem-notes">Notes</label><textarea id="problem-notes" placeholder="What helped this idea click?" maxlength="50000">${escapeHtml(progress.notes)}</textarea><label for="problem-tags">Your tags</label><input id="problem-tags" value="${escapeHtml(progress.tags.join(', '))}" maxlength="650" placeholder="For example: revisit, interview, pointer invariant"><span class="note-state" id="note-state">${storageAvailable ? 'Saved automatically. Separate tags with commas.' : 'Browser storage unavailable. Export a backup to retain your notes.'}</span></section><footer class="reader-bottom">${previous ? `<button class="button" data-open="${previous.slug}">Previous: ${escapeHtml(previous.title)}</button>` : '<span></span>'}${next ? `<button class="button" data-open="${next.slug}">Next: ${escapeHtml(next.title)}</button>` : '<button class="button" id="finish-library">Return to library</button>'}</footer>`;
    $('#breadcrumb-label').textContent = problem.title;
    document.title = problem.title + ' · Interview Fieldguide';
    $('#problem-view').hidden = false;
    $('#library-view').hidden = true;
    $('#problem-status').addEventListener('change', event => { updateEntry(problem.slug, { status: event.target.value }); toast('Marked ' + statusLabels[event.target.value].toLowerCase() + '.'); });
    $('#problem-notes').addEventListener('input', event => {
      updateEntry(problem.slug, { notes: event.target.value });
      $('#note-state').textContent = storageAvailable ? 'Notes saved on this device.' : 'Storage unavailable. Export a backup before closing.';
    });
    $('#problem-tags').addEventListener('input', event => {
      clearTimeout(noteTimer);
      const tags = [...new Set(event.target.value.split(',').map(tag => tag.trim().slice(0, 50)).filter(Boolean))].slice(0, 12);
      updateEntry(problem.slug, { tags });
      noteTimer = setTimeout(populateTopics, 300);
    });
    $('#download-code').addEventListener('click', () => download(filename, isCpp ? problem.codeCpp : problem.code, isCpp ? 'text/x-c++src' : 'text/x-python'));
    $('#code-language').addEventListener('change', event => {
      state.language = event.target.value;
      save();
      const scroll = window.scrollY;
      renderProblem(problem, activeTab);
      window.scrollTo(0, scroll);
      $('#code-language').focus({ preventScroll: true });
    });
  }

  function changeReaderTab(tab, moveFocus = false) {
    if (!activeProblem || !Object.hasOwn(tabLabels, tab)) return;
    activeTab = tab;
    $$('.reader-tab').forEach(button => {
      const selected = button.dataset.readerTab === tab;
      button.setAttribute('aria-selected', String(selected));
      button.tabIndex = selected ? 0 : -1;
      if (selected && moveFocus) button.focus();
    });
    $$('.reader-panel').forEach(panel => { panel.hidden = panel.id !== 'panel-' + tab; });
    history.replaceState(null, '', '#p/' + activeProblem.slug + '/' + tab);
  }

  function showLibrary() {
    activeProblem = null;
    $('#problem-view').hidden = true;
    $('#library-view').hidden = false;
    document.title = 'Interview Fieldguide · Top Interview 150';
    populateTopics(); renderList(); updateProgress();
    window.scrollTo(0, listScroll);
  }

  function route() {
    const [prefix, slug, tab] = location.hash.slice(1).split('/');
    if (prefix === 'p' && bySlug.has(slug)) {
      if (!activeProblem) listScroll = window.scrollY;
      const requestedTab = Object.hasOwn(tabLabels, tab) ? tab : 'statement';
      if (activeProblem?.slug === slug) changeReaderTab(requestedTab);
      else { renderProblem(bySlug.get(slug), requestedTab); window.scrollTo(0, 0); $('#main').focus({ preventScroll: true }); }
    } else {
      const wasProblem = !!activeProblem;
      showLibrary();
      if (prefix === 'p') toast('Problem not found. The complete library is below.');
      if (wasProblem) $('#main').focus({ preventScroll: true });
    }
  }

  function openProblem(slug) { if (bySlug.has(slug)) location.hash = 'p/' + slug; closeDrawer(); }
  function backToLibrary() { location.hash = ''; }

  async function copyCode(key) {
    if (!activeProblem) return;
    const original = activeLanguage === 'cpp' ? activeProblem.codeCpp : activeProblem.code;
    const code = key === 'original' ? original : original + '\n\n' + activeProblem.guide.variations.slice(0, Number(key.split('-')[1]) + 1).map(variation => activeLanguage === 'cpp' ? variation.codeCpp : variation.code).join('\n\n');
    try {
      if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(code);
      else {
        const area = document.createElement('textarea'); area.value = code; area.style.position = 'fixed'; area.style.opacity = '0'; document.body.append(area); area.select();
        const success = document.execCommand('copy'); area.remove(); if (!success) throw new Error('Copy unavailable');
      }
      toast(key === 'original' ? 'Code copied.' : 'Variation copied with its prerequisite code.');
    } catch { toast('Copy is unavailable here. Select the code or use Download code.'); }
  }

  function download(filename, content, type) {
    const url = URL.createObjectURL(new Blob([content], { type }));
    const anchor = document.createElement('a'); anchor.href = url; anchor.download = filename; document.body.append(anchor); anchor.click(); anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function closeDrawer() {
    $('#sidebar').classList.remove('open'); $('#drawer-backdrop').hidden = true; $('#menu-button').setAttribute('aria-expanded', 'false'); document.body.style.overflow = '';
  }

  $('#category-nav').innerHTML = categories.map(category => `<button class="category-button" data-category="${escapeHtml(category)}">${escapeHtml(category)}<span>${problems.filter(problem => problem.category === category).length}</span></button>`).join('');
  $('#about-content').innerHTML = `<p>A personal study library for all ${problems.length} problems in <a href="${source.studyPlanUrl}" target="_blank" rel="noopener noreferrer">LeetCode’s Top Interview 150</a>, organized in the official order and categories.</p><h3>What is included</h3><ul><li>Official statements, constraints, diagrams, and examples, fetched from LeetCode’s GraphQL API on ${escapeHtml(source.fetchedAt.slice(0, 10))}.</li><li>Original explanations: a concrete baseline, incremental optimization, walkthrough, correctness argument, pitfalls, and time and space complexity.</li><li>C++17 and Python implementations, plus two selected, fully coded variations per problem in both languages.</li></ul><h3>What the tests establish</h3><p>${escapeHtml(validation?.label || 'Validation is still running in this draft.')} Tests cover representative inputs and edge cases, with randomized comparisons where available. LeetCode’s hidden tests cannot be downloaded and have not been run.</p><h3>Study on your terms</h3><p>Search includes statements, reasoning, variations, personal notes, and tags. Filter by official category, topic, difficulty, or a personal tag. Mark problems for review or completed. The 150-cell map follows the official plan order.</p><p>Your progress, bookmarks, tags, and notes are stored in this browser’s local storage. Use Back up progress to export them. Restoring a backup replaces your current saved progress. The saved HTML library also works locally without a server.</p><h3>Attribution &amp; scope</h3><p>LeetCode owns the original problem statements and illustrations. Original source links accompany every statement. This is a personal study companion, unaffiliated with LeetCode. Solution prose and implementations were authored for this library. “Optimal” refers to the stated constraints and tradeoffs; extensions may change the best approach. Variations are open-ended, so this guide selects two per problem.</p><p>C++ code targets portable C++17. Python code requires Python 3.10 or newer. The source project includes readable data, modules, test suites, and a reproducible build script. <a href="fieldguide-source.zip" download>Download the complete source and tests.</a></p>`;
  populateTopics(); updateProgress();

  document.addEventListener('click', event => {
    const target = event.target.closest('button, a');
    if (!target) return;
    if (target.classList.contains('skip-link')) { event.preventDefault(); $('#main').focus(); return; }
    if (target.dataset.open) { event.preventDefault(); openProblem(target.dataset.open); }
    else if (target.dataset.bookmark) {
      const slug = target.dataset.bookmark;
      updateEntry(slug, { bookmark: !entry(slug).bookmark });
      if (activeProblem) { const current = entry(slug).bookmark; target.classList.toggle('bookmarked', current); target.setAttribute('aria-pressed', String(current)); target.setAttribute('aria-label', current ? 'Remove bookmark' : 'Bookmark problem'); }
      else renderList();
    } else if (target.dataset.toggleStatus) {
      const slug = target.dataset.toggleStatus;
      updateEntry(slug, { status: entry(slug).status === 'solved' ? 'unstarted' : 'solved' }); renderList();
    } else if (target.dataset.category) {
      filters.category = target.dataset.category; filters.scope = 'all'; filters.tab = 'all'; closeDrawer();
      if (activeProblem) { listScroll = 0; backToLibrary(); } else { renderList(); window.scrollTo(0, 0); }
    } else if (target.dataset.scope) {
      filters.scope = target.dataset.scope; filters.category = ''; filters.tab = 'all'; closeDrawer();
      if (activeProblem) { listScroll = 0; backToLibrary(); } else { renderList(); window.scrollTo(0, 0); }
    } else if (target.dataset.tab) { filters.tab = target.dataset.tab; renderList(); }
    else if (target.dataset.readerTab) { changeReaderTab(target.dataset.readerTab); if (!target.classList.contains('reader-tab')) $('.reader-tabs').scrollIntoView({ block: 'start' }); }
    else if (target.dataset.copyCode) copyCode(target.dataset.copyCode);
    else if (target.id === 'back-library' || target.id === 'finish-library') backToLibrary();
  });

  $('#search').addEventListener('input', event => { filters.query = event.target.value; renderList(); });
  for (const id of ['difficulty', 'topic', 'sort']) $('#' + id).addEventListener('change', event => { filters[id] = event.target.value; renderList(); });
  $('#clear-filters').addEventListener('click', resetFilters);
  $('#empty-clear').addEventListener('click', resetFilters);
  $('#random-button').addEventListener('click', () => { const pool = matchingProblems(); if (!pool.length) { toast('No problems match the current filters.'); return; } openProblem(pool[Math.floor(Math.random() * pool.length)].slug); });
  $('#menu-button').addEventListener('click', () => {
    const open = !$('#sidebar').classList.contains('open');
    $('#sidebar').classList.toggle('open', open); $('#drawer-backdrop').hidden = !open; $('#menu-button').setAttribute('aria-expanded', String(open)); document.body.style.overflow = open ? 'hidden' : '';
    if (open) $('.sidebar .nav-button').focus();
  });
  $('#drawer-backdrop').addEventListener('click', closeDrawer);
  $('#about-button').addEventListener('click', () => { closeDrawer(); $('#about-dialog').showModal(); });
  $('.close-dialog').addEventListener('click', () => $('#about-dialog').close());
  $('#about-dialog').addEventListener('click', event => { if (event.target === $('#about-dialog')) { const rect = event.target.getBoundingClientRect(); if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) event.target.close(); } });
  $('#backup-button').addEventListener('click', () => { download('interview-fieldguide-progress.json', JSON.stringify({ ...state, exportedAt: new Date().toISOString() }, null, 2), 'application/json'); toast('Progress backup downloaded.'); });
  $('#restore-button').addEventListener('click', () => $('#restore-file').click());
  $('#restore-file').addEventListener('change', async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 10 * 1024 * 1024) throw new Error('Backup must be smaller than 10 MB.');
      const restored = validateState(JSON.parse(await file.text()));
      if (!confirm('Replace your saved progress, bookmarks, notes, and tags with this backup?')) return;
      state = restored; save(); populateTopics(); updateProgress();
      if (activeProblem) renderProblem(activeProblem, activeTab); else renderList();
      toast('Progress restored.');
    } catch (error) { toast(error.message || 'Unable to read this backup.'); }
    finally { event.target.value = ''; }
  });

  document.addEventListener('keydown', event => {
    const editing = /INPUT|TEXTAREA|SELECT/.test(event.target.tagName) || event.target.isContentEditable;
    if (event.key === 'Escape') {
      if ($('#sidebar').classList.contains('open')) { closeDrawer(); $('#menu-button').focus(); }
      else if (!editing && activeProblem && !$('#about-dialog').open) backToLibrary();
      return;
    }
    if ($('#about-dialog').open) return;
    if ($('#sidebar').classList.contains('open') && event.key === 'Tab') {
      const focusable = $$('#sidebar a, #sidebar button').filter(element => element.offsetParent !== null);
      const first = focusable[0], last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
      else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
      return;
    }
    if (event.target.matches('.map-cell') && ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End'].includes(event.key)) {
      event.preventDefault();
      const cells = $$('.map-cell');
      const index = cells.indexOf(event.target);
      const columns = getComputedStyle($('#progress-map')).gridTemplateColumns.split(' ').length;
      const delta = event.key === 'ArrowRight' ? 1 : event.key === 'ArrowLeft' ? -1 : event.key === 'ArrowDown' ? columns : -columns;
      const next = event.key === 'Home' ? 0 : event.key === 'End' ? cells.length - 1 : Math.max(0, Math.min(cells.length - 1, index + delta));
      cells.forEach((cell, position) => { cell.tabIndex = position === next ? 0 : -1; });
      cells[next].focus();
      return;
    }
    if (!editing && event.key === '/' && !event.metaKey && !event.ctrlKey) { event.preventDefault(); if (activeProblem) { backToLibrary(); requestAnimationFrame(() => $('#search').focus()); } else $('#search').focus(); }
    if (event.target.matches('.reader-tab') && ['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) {
      event.preventDefault(); const tabs = Object.keys(tabLabels); const index = tabs.indexOf(activeTab); const next = event.key === 'Home' ? 0 : event.key === 'End' ? tabs.length - 1 : (index + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length; changeReaderTab(tabs[next], true);
    }
  });
  window.matchMedia('(min-width:1101px)').addEventListener('change', event => { if (event.matches) closeDrawer(); });
  window.addEventListener('hashchange', route);
  window.addEventListener('storage', event => { if (event.key === storageKey && event.newValue) { try { state = validateState(JSON.parse(event.newValue)); updateProgress(); if (!activeProblem) { populateTopics(); renderList(); } } catch { /* Ignore unrelated or malformed storage events. */ } } });
  route();
  if (!storageAvailable) $('#save-state').textContent = 'Storage unavailable';
})();
