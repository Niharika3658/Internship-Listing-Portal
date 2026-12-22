const list = document.getElementById("internshipList");
const fields = ["search", "location", "domain", "duration", "work_mode"];
let allInternships = [];

async function loadInitialData() {
  try {
    const response = await fetch("/api/internships");
    allInternships = await response.json();
    fillOptions("location", [...new Set(allInternships.map(x => x.location))].sort());
    fillOptions("domain", [...new Set(allInternships.map(x => x.domain))].sort());
    fillOptions("duration", [...new Set(allInternships.map(x => x.duration))].sort());
    await loadInternships();
  } catch (error) {
    list.innerHTML = '<p class="error">Could not load internships. Please check that the server is running.</p>';
  }
}
function fillOptions(id, values) {
  const select = document.getElementById(id);
  values.forEach(value => { const option = document.createElement("option"); option.value = value; option.textContent = value; select.appendChild(option); });
}
async function loadInternships() {
  const params = new URLSearchParams();
  fields.forEach(id => { const value = document.getElementById(id).value.trim(); if (value) params.set(id, value); });
  const response = await fetch("/api/internships?" + params.toString());
  const items = await response.json();
  document.getElementById("resultCount").textContent = `${items.length} opportunity${items.length === 1 ? "" : "ies"} found`;
  if (!items.length) { list.innerHTML = '<div class="intern-card"><h3>No internships found</h3><p class="muted">Try changing your search or filters.</p></div>'; return; }
  list.innerHTML = items.map(item => `<article class="intern-card">
    <p class="eyebrow">${escapeHtml(item.domain)}</p><h3>${escapeHtml(item.title)}</h3><p class="company">${escapeHtml(item.company)}</p>
    <div class="chips"><span class="chip">${escapeHtml(item.location)}</span><span class="chip">${escapeHtml(item.work_mode)}</span><span class="chip">${escapeHtml(item.duration)}</span></div>
    <p class="muted">${escapeHtml(item.stipend)}</p><div class="card-bottom"><small>Deadline: ${escapeHtml(item.deadline)}</small><a href="detail.html?id=${item.id}">View details →</a></div>
  </article>`).join("");
}
function escapeHtml(value) { return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }
fields.forEach(id => document.getElementById(id).addEventListener(id === "search" ? "input" : "change", () => loadInternships()));
document.getElementById("clearBtn").addEventListener("click", () => { fields.forEach(id => document.getElementById(id).value = ""); loadInternships(); });
loadInitialData();
