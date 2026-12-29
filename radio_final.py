import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
inicio = t.find('async function buscarFreq')
fim = t.find('mostrarFreq();', inicio)
nova = """async function buscarFreq(){
let lista=document.getElementById('listaRadio');
lista.innerHTML='Buscando radios de SP...';
let p2=document.getElementById('playerRadio');
try{
let r=await fetch('https://de1.api.radio-browser.info/json/stations/search?country=Brazil&hidebroken=true&order=clickcount&reverse=true&limit=30');
let j=await r.json();
lista.innerHTML='';
let fixas=[
 {name:'TESTAR SOM - clica aqui primeiro', url:'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3'}
];
fixas.forEach(s=>{
 let d=document.createElement('div'); d.style.cssText='background:#fff;color:#000;padding:10px;margin:5px 0;border-radius:10px;cursor:pointer;font-weight:bold;font-size:13px'; d.innerText='🔊 '+s.name;
 d.onclick=function(){ p2.src=s.url; p2.volume=1; p2.muted=false; p2.play(); document.getElementById('tocandoRadio').innerText='Tocando teste'; };
 lista.appendChild(d);
});
j.slice(0,8).forEach(s=>{
 let url=(s.url_resolved||s.url||'').replace('http://','https://');
 if(!url) return;
 let d=document.createElement('div'); d.style.cssText='background:rgba(0,0,0,.35);padding:8px;margin:5px 0;border-radius:10px;cursor:pointer;font-size:13px'; d.innerText='▶ '+s.name;
 d.onclick=function(){ p2.src=url; p2.volume=1; p2.muted=false; p2.play().then(()=>{document.getElementById('tocandoRadio').innerText='Tocando: '+s.name;}).catch(()=>{document.getElementById('tocandoRadio').innerText='Aperta o PLAY no player abaixo';}); };
 lista.appendChild(d);
});
}catch(e){ lista.innerHTML='Sem internet, tenta de novo'; }
}
"""
if inicio != -1:
    t = t[:inicio] + nova + t[fim:]
    p.write_text(t)
    print('CORRIGIDO - AGORA ACHA')
else:
    print('NAO ACHEI A FUNCAO')
