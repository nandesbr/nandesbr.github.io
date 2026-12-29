
let freqAtual=87.5;
function mostrarFreq(){document.getElementById('numFreq').innerText=freqAtual.toFixed(1).replace('.',',');document.getElementById('inputFreq').value=freqAtual.toFixed(1).replace('.',',');}
function mudarFreq(v){freqAtual=Math.round((freqAtual+v)*10)/10;if(freqAtual<87.5)freqAtual=87.5;if(freqAtual>108)freqAtual=108;mostrarFreq();}
function digitarFreq(v){v=v.replace(',','.');freqAtual=parseFloat(v)||87.5;document.getElementById('numFreq').innerText=freqAtual.toFixed(1).replace('.',',');}
async function buscarFreq(){
try{
let inputs=document.querySelectorAll('input');
for(let i of inputs){ let v=(i.value||'').replace(',','.'); if(v && !isNaN(parseFloat(v)) && parseFloat(v)>80 && parseFloat(v)<110){ freqAtual=parseFloat(v); } }
let topo=document.querySelector('h1,h2');
}catch(e){}
//fix_sync

let p2=document.getElementById('playerRadio');
let f=freqAtual;
let lista={
'98.5':['Metropolitana','https://ice.fabricahost.com.br/metropolitana985sp'],
'100.9':['Jovem Pan','https://playerservices.streamtheworld.com/api/livestream-redirect/JOVEMPAN_FM.mp3'],
'96.1':['Band FM','https://playerservices.streamtheworld.com/api/livestream-redirect/BAND_FM.mp3'],
'106.3':['Mix FM','https://playerservices.streamtheworld.com/api/livestream-redirect/MIXFM_SP.mp3'],
'95.3':['Nativa','https://playerservices.streamtheworld.com/api/livestream-redirect/NATIVA_FM.mp3'],
'102.1':['Alpha FM','https://playerservices.streamtheworld.com/api/livestream-redirect/ALPHA_FM.mp3'],
'103.3':['CBN','https://playerservices.streamtheworld.com/api/livestream-redirect/CBN_SP.mp3'],
'89.1':['89 FM','https://playerservices.streamtheworld.com/api/livestream-redirect/89FM_SP.mp3'],
'91.7':['Nova Brasil','https://playerservices.streamtheworld.com/api/livestream-redirect/NOVABRASIL_FM.mp3'],
'97.7':['Energia 97','https://ice.fabricahost.com.br/energia97']
};
let chave=f.toFixed(1);
let achado=lista[chave];
if(!achado){
 // pega a mais proxima que tem link
 let ks=Object.keys(lista); let melhor=ks[0], md=999;
 ks.forEach(k=>{ let d=Math.abs(parseFloat(k)-f); if(d<md){md=d; melhor=k;} });
 chave=melhor; achado=lista[chave];
}
document.getElementById('tocandoRadio').innerText='Tocando: '+achado[0]+' '+chave;
p2.src=achado[1]; p2.volume=1; p2.muted=false;
try{ await p2.play(); }catch(e){
try{
let r=await fetch('https://de1.api.radio-browser.info/json/stations/byname/'+encodeURIComponent(achado[0]));
let j=await r.json();
let st=j.find(x=>x.url_resolved && x.countrycode=='BR') || j.find(x=>x.url_resolved);
if(st){ p2.src=st.url_resolved||st.url; await p2.play(); document.getElementById('tocandoRadio').innerText='Tocando: '+achado[0]+' '+chave; }
else document.getElementById('tocandoRadio').innerText='Radio fora do ar: '+achado[0];
}catch(e2){ document.getElementById('tocandoRadio').innerText='Sem internet ou radio fora do ar: '+achado[0]; }
}
}
mostrarFreq();

;

const _q = new URLSearchParams(location.search);
const _numUrl = _q.get("numero") || _q.get("user") || "";
if (_numUrl) document.getElementById("user").value = _numUrl;

localStorage.removeItem('bot_numero');
document.getElementById('user').value='';
document.getElementById('esqueci').onclick=async(e)=>{e.preventDefault();let r=await fetch("/forgot-password",{method:"POST"});let j=await r.json();document.getElementById('msgEsqueci').innerText=j.message;};
document.getElementById('f').onsubmit=async(e)=>{e.preventDefault();let user=document.getElementById('user').value.trim();let pass=document.getElementById('pass').value;let numero=user.replace(/\D/g,'');let r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({user,pass,numero,senha:pass})}).catch(()=>null);let ok=false;if(r){let j=await r.json();ok=j.ok}if(!ok){let fd=new URLSearchParams();fd.append('user',user);fd.append('pass',pass);let r2=await fetch('/login',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:fd});if(r2.url.includes('index1')) ok=true;}if(ok){location.href='index1.html?numero='+encodeURIComponent(numero||user)+'&auto=1&carregar_grupos=1';}else{alert('Login ou senha errados')}};
