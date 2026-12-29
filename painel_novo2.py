import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
print('ANTES:', 'radioTopoNovo' in t)
# remove painel velho se tiver pela metade
t = re.sub(r'<div id="radioTopoNovo".*?</script>', '', t, flags=re.S)
novo = """<div id="radioTopoNovo" style="background:linear-gradient(135deg,#ff0080,#7b00ff,#00e5ff);padding:3px;border-radius:22px;margin:10px;box-shadow:0 0 25px #ff0080"><div style="background:#000;border-radius:19px;padding:14px;text-align:center;color:#fff"><div style="font-size:12px;letter-spacing:3px">RADIO NO TOPO - FLASH</div><div style="font-size:42px;font-weight:900"><span id="freqTopo">98.5</span> MHz</div><div id="nomeTopo" style="color:#00ffcc;font-weight:bold">Metropolitana - Bauru</div><div style="display:flex;justify-content:center;gap:10px;margin-top:10px"><button onclick="mudarFreq(-0.1)" style="padding:12px 16px;border-radius:50%">-</button><input id="inputFreqNova" value="98,5" style="width:90px;text-align:center;font-size:22px;font-weight:bold;border-radius:12px;padding:8px"><button onclick="mudarFreq
