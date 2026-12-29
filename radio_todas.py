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
'87.5':'Radio Comunitária','87.7':'Radio USP','88.1':'Radio Eldorado','88.3':'Radio Feliz FM','88.7':'Radio Globo','89.1':'89 FM','89.5':'Radio Rock 89','90.1':'Radio Cultura FM','90.5':'Radio Gospel FM','91.3':'Radio Tupi','91.7':'Nova Brasil FM','92.1':'Radio Gazeta FM','92.5':'Radio Capital','93.1':'Radio Vida','93.7':'Radio Morada','94.1':'Radio Kiss FM','94.7':'Antena 1','95.3':'Radio Nativa FM','95.7':'Radio Top FM','96.1':'Band FM','96.5':'Radio Mix','97.1':'Radio Transamerica','97.7':'Energia 97','98.1':'Radio 98 FM','98.5':'Metropolitana','99.1':'Jovem Pan','99.5':'Radio Boa Vista','99.9':'Radio Nacional','100.1':'Radio Record','100.9':'Jovem Pan','101.3':'Radio Disney','101.7':'Radio Adore FM','102.1':'Alpha FM','102.5':'Radio 102 FM','103.3':'CBN','103.7':'Radio Musical FM','104.3':'Radio Bandeirantes','104.7':'Radio Vibe','105.1':'Radio Terra','105.9':'Paradisio FM','106.3':'Mix FM','106.7':'Radio Plenitude','107.1':'Radio Terra FM','107.5':'Radio Terra','107.9':'Radio Transcontinental','108.0':'Radio Educadora'
};
let nome=mapa[f];
if(!nome){ lista.innerHTML='Tenta outra frequencia de 87,5 ate 108,0'; return; }
lista.innerHTML='Sintonizando '+f.replace('.',',')+' - '+nome+'...';
function tocar(url, titulo){
 p2.src=url; p2.volume=1; p2.muted=false;
 p2.play().then(()=>{ document.getElementById('tocandoRadio').innerText='Tocando: '+titulo; lista.innerHTML='<div style="background:rgba(0,0,0,.35);padding:10px;border-radius:10px">📻 '+f.replace('.',',')+' - '+titulo+'<br><button onclick="buscarFreq()" style="margin-top:6px;padding:6px 12px;border:none;border-radius:8px">Tentar outra fonte</button></div>'; }).catch(()=>{ document.getElementById('tocandoRadio').innerText='Aperta o PLAY no player abaixo'; });
}
try{
let r=await fetch('https://de1.api.radio-browser.info/json/stations/byname/'+encodeURIComponent(nome));
let j=await r.json();
let s=j.find(x=>x.url_resolved && x.countrycode=='BR') || j.find(x=>x.url_resolved) || j[0];
if(s){ let url=(s.url_resolved||s.url||'').replace('http://','https://'); tocar(url, s.name); return; }
throw new Error('vazio');
}catch(e){ lista.innerHTML='Sem internet ou radio fora do ar. Tenta 98,5 ou 100,9'; }
}
"""
if inicio != -1:
    t = t[:inicio] + nova + t[fim:]
    # adiciona botoes de todas as radios abaixo da lista se ainda nao tem
    if 'todasRadios' not in t:
        botoes = """<div id="todasRadios" style="display:flex;flex-wrap:wrap;gap:4px;justify-content:center;margin-top:8px"></div><script>setTimeout(()=>{let c=document.getElementById('todasRadios');if(!c)return;['89.1','94.7','96.1','97.7','98.5','99.1','100.9','106.3'].forEach(f=>{let b=document.createElement('button');b.innerText=f.replace('.',',');b.style.cssText='padding:6px 10px;border:none;border-radius:20px;background:#fff;font-weight:bold;cursor:pointer';b.onclick=function(){freqAtual=parseFloat(f);mostrarFreq();buscarFreq();};c.appendChild(b);});},500);</script>"""
        t = t.replace('<div id="tocandoRadio"></div>', '<div id="tocandoRadio"></div>' + botoes)
    p.write_text(t)
    print('TODAS AS RADIOS COLOCADAS')
else:
    print('NAO ACHEI')
