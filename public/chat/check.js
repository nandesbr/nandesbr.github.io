
let meuNome="",minhaFoto="https://i.imgur.com/6VBx3io.png",gravador=null,chunks=[];
function lerFoto(e){let r=new FileReader();r.onload=()=>{minhaFoto=r.result;document.getElementById('preview').src=minhaFoto};r.readAsDataURL(e.target.files[0]);}
function entrar(){meuNome=document.getElementById('nome').value.trim();if(!meuNome) return alert("Digite seu apelido!");localStorage.setItem('meuNome',meuNome);localStorage.setItem('minhaFoto',minhaFoto);document.getElementById('login').style.display='none';document.getElementById('chat').style.display='flex';carregar();navigator.mediaDevices.getUserMedia({audio:true}).then(s=>{window._mic=s;}).catch(()=>{});}
let cacheMsgs=[]; async function carregar(){ try{ let r=await fetch('/api/chat'); cacheMsgs=await r.json(); mostrar(); }catch(e){} } setInterval(carregar,2000);
function mostrar(){let msgs=cacheMsgs;let box=document.getElementById('msgs');box.innerHTML='';msgs.forEach((m,i)=>{let d=document.createElement('div');d.className='msg'+(m.nome===meuNome?' me':'');let c=m.tipo==='audio'?`<audio controls src="${m.texto}"></audio>`:`<p>${m.texto}</p>`;d.innerHTML=`<img class="av" src="${m.foto}"><div class="bubble"><small><b>${m.nome}</b></small>${c}<br><button onclick="apagar(${i})" style="background:rgba(0,0,0,.4);color:#fff;border:none;padding:4px 8px;border-radius:8px">🗑️ Excluir</button></div>`;box.appendChild(d);});box.scrollTop=box.scrollHeight;}
async function salvar(m){ await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(m)}); carregar();navigator.mediaDevices.getUserMedia({audio:true}).then(s=>{window._mic=s;}).catch(()=>{}); }
function enviar(){let i=document.getElementById('texto');let t=i.value.trim();if(!t) return;salvar({nome:meuNome,foto:minhaFoto,texto:t,tipo:'texto'});i.value='';}
async function apagar(i){if(!confirm('Excluir?')) return; let id=cacheMsgs[i].id; await fetch('/api/chat/'+id,{method:'DELETE'}); carregar();navigator.mediaDevices.getUserMedia({audio:true}).then(s=>{window._mic=s;}).catch(()=>{}); }
async function limparTudo(){if(!confirm('Zerar tudo?')) return; await fetch('/api/chat',{method:'DELETE'}); carregar();navigator.mediaDevices.getUserMedia({audio:true}).then(s=>{window._mic=s;}).catch(()=>{}); }
function sair(){localStorage.removeItem('meuNome');window.location.href='../index.html';}



gravando=false; gravador=null; chunks=[]; _t0=0; _micStream=null;
async function iniciarGrav(){
 if(gravando) return; gravando=true; _t0=Date.now();
 let b=document.getElementById('btnMic'); if(b){b.style.background='#f00'; b.textContent='●';}
 try{
  if(!_micStream || !_micStream.active){ _micStream=await navigator.mediaDevices.getUserMedia({audio:true}); }
  chunks=[];
  let mime='audio/webm;codecs=opus'; if(!MediaRecorder.isTypeSupported(mime)) mime='audio/webm'; if(!MediaRecorder.isTypeSupported(mime)) mime='';
  gravador = mime ? new MediaRecorder(_micStream,{mimeType:mime}) : new MediaRecorder(_micStream);
  gravador.ondataavailable=e=>{ if(e.data && e.data.size>0) chunks.push(e.data); };
  gravador.onstop=()=>{
   let bl=new Blob(chunks,{type:'audio/webm'});
   let dur=(Date.now()-_t0)/1000;
   gravador=null;
   if(bl.size<500 || dur<0.4) return;
   let r=new FileReader(); r.onload=()=>salvar({nome:meuNome,foto:minhaFoto,texto:r.result,tipo:'audio'}); r.readAsDataURL(bl);
  };
  gravador.start(200);
  window._ti=setInterval(()=>{ let bb=document.getElementById('btnMic'); if(bb) bb.textContent=Math.floor((Date.now()-_t0)/1000)+'s'; },200);
 }catch(e){ gravando=false; if(b){b.style.background='';b.textContent='🎤';} alert('Permita o microfone!'); }
}
function pararGrav(){
 if(!gravando) return; gravando=false;
 clearInterval(window._ti);
 let b=document.getElementById('btnMic'); if(b){b.style.background='';b.textContent='🎤';}
 if(gravador && gravador.state!=='inactive'){ try{gravador.stop();}catch(e){} }
}
document.addEventListener('DOMContentLoaded',()=>{
 let b=document.getElementById('btnMic'); if(!b) return;
 b.style.touchAction='none'; b.style.userSelect='none';
 b.addEventListener('pointerdown',e=>{e.preventDefault(); iniciarGrav();});
 b.addEventListener('pointerup',e=>{e.preventDefault(); if(Date.now()-_t0<300) setTimeout(pararGrav,300-(Date.now()-_t0)); else pararGrav();});
b.addEventListener('touchmove',e=>{if(gravando) e.preventDefault();},{passive:false});
 b.addEventListener('contextmenu',e=>e.preventDefault());
});
