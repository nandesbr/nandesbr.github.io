import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
# troca a função buscarFreq por uma que funciona de verdade
nova = """
async function buscarFreq(){
let lista=document.getElementById('listaRadio');
lista.innerHTML='Buscando...';
let p=document.getElementById('playerRadio');
p.onerror=function(){document.getElementById('tocandoRadio').innerText='Link falhou, tenta outra radio abaixo';};
try{
let r=await fetch('https://de1.api.radio-browser.info/json/stations/topvote/20');
let j=await r.json();
lista.innerHTML='<div style="background:#fff;color:#000;padding:8px;border-radius:10px;margin:5px 0;cursor:pointer;font-weight:bold" onclick="testarSom()">🔊 TESTAR SOM - clica aqui primeiro</div>';
j.slice(0,6).forEach(s=>{
 let url=(s.url_resolved||s.url||'').replace('http://','https://');
 if(!url) return;
 let d=document.createElement('div');
 d.style.cssText='background:rgba(0,0,0,.35);padding:8px;margin:5px 0;border-radius:10px;cursor:pointer;font-size:13px';
 d.innerText='▶ '+s.name;
 d.onclick=function(){
   p.src=url; p.volume=1; p.muted=false;
   p.play().then(()=>{document.getElementById('tocandoRadio').innerText='Tocando: '+s.name;}).catch(e=>{document.getElementById('tocandoRadio').innerText='Aperta o PLAY no player abaixo';});
 };
 lista.appendChild(d);
});
}catch(e){ lista.innerHTML='Sem internet. Clica em TESTAR SOM'; }
}
function testarSom(){
 let p=document.getElementById('playerRadio');
 p.src='https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3';
 p.volume=1; p.muted=false;
 p.play().then(()=>{document.getElementById('tocandoRadio').innerText='TESTE TOCANDO - se ouviu, o
