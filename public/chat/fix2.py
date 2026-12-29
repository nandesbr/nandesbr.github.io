t=open('chat.html').read()
t=t.replace("</head>", "<style>#chat{height:calc(100vh - 110px)!important;display:none;flex-direction:column}#msgs{flex:1;overflow-y:auto}.send{display:flex!important;gap:6px;padding:8px;background:#111}</style></head>")
open('chat.html','w').write(t)
print("ALTURA CORRIGIDA")
