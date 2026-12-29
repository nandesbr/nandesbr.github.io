t=open('chat.html').read()
# 1. tira o style ruim que eu coloquei
t=t.replace("<style>html,body{overflow:hidden;height:100%}#msgs{overflow-y:auto;flex:1;min-height:0}#msgs::-webkit-scrollbar{width:0;height:0}</style>", "")
# 2. layout certo: chat ocupa a tela, msgs cresce, barra embaixo sempre visível
t=t.replace("</head>", "<style>html,body{margin:0;height:100%}#chat{display:flex;flex-direction:column;height:100dvh}#msgs{flex:1;overflow-y:auto;min-height:0}</style></head>")
open('chat.html','w').write(t)
print("LAYOUT OK")
