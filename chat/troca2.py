t=open('chat.html').read()
# 1. Apaga o botao Voltar
t=t.replace('<a href="../index.html">⬅ Voltar</a>', '')
t=t.replace('<a href="../index.html">← Voltar</a>', '')
# 2. Faz o Sair ir para a pagina principal
t=t.replace("function sair(){localStorage.removeItem('meuNome');location.reload();}", "function sair(){localStorage.removeItem('meuNome');window.location.href='../index.html';}")
# se a funcao estiver com espaco diferente, garante
if "window.location.href='../index.html'" not in t:
    import re
    t=re.sub(r"function sair\(\)\{.*?\}", "function sair(){localStorage.removeItem('meuNome');window.location.href='../index.html';}", t)
open('chat.html','w').write(t)
print("OK")
