html = open('mural/index.html').read()
# Vamos reescrever com o design que voce quer, mas usando a API
novo = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MURAL @AVAGASSP</title>
<style>
body{background:#000;color:#fff;font-family:system-ui,sans-serif;margin:0;padding:16px}
h1{font-size:28px}
input,textarea,select{width:100%;padding:12px;border-radius:12px;border:none;margin:6px 0;box-sizing:border-box;font-size:15px}
button{cursor:pointer;border:none}
.filtros{display:flex;gap:8px;overflow-x:auto;padding:6px 0}
.filtros button{background:#222;color:#fff;padding:8px 14px;border-radius:20px;white-space:nowrap}
.filtros button.ativo{background:#fff;color:#000}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.card{padding:12px;border-radius:14px;color:#000;min-height:100px}
.card b{font-size:13px;opacity:.7;font-weight:400}
.card .txt{font-size:17px;margin:6px 0}
.card .autor{font-size:14px;opacity:.8}
.btn-post{background:#ffeb00;color:#000;font-weight:800;padding:14px;border-radius:12px;width:100%;font-size:17px;margin-top:8px}
.like{background:transparent;font-size:16px;padding:0}
</style>
</head>
<body>
<h1>📌 MURAL @AVAGASSP</h1>
<input id="busca" placeholder="🔍 Buscar no mural..." oninput="render()">
<div class="filtros" id="filtros">
<button class="ativo" onclick="setFiltro('Todos',this)">Todos</button>
<button onclick="setFiltro('Ideias',this)">Ideias</button>
<button onclick="setFiltro('Lembretes',this)">Lembretes</button>
<button onclick="setFiltro('Inspirações',this)">Inspirações</button>
<button onclick="setFiltro('Metas',this)">Metas</button>
</div>
<div class="grid" id="lista"></div>
<p style="margin-top:20px">Seu @ do Instagram (opcional)</p>
<input id="nome" placeholder="@seu.instagram">
<textarea id="texto" placeholder="Escreva algo no mural..."></textarea>
<select id="categoria"><option>Ideias</option><option>Lembretes</option><option>Inspirações</option><option>Metas</option></select>
<select id="cor"><option value="#ffeb00">Amarelo</option><option value="#ff9ecb">Rosa</option><option value="#a5f3a5">Verde</option><option value="#a5c8ff">Azul</option><option value="#ffcc80">Laranja</option></select>
<button class="btn-post" onclick="postar()">Postar no Mural</button>
<script>
let todos=[]; let filtro='Todos';
async function carregar(){
  const r=await fetch('/api/mural'); todos=await r.json(); render();
}
function setFiltro(f,el){ filtro=f; document.querySelectorAll('.filtros button').forEach(b=>b.classList.remove('ativo')); el.classList.add('ativo'); render(); }
function render(){
  const busca=(document.getElementById('busca').value||'').toLowerCase();
  const div=document.getElementById('lista'); div.innerHTML='';
  todos.filter(p=>(filtro==='Todos'||p.categoria===filtro)&&((p.texto||'').toLowerCase().includes(busca))).forEach(p=>{
    const d=document.createElement('div'); d.className='card'; d.style.background=p.cor||'#ffeb00';
    d.innerHTML='<b>'+(p.categoria||'Ideias')+'</b><div class="txt">'+(p.texto||'')+'</div><div class="autor">@'+(p.nome||'anonimo').replace('@','')+'</div><button class="like" onclick="curtir(\\''+p.id+'\\')">❤️ '+(p.likes||0)+' X</button>';
    div.appendChild(d);
  });
}
async function postar(){
  const nome=document.getElementById('nome').value||'anonimo';
  const texto=document.getElementById('texto').value;
  const categoria=document.getElementById('categoria').value;
  const cor=document.getElementById('cor').value;
  if(!texto.trim()) return alert('Escreva algo!');
  await fetch('/api/mural',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome,texto,categoria,cor})});
  document.getElementById('texto').value=''; carregar();
}
async function curtir(id){ await fetch('/api/mural/'+id+'/like',{method:'POST'}); carregar(); }
carregar(); setInterval(carregar,5000);
</script>
</body>
</html>
"""
open('mural/index.html','w').write(novo)
print('mural bonito compartilhado salvo')
