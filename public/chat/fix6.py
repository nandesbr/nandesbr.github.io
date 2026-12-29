t=open('chat.html').read()
# 1. tira os listeners antigos de touch+mouse
import re
t=re.sub(r"window\.addEventListener\('load',\(\)=>\{.*?contextmenu.*?\}\);", "", t, flags=re.S)
# 2. pede o mic logo ao entrar, pra não ter atraso na hora de segurar
t=t.replace("carregar();", "carregar();navigator.mediaDevices.getUserMedia({audio:true}).then(s=>{window._mic=s;}).catch(()=>{});")
# 3. nova lógica com Pointer Events + espera o gravador existir
old="async function iniciarGrav(){"
new="""let _pendeParar=false; let _t0=0;
async function iniciarGrav(){
 _pendeParar=false; _t0=Date.now();
 if(gravando) return; gravando=true;
 document.getElementById('btnMic').style.background='#f00';
 try{
  let s=window._mic; if(!s||!s.active){s=await navigator.mediaDevices.getUserMedia({audio:true});window._mic=s;}
  chunks=[];gravador=new MediaRecorder(s);gravador.ondataavailable=e=>{if(e.data.size)chunks.push(e.data)};
  gravador.onstop=()=>{let b=new Blob(chunks,{type:'audio/webm'});if(b.size<1000){gravador=null;return;}let r=new FileReader();r.onload=()=>salvar({nome:meuNome,foto:minhaFoto,texto:r.result,tipo:'audio'});r.readAsDataURL(b);gravador=null;};
  gravador.start(250);
  if(_pendeParar){setTimeout(()=>{if(gravador&&gravador.state!=='inactive')gravador.stop();},400);}
 }catch(e){gravando=false;document.getElementById('btnMic').style.background='';alert('Permita o microfone!');}
}
async function iniciarGravOLD(){"""
t=t.replace(old,new)
# 4. parar: se gravador ainda não existe, marca pra parar quando existir
t=t.replace("function pararGrav(){\n if(!gravando) return; gravando=false;", "function pararGrav(){\n if(!gravando) return; gravando=false; _pendeParar=true;")
# 5. listeners novos: só Pointer Events
t=t.replace("</script>", """
window.addEventListener('load',()=>{
 let b=document.getElementById('btnMic'); if(!b) return;
 b.addEventListener('pointerdown',e=>{e.preventDefault();b.setPointerCapture(e.pointerId);iniciarGrav();});
 b.addEventListener('pointerup',e=>{e.preventDefault();pararGrav();});
 b.addEventListener('pointercancel',pararGrav);
 b.addEventListener('pointerleave',pararGrav);
 b.addEventListener('contextmenu',e=>e.preventDefault());
});
</script>""")
open('chat.html','w').write(t)
print("POINTER OK")
