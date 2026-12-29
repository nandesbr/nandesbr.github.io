html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MURAL @AVAGASSP</title>
<style>
body{font-family:system-ui,sans-serif;background:#0f172a;color:#fff;margin:0;padding:16px}
h1{text-align:center}
.box{max-width:600px;margin:0 auto}
input,textarea{width:100%;padding:10px;border-radius:10px;border:none;margin:6px 0;box-sizing:border-box}
button{background:#22c55e;color:#000;font-weight:700;padding:10px 14px;border:none;border-radius:10px;cursor:pointer}
.card{background:#1e293b;padding:12px;border-radius:12px;margin:12px 0}
.small{font-size:12px;opacity:.7}
.like{background:#334155;color:#fff;margin-top:8px}
.com{font-size:14px;background:#0f172a;padding:6px 8px;border-radius:8px;margin-top:6px}
</style>
</head>
<body>
<div class="box">
<h1>📌 MURAL @AVAGASSP</h1>
<p style="text-align:center" class="small">Agora todo mundo vê o mesmo mural!</p>
<input id="nome" placeholder="Seu nome">
<textarea id="texto" placeholder="Escreva no mural..."></textarea>
<button onclick="postar()">Publicar no mural</button>
<div id="lista"></div>
</div>
<script>
async function carregar(){
  const r = await fetch('/api/mural');
  const posts = await r.json();
  const div = document.getElementById('lista');
  div.innerHTML = '';
  posts.forEach(p=>{
    const d=document.createElement('div');
    d.className='card';
    d.innerHTML = '<b>'+(p.nome||'Anônimo')+'</b> <span class="small">'+new Date(p.data||Date.now()).toLocaleString('pt-BR')+'</span><div>'+(p.texto||'')+'</div><button class="like" onclick="curtir(\\''+p.id+'\\')">❤️ '+ (p.likes||0) +'</button><div>'+ (p.comentarios||[]).map(c=>'<div class="com"><b>'+c.nome+':</b> '+c.texto+'</div>').join('') +'</div><input placeholder="Comentar..." onkeydown="if(event.key===\'Enter\') comentar(\\''+p.id+'\\',this)"> ';
    div.appendChild(d);
  });
}
async function postar(){
  const nome=document.getElementById('nome').value||'Anônimo';
  const texto=document.getElementById('texto').value;
  if(!texto.trim()) return alert('Escreva algo!');
  await fetch('/api/mural',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome,texto})});
  document.getElementById('texto').value='';
  carregar();
}
async function curtir(id){
  await fetch('/api/mural/'+id+'/like',{method:'POST'});
  carregar();
}
async function comentar(id,el){
  const nome=document.getElementById('nome').value||'Anônimo';
  const texto=el.value;
  if(!texto.trim()) return;
  await fetch('/api/mural/'+id+'/comentario',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome,texto})});
  carregar();
}
carregar();
setInterval(carregar, 5000);
</script>
</body>
</html>
"""
open('mural/index.html','w').write(html)
print('mural novo salvo')
