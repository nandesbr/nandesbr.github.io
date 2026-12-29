import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
# apaga o bloco da diversao
t = re.sub(r'<div style="width:92%;max-width:430px;margin:10px auto;padding:14px;background:#111.*?Volta amanhã.*?</div>\s*<script>.*?clicarJogo.*?</script>', '', t, flags=re.S)
# garante que nao ficou resto
t = t.replace('DIVERSAO DO DIA','')
t = t.replace('MINHA SORTE DE HOJE','')
# coloca borda bonita no login se ainda nao tem
css = "<style>form{border:2px solid #ff0055 !important;border-radius:20px !important;padding:16px !important;background:rgba(0,0,0,.55) !important;box-shadow:0 0 25px rgba(255,0,85,.4) !important;}</style>"
if 'box-shadow:0 0 25px' not in t:
    t = t.replace('</head>', css + '</head>')
    p.write_text(t)
    print('APAGUEI E DEIXEI A BORDA')
else:
    p.write_text(t)
    print('APAGUEI')
