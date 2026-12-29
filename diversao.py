import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
bloco = """
<div style="width:92%;max-width:430px;margin:10px auto;padding:14px;background:#111;color:#fff;border-radius:20px;text-align:center;border:1px solid #ff0055">
<div style="font-weight:bold;font-size:18px">🎮 DIVERSAO DO DIA</div>
<div id="fraseDia" style="margin:10px 0;font-size:14px;opacity:.9">Carregando frase...</div>
<button onclick="sorteDia()" style="width:100%;padding:12px;background:linear-gradient(90deg,#ff0055,#7a00ff);color:#fff;border:none;border-radius:12px;font-weight:bold">🍀 MINHA SORTE DE HOJE</button>
<div id="resultadoSorte" style="margin:10px 0;font-weight:bold"></div>
<div style="background:#222;padding:10px;border-radius:12px">
<div>⚡ JOGO DO CLIQUE - <span id="pontos">0</span> pontos</div>
<div id="tempoJogo">10s</div>
<button onclick="clicarJogo()" style="width:100%;padding:14px;margin-top:8px;background:#00ff88;border:none;border-radius:12px;font-size:18px;font-weight:bold">CLICA AQUI!</button>
<button onclick="comecarJogo()" style="margin-top:8px;padding:8px 14px;background:#fff;border:none;border-radius:10px">Recomeçar jogo</button>
</div>
<div style="margin-top:10px;font-size:12px;opacity:.7">Volta amanhã, tem sorte nova todo dia!</div>
</div>
<script>
let frases=["Hoje é seu dia de brilhar!","Uma oportunidade boa vai aparecer.","Alguém vai te elogiar hoje.","Seu esforço vai ser recompensado.","Hoje é dia de tentar algo novo!"];
document.getElementById('fraseDia').innerText = frases[new Date().getDate() % frases.length];
function sorteDia(){
let sortes=["🍀 Você vai ter sorte hoje!","💰 Dinheiro inesperado a caminho","❤️ Alguém pensa em você","⭐ Hoje é seu dia de sorte","🎉 Uma notícia boa vem aí"];
document.getElementById('resultadoSorte').innerText = sortes[Math.floor(Math.random()*sortes.length)];
}
let pontos=0, tempo=10, jogando=false, timer=null;
function comecarJogo(){pontos=0;tempo=10;jogando=true;document.getElementById('pontos').innerText='0';document.getElementById('tempoJogo').innerText='10s';clearInterval(timer);timer=setInterval(()=>{tempo--;document.getElementById('tempoJogo').innerText=tempo+'s';if(tempo<=0){clearInterval(timer);jogando=false;document.getElementById('tempoJogo').innerText='Fim! Você fez '+pontos+' pontos';}},1000);}
function clicarJogo(){if(!jogando){comecarJogo();return;} pontos++; document.getElementById('pontos').innerText=pontos;}
</script>
"""
if 'DIVERSAO DO DIA' not in t:
    t = re.sub(r'<body[^>]*>', lambda m: m.group(0)+chr(10)+bloco, t, count=1)
    p.write_text(t)
    print('DIVERSAO COLOCADA')
else:
    print('JA TEM DIVERSAO')
