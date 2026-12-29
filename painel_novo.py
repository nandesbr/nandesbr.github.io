import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
if 'radioTopoNovo' not in t:
    novo = """
<style>
#radioTopoNovo{background:linear-gradient(135deg,#ff0080,#7b00ff,#00e5ff);padding:3px;border-radius:22px;margin:10px;animation:flashBorda 1s infinite;box-shadow:0 0 25px #ff0080}
@keyframes flashBorda{0%{box-shadow:0 0 10px #ff0080}50%{box-shadow:0 0 30px #00e5ff}100%{box-shadow:0 0 10px #ff0080}}
#radioTopoNovo .dentro{background:rgba(0,0,0,.85);border-radius:19px;padding:14px;text-align:center;color:#fff}
#radioTopoNovo .freq{font-size:42px;font-weight:900;letter-spacing:1px}
#radioTopoNovo .nome{color:#00ffcc;font-weight:bold;margin:2px}
#radioTopoNovo .eq{display:flex;gap:4px;justify-content:center;height:26
