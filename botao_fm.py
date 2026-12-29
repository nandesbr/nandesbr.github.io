import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
if 'abrirFM' not in t:
    botao = """<button onclick="abrirFM()" id="btnFM" style="margin-top:8px;padding:10px 20px;border:none;border-radius:20px;background:#ffcc00;font-weight:bold;width:100%;display:none">📻 SEM INTERNET? ABRIR RADIO FM DO CELULAR</button><script>function abrirFM(){ try{ window.location.href='intent://fm#Intent;package=com.android.fmradio;end'; setTimeout(()=>{ window.location.href='intent://fm#Intent;package=com.miui.fm;end'; },800); setTimeout(()=>{ alert('Abre ai o app Radio FM que ja vem no seu celular e coloca o fone de ouvido como antena'); },1500); }catch(e){ alert('Abre o app Radio FM do celular'); } } function checarNet(){ let b=document.getElementById('btnFM'); if(b) b.style.display = navigator.onLine ? 'none' : 'block'; } window.addEventListener('online',checarNet); window.addEventListener('offline',checarNet); setTimeout(checarNet,1000);</script>"""
    # coloca depois do tocandoRadio
   
