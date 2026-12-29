import pathlib, re
p = pathlib.Path("mural/index.html")
t = p.read_text()
t = t.replace("Mural Nandes", "MURAL @AVAGASSP")
old = "var posts=[];"
new = "var posts=[];var meuId=localStorage.getItem('meu_id');if(!meuId){meuId='u'+Date.now()+''+Math.floor(Math.random()*9999);localStorage.setItem('meu_id',meuId)}"
if old in t:
    t = t.replace(old, new, 1)
    print("ok id")
t = re.sub(r"posts\.push\(\{insta:", "posts.push({dono:meuId,insta:", t, count=1)
print("ok dono")
old2 = "function apagar(i){var s=prompt('Senha? Dica: 2573***');if(s=='2573120'){posts.splice(i,1);salvar();render()}}"
new2 = "function apagar(i){if(posts[i].dono==meuId){if(confirm('Apagar seu post?')){posts.splice(i,1);salvar();render()}return}var s=prompt('Senha? Dica: 2573***');if(s=='2573120'){posts.splice(i,1);salvar();render()}}"
if old2 in t:
    t = t.replace(old2, new2)
    print("ok apagar")
else:
    print("nao achei apagar")
p.write_text(t)
print("salvo")
