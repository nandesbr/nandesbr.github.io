import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
bloco = """
<div style="width:92%;max-width:430px;margin:10px auto;padding:12px;background:linear-gradient(135deg,#ff0055,#7a00ff);border-radius:20px;text-align:center;color:#fff">
<div style="font-weight:bold">RADIO NO TOPO</div>
<div style="font-size:34px;font-weight:bold"><span id="numFreq">87.5</span> MHz</div>
<div style="display:flex;justify-content:center;gap:10px;align-items:center">
<button onclick="mudarFreq(-0.1)" style="width:50px;height:50px;font-size:26px;border:none;border-radius:50%;background:#fff">-</button>
<input id="inputFreq" type="text" inputmode="decimal" value="87,5" oninput="digitarFreq(this.value)" style="width:90px;padding:10px;text-align:center;font-size:18px;border:none;border-radius:12px">
<button onclick="mudarFreq(0.1)" style="width:50px;height:50px;font-size:26px;border:none;border-radius:50%;background:#fff">+</button>
</div>
<button onclick="buscarFreq()" style="width:100%;padding:12px;margin-top:10px;background:#000;color:#fff;border:none;border-radius:12px;font-weight:bold">Buscar essa frequencia</button>
<div id="listaRadio"></div>
<audio id="playerRadio" controls style="width:100%;margin-top:8px"></audio>
<div id="tocandoRadio"></div>
</div>
<script>
let freqAtual=87.5;
function mostrarFreq(){document.getElementById('numFreq').innerText=freqAtual.toFixed(1).replace('.',',');document.getElementById('inputFreq').value=freqAtual.toFixed(1).replace('.',',');}
function mudarFreq(v){freqAtual=Math.round((freqAtual+v)*10)/10;if(freqAtual<87.5)freqAtual=87.5;if(freqAtual>108)freqAtual=108;mostrarFreq();}
function digitarFreq(v){v=v.replace(',','.');freqAtual=parseFloat(v)||87.5;document.getElementById('numFreq').innerText=freqAtual.toFixed(1).replace('.',',');}
async function buscarFreq(){
let lista=document.getElementById('listaRadio');lista.innerHTML='Buscando...';
try{
let r=await fetch('https://de1.api.radio-browser.info/json/stations/search?country=Brazil&hidebroken=true&order=clickcount&reverse=true&limit=200');
let j=await r.json();
let f=freqAtual.toFixed(1);
let achadas=j.filter(s=>s.name.includes(f) || s.name.includes(f.replace('.',',')));
lista.innerHTML='';
if(!achadas.length){lista.innerHTML='Nenhuma radio com '+f+' achada. Tenta outra';return;}
achadas.slice(0,6).forEach(s=>{let d=document.createElement('div');d.style.cssText='background:rgba(0,0,0,.35);padding:10px;margin:6px 0;border-radius:12px;cursor:pointer';d.innerText='▶ '+s.name;d.onclick=function(){let p=document.getElementById('playerRadio');p.src=s.url_resolved;p.play();document.getElementById('tocandoRadio').innerText='Tocando: '+s.name;};lista.appendChild(d);});
}catch(e){lista.innerHTML='Sem internet. Tenta de novo.';}
}
mostrarFreq();
</script>
"""
if 'numFreq' not in t:
    t = re.sub(r'<body[^>]*>', lambda m: m.group(0)+chr(10)+bloco, t, count=1)
    p.write_text(t)
    print('RADIO COLOCADA NO TOPO')
else:
    print('JA TEM RADIO')
