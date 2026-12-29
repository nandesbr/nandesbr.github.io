t=open('chat.html').read()
css="<style>body{background:#0b141a!important}#chat{background:#0b141a!important;display:flex;flex-direction:column;height:100dvh}#msgs{flex:1;overflow-y:auto;scrollbar-width:none}#msgs::-webkit-scrollbar{display:none}.msg{max-width:80%!important;padding:8px 10px!important;border-radius:10px!important}.msg.mim{background:#005c4b!important;align-self:flex-end}.send{background:#0b141a!important;padding:6px!important;display:flex!important;gap:6px!important}.send input{flex:1!important;background:#202c33!important;border-radius:25px!important;color:#fff!important}#btnMic{width:48px!important;height:48px!important;border-radius:50%!important;background:#00a884!important;color:#fff!important}</style>"
t=t.replace("</head>", css+"</head>")
open('chat.html','w').write(t)
print("OK")
