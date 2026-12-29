import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
# tira a div dos botoes
t = re.sub(r'<div id="todasRadios".*?</script>', '', t, flags=re.S)
t = re.sub(r'<div id="todasRadios".*?</div>', '', t, flags=re.S)
# tira o botao tentar outra fonte tambem
t = t.replace('<br><button onclick="buscarFreq()" style="margin-top:6px;padding:6px 12px;border:none;border-radius:8px">Tentar outra fonte</button>', '')
p.write_text(t)
print('BOTOES TIRADOS')
