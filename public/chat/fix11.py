t=open('chat.html').read()
# 1. barra: esconde a barra do #msgs, só deixa rolar quando encher
# tira o style que colocamos na etapa 19
t=t.replace("<style>html,body{margin:0;height:100%}#chat{display:flex;flex-direction:column;height:100dvh}#msgs{flex:1;overflow-y:auto;min-height:0}</style>", "")
t=t.replace("</head>", "<style>html,body{margin:0;height:100%;overflow:hidden}#chat{display:flex;flex-direction:column;height:100dvh;overflow:hidden}#msgs{flex:1;overflow-y:auto;min-height:0;scrollbar-width:none;-ms-overflow-style:none}#msgs::-webkit-scrollbar{display:none}</style></head>")
# 2. áudio: enquanto segura, não deixa a tela rolar e cancelar o pointer
t=t.replace("b.addEventListener('pointerup',e=>{e.preventDefault(); pararGrav();});", "b.addEventListener('pointerup',e=>{e.preventDefault(); if(Date.now()-_t0<300) setTimeout(pararGrav,300-(Date.now()-_t0)); else pararGrav();});\nb.addEventListener('touchmove',e=>{if(gravando) e.preventDefault();},{passive:false});")
open('chat.html','w').write(t)
print("OK")
