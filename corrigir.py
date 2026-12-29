import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
css = """<style>
body{display:flex !important;flex-direction:column !important;align-items:center !important;justify-content:flex-start !important;gap:0 !important}
body > div{width:92% !important;max-width:430px !important;margin:10px auto !important;flex:none !important}
</style>"""
if 'flex-direction:column' not in t:
    t = t.replace('</head>', css + '</head>')
    p.write_text(t)
    print('CORRIGIDO - AGORA FICA EM CIMA')
else:
    print('JA ESTAVA CORRIGIDO')
