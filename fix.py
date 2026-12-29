import pathlib
p = pathlib.Path("mural/index.html")
t = p.read_text()
old = "function curtir(i){posts[i].likes++;salvar();render()}"
new = "function curtir(i){if(posts[i].get('curtiu')):{posts[i]['likes']-=1;posts[i]['curtiu']=False}else:{posts[i]['likes']+=1;posts[i]['curtiu']=True}salvar();render()}"
# versão JS correta:
new = "function curtir(i){if(posts[i].curtiu){posts[i].likes--;posts[i].curtiu=false}else{posts[i].likes++;posts[i].curtiu=true}salvar();render()}"
print("achei" if old in t else "nao achei")
t = t.replace(old, new)
p.write_text(t)
print("salvo")
