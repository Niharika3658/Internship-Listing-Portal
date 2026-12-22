const params=new URLSearchParams(location.search);
const internshipId=params.get("id");
const form=document.getElementById("applicationForm");
const message=document.getElementById("formMessage");
async function showRole(){
  try{const r=await fetch(`/api/internships/${encodeURIComponent(internshipId)}`);const d=await r.json();if(!r.ok)throw new Error();document.getElementById("roleName").textContent=`Applying for: ${d.title} at ${d.company}`;}
  catch{document.getElementById("roleName").textContent="Internship not found. Please return to the listings.";form.querySelector("button").disabled=true;}
}
form.addEventListener("submit",async e=>{
  e.preventDefault();message.textContent="Submitting...";message.className="muted";
  const button=document.getElementById("submitBtn");button.disabled=true;
  const payload={internship_id:internshipId,name:document.getElementById("name").value.trim(),email:document.getElementById("email").value.trim(),phone:document.getElementById("phone").value.trim(),resume_filename:document.getElementById("resume").value.trim(),cover_note:document.getElementById("cover").value.trim()};
  try{const r=await fetch("/api/applications",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});const d=await r.json();if(!r.ok)throw new Error(d.error||"Could not submit application.");location.href=`success.html?id=${d.application_id}`;}
  catch(err){message.textContent=err.message;message.className="error";button.disabled=false;}
});
showRole();
