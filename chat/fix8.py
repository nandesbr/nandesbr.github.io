import re
t=open('chat.html').read()
# 1. apaga TODAS as funções velhas de mic
t=re.sub(r"let gravando.*?function gravarOLD.*?}\n", "", t, flags=re.S)
t=re.sub(r"let _pendeParar.*?async function iniciarGravOLD.*?}\n", "", t, flags=re.S)
t=re.sub(r"async function gravar\(\).*?}\n", "", t, flags=re.S)
t=re.sub(r"window\.addEventListener\('load',\(\)=>\{\s*let b=document\.getElementById\('btnMic'\).*?contextmenu.*?\}\);", "", t, flags=re.S)
# 2. corrige a barra: body sem scroll, msgs só com scroll quando precisa
t=t.replace("</head>", "<style>html,body{overflow:hidden;height:100%}#msgs{overflow-y:auto;flex:1;min-height:0}#msgs::-webkit-scrollbar{width:0;height:0}</style></head>")
# 3. insere UMA função limpa só
clean="""
let gravando=false, gravador=null, chunks=[], _t0=0, _micStream=null;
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
 b.addEventListener('pointerup',e=>{e.preventDefault(); pararGrav();});
 b.addEventListener('contextmenu',e=>e.preventDefault());
});
"""
t=t.replace("</script>", clean+"</script>")
open('chat.html','w').write(t)
print("LIMPO")
