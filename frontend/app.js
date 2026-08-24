const API="http://127.0.0.1:8000";
const chat=document.getElementById("chat"),form=document.getElementById("chatForm"),input=document.getElementById("question"),sources=document.getElementById("sources"),status=document.getElementById("apiStatus"),fileInput=document.getElementById("fileInput"),uploadState=document.getElementById("uploadState"),documents=document.getElementById("documents");

function esc(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[c]))}

function addMessage(text,role){const el=document.createElement("div");el.className=`message ${role}`;el.innerHTML=`${role==="assistant"?'<div class="avatar">KD</div>':""}<div>${role==="assistant"?"<small>KnowledgeDesk</small>":""}<div class="bubble">${esc(text)}</div></div>`;chat.appendChild(el);chat.scrollTop=chat.scrollHeight}

function renderSources(items){if(!items?.length){sources.className="empty";sources.textContent="No sources returned.";return}sources.className="";sources.innerHTML=items.map(i=>`<div class="source-card"><strong>${esc(i.document)}</strong><span>chunk ${esc(i.chunk)} · similarity ${esc(i.score)}</span></div>`).join("")}

function renderDocuments(items){documents.innerHTML="";items.forEach(i=>{const card=document.createElement("div");card.className="document-card";card.innerHTML=`<div class="file-icon">${esc(i.type.toUpperCase())}</div><div><strong title="${esc(i.name)}">${esc(i.name)}</strong><span>${Math.max(1,Math.round(i.size/1024))} KB · indexed</span></div>`;documents.appendChild(card)})}

async function loadDocuments(){try{const r=await fetch(`${API}/documents`);const d=await r.json();renderDocuments(d.documents||[])}catch{}}

async function uploadFile(file){const fd=new FormData();fd.append("file",file);uploadState.textContent=`Uploading ${file.name}...`;try{const r=await fetch(`${API}/upload`,{method:"POST",body:fd});const d=await r.json();if(!r.ok)throw Error(d.detail||`API ${r.status}`);uploadState.textContent=`${d.filename} indexed successfully`;renderDocuments(d.documents||[]);addMessage(`${d.filename} was uploaded and added to the knowledge base.`,"assistant")}catch(e){uploadState.textContent=`Upload failed: ${e.message}`}finally{fileInput.value=""}}

async function ask(q){addMessage(q,"user");addMessage("Retrieving relevant context...","assistant");const pending=chat.lastElementChild;try{const r=await fetch(`${API}/ask`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q})});if(!r.ok)throw Error(`API ${r.status}`);const d=await r.json();pending.remove();addMessage(d.answer,"assistant");renderSources(d.sources)}catch(e){pending.remove();addMessage(`Connection error: ${e.message}`,"assistant")}}

fileInput.addEventListener("change",()=>{const f=fileInput.files?.[0];if(f)uploadFile(f)});
form.addEventListener("submit",e=>{e.preventDefault();const q=input.value.trim();if(!q)return;input.value="";ask(q)});
document.querySelectorAll("[data-prompt]").forEach(b=>b.addEventListener("click",()=>ask(b.dataset.prompt)));
fetch(`${API}/health`).then(r=>{if(!r.ok)throw Error();status.textContent="API connected"}).catch(()=>status.textContent="API offline");
loadDocuments();
