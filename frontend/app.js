const knowledgeForm = document.getElementById('knowledge-form');
const classifyForm = document.getElementById('classify-form');
const scopeForm = document.getElementById('scope-form');
const refreshButton = document.getElementById('refresh-all');

const knowledgeResult = document.getElementById('knowledge-result');
const classifyResult = document.getElementById('classify-result');
const scopeResult = document.getElementById('scope-result');

function setResultBox(el, html) {
  el.innerHTML = html;
  el.classList.remove('hidden');
}

function renderKnowledge(data) {
  const answer = data.answer || 'No answer available.';
  const status = data.status === 'answered' ? 'answered' : 'needs human review';
  const statusClass = data.status === 'answered' ? '' : 'warning';

  const sources = (data.sources || [])
    .map(
      (source) => `
        <li>
          <a href="${source.url}" target="_blank" rel="noreferrer">${source.title}</a>
          <small> (relevance: ${source.relevance})</small>
        </li>
      `,
    )
    .join('');

  setResultBox(
    knowledgeResult,
    `
      <span class="status-pill ${statusClass}">${status}</span>
      <h3>Answer</h3>
      <p>${answer}</p>
      <h4>Sources</h4>
      <ul class="sources-list">${sources || '<li>No supporting sources</li>'}</ul>
    `,
  );
}

function renderClassify(data) {
  const draft = data.draft || {};
  const risk = draft.risk || 'medium';
  const riskClass = risk === 'high' ? 'danger' : risk === 'medium' ? 'warning' : '';

  setResultBox(
    classifyResult,
    `
      <span class="status-pill ${riskClass}">${draft.category || data.category}</span>
      <h3>Email classification</h3>
      <p><strong>Category:</strong> ${data.category}</p>
      <p><strong>Risk:</strong> ${draft.risk || 'medium'}</p>
      <p><strong>Requires human approval:</strong> ${draft.requires_human_approval ? 'Yes' : 'No'}</p>
      <h4>Draft response</h4>
      <div class="code-block">${draft.reply || 'No draft was generated.'}</div>
    `,
  );
}

function renderScope(data) {
  const requirements = (data.requirements || [])
    .map((item) => `<li>${item}</li>`)
    .join('');

  const feasibility = (data.feasibility || [])
    .map(
      (item) => `
        <li>
          <strong>${item.requirement}</strong> — ${item.status}
        </li>
      `,
    )
    .join('');

  setResultBox(
    scopeResult,
    `
      <span class="status-pill ${data.approval_required ? 'warning' : ''}">${data.approval_required ? 'Approval required' : 'Ready to proceed'}</span>
      <h3>Project objective</h3>
      <p>${data.project_objective || 'No project objective found.'}</p>
      <h4>Requirements</h4>
      <ul class="requirements-list">${requirements || '<li>No requirements extracted</li>'}</ul>
      <h4>Feasibility</h4>
      <ul class="meta-list">${feasibility || '<li>No feasibility data</li>'}</ul>
    `,
  );
}

async function apiRequest(path, body) {
  const response = await fetch(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });

  const contentType = response.headers.get('content-type') || '';
  const payload = contentType.includes('application/json') ? await response.json() : await response.text();

  if (!response.ok) {
    throw new Error(payload.detail || payload || 'Request failed.');
  }

  return payload;
}

knowledgeForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const question = document.getElementById('knowledge-question').value.trim();

  try {
    const payload = await apiRequest('/knowledge', { question });
    renderKnowledge(payload);
  } catch (error) {
    setResultBox(knowledgeResult, `<p class="error">${error.message}</p>`);
  }
});

classifyForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const email = {
    from: 'customer@example.com',
    subject: document.getElementById('email-subject').value.trim(),
    body: document.getElementById('email-body').value.trim(),
  };

  try {
    const payload = await apiRequest('/classify', { email });
    renderClassify(payload);
  } catch (error) {
    setResultBox(classifyResult, `<p class="error">${error.message}</p>`);
  }
});

scopeForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const transcript = document.getElementById('scope-transcript').value.trim();

  try {
    const payload = await apiRequest('/scope', { transcript });
    renderScope(payload);
  } catch (error) {
    setResultBox(scopeResult, `<p class="error">${error.message}</p>`);
  }
});

refreshButton.addEventListener('click', () => {
  knowledgeForm.reset();
  classifyForm.reset();
  scopeForm.reset();
  knowledgeResult.classList.add('hidden');
  classifyResult.classList.add('hidden');
  scopeResult.classList.add('hidden');
  document.getElementById('knowledge-question').value = 'How do I update my website logo?';
  document.getElementById('email-subject').value = 'How do I update my logo?';
  document.getElementById('email-body').value = 'Hi, how do I update my website logo in the admin area? Please let me know.';
  document.getElementById('scope-transcript').value = 'The client wants improved search, filters, and a better mobile experience. They want customers to find products more quickly and may add AI-based search later.';
});
