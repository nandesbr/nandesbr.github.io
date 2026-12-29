t=open('chat.html').read()
# 1. tira o pointerleave e pointercancel que cortam
t=t.replace(" b.addEventListener('pointercancel',pararGrav);\n", "")
t=t.replace(" b.addEventListener('pointerleave',pararGrav);\n", "")
# 2. tira o setPointerCapture que faz o navegador cancelar
t=t.replace("b.setPointerCapture(e.pointerId);", "")
# 3. botão não pode rolar a tela nem ser arrastado
t=t.replace("id=\"btnMic\"", "id=\"btnMic\" style=\"touch-action:none;user-select:none;-webkit-user-select:none\"")
# 4. mostra o tempo gravando no próprio botão pra gente ver se tá cortando
t=t.replace("document.getElementById('btnMic').style.background='#f00';", "document.getElementById('btnMic').style.background='#f00';window._ti=setInterval(()=>{let b=document.getElementById('btnMic');if(b)b.textContent=Math.floor((Date.now()-_t0)/1000)+'s';},200);")
t=t.replace("document.getElementById('btnMic').style.background='';\n if(gravador", "clearInterval(window._ti);document.getElementById('btnMic').textContent='🎤';document.getElementById('btnMic').style.background='';\n if(gravador")
# se o replace de cima não pegou, garante o reset no pararGrav
if "clearInterval(window._ti)" not in t:
    t=t.replace("function pararGrav(){", "function pararGrav(){clearInterval(window._ti);let bb=document.getElementById('btnMic');if(bb)bb.textContent='🎤';")
open('chat.html','w').write(t)
print("SEM CORTAR")
