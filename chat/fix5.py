t=open('chat.html').read()
# 1. tira o onclick do botão
t=t.replace('<button id="btnMic" onclick="gravar()">', '<button id="btnMic">')
# 2. troca a função gravar por segurar/soltar
old="async function gravar(){if(gravador){gravador.stop();return;}"
new="""let gravando=false;
async function iniciarGrav(){
 if(gravando) return; gravando=true;
 document.getElementById('btnMic').style.background='#f00';
 try{let s=await navigator.mediaDevices.getUserMedia({audio:true});chunks=[];gravador=new MediaRecorder(s);gravador.ondataavailable=e=>{if(e.data.size)chunks.push(e.data)};gravador.onstop=()=>{let b=new Blob(chunks,{type:'audio/webm'});let r=new FileReader();r.onload=()=>salvar({nome:meuNome,foto:minhaFoto,texto:r.result,tipo:'audio'});r.readAsDataURL(b);gravador=null;s.getTracks().forEach(x=>x.stop())};gravador.start();}
 catch(e){gravando=false;document.getElementById('btnMic').style.background='';alert('Permita o microfone!');}
}
function pararGrav(){
 if(!gravando) return; gravando=false;
 document.getElementById('btnMic').style.background='';
 if(gravador&&gravador.state!=='inactive') gravador.stop();
}
function gravar(){if(gravando) pararGrav(); else iniciarGrav();}
window.addEventListener('load',()=>{
 let b=document.getElementById('btnMic'); if(!b) return;
 b.addEventListener('touchstart',e=>{e.preventDefault();iniciarGrav();},{passive:false});
 b.addEventListener('touchend',e=>{e.preventDefault();pararGrav();});
 b.addEventListener('touchcancel',pararGrav);
 b.addEventListener('mousedown',e=>{e.preventDefault();iniciarGrav();});
 b.addEventListener('mouseup',pararGrav);
 b.addEventListener('mouseleave',pararGrav);
 b.addEventListener('contextmenu',e=>e.preventDefault());
});
async function gravarOLD(){if(gravador){gravador.stop();return;}"""
t=t.replace(old, new)
open('chat.html','w').write(t)
print("SEGURAR OK")
