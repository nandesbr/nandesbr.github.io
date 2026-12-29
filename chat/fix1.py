t=open('chat.html').read()
t=t.replace("document.getElementById('chat').style.display='flex';mostrar();", "document.getElementById('chat').style.display='flex';carregar();")
open('chat.html','w').write(t)
print("CORRIGIDO")
