t=open('chat.html').read()
# tira o let da nossa declaração, usa a que já existia
t=t.replace("let gravando=false, gravador=null, chunks=[], _t0=0, _micStream=null;", "gravando=false; gravador=null; chunks=[]; _t0=0; _micStream=null;")
open('chat.html','w').write(t)
print("OK")
