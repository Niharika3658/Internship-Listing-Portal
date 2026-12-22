const id = new URLSearchParams(location.search).get("id");
const target = document.getElementById("detail");
function esc(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
async function load(){
  if(!id){target.innerHTML='<h2>Internship not found</h2><a href="/">Return home</a>';return;}
  try{
    const res=await fetch(`/api/internships/${encodeURIComponent(id)}`);
    const item=await res.json();
    if(!res.ok) throw new Error(item.error);
    target.innerHTML=`<p class="eyebrow">${esc(item.domain)}</p><h1>${esc(item.title)}</h1><p class="company">${esc(item.company)}</p>
    <div class="detail-grid"><p><b>Location</b><br>${esc(item.location)}</p><p><b>Work mode</b><br>${esc(item.work_mode)}</p><p><b>Duration</b><br>${esc(item.duration)}</p><p><b>Stipend</b><br>${esc(item.stipend)}</p><p><b>Application deadline</b><br>${esc(item.deadline)}</p></div>
    <h3>About the internship</h3><p>${esc(item.description)}</p><h3>Requirements</h3><p>${esc(item.requirements)}</p><h3>Benefits</h3><p>${esc(item.benefits)}</p>
    <a class="primary-link" href="apply.html?id=${item.id}">Apply now</a>`;
  }catch(e){target.innerHTML='<h2>Internship not found</h2><p class="muted">This internship ID does not exist.</p><a href="/">Return to internships</a>';}
}
load();
