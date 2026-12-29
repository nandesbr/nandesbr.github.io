import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
inicio = t.find('async function buscarFreq')
fim = t.find('mostrarFreq();', inicio)
nova = """async function buscarFreq(){
let lista=document.getElementById('listaRadio');
let p2=document.getElementById('playerRadio');
let f=freqAtual.toFixed(1);
let mapa={
'89.1':'89 FM Radio Rock',
'90.5':'Radio Gospel FM',
'91.7':'Nova Brasil FM',
'92.5':'Radio Capital',
'94.7':'Antena 1',
'95.3':'Radio Nativa FM',
'96.1':'Band FM',
'97.7':'Energia 97',
'98.5':'Metropolitana FM',
'99.1':'Jovem Pan',
'100.9':'Jovem Pan FM',
'101.3':'Radio Disney',
'102.1':'Alpha FM',
'103.3':'CBN',
'104.3':'Radio Bandeirantes',
'105.9':'Paradisio FM',
'106.3':'Mix FM',
'107.9':'Radio Transcontinental'
};
let nome=mapa[f];
if(!nome){ lista.innerHTML='Frequencia '+f.replace('.',',')+' nao tem na lista de SP. Tenta 98,5 ou 100,9'; return; }
lista.innerHTML='Sintonizando '+f.replace('.',',')+' - '+nome+'...';
try{
let r=await fetch('https://de1.api.radio-browser.info/json/stations/search?name='+encodeURIComponent(nome)+'&country=Brazil&hidebroken=true&limit=5');
let j=await r.json();
if(!j.length){ lista.innerHTML='Nao achei '+nome+' agora, tenta de novo'; return; }
let s=j[0];
let url=(s.url_resolved||s.url||'').replace('http://','https://');
p2.src=url; p2.volume=1; p2.muted=false;
p2.play().then(()=>{ document.getElementById('tocandoRadio').innerText='Tocando: '+f.replace('.',',')+' - '+s.name; lista.innerHTML='<div style="background:rgba(0,0,0,.35);padding:10px;border-radius:10px;font-size:14px">📻 '+f.replace('.',',')+' - '+s.name+'</div>'; }).catch(()=>{ document.getElementById('tocandoRadio').innerText='Aperta o PLAY no player abaixo'; });
}catch(e){ lista.innerHTML='Sem internet, tenta de novo'; }
}
"""
if inicio != -1:
    t = t[:inicio] + nova + t[fim:]
    p.write_text(t)
    print('SINTONIA PRONTA')
else:
    print('NAO ACHEI')
