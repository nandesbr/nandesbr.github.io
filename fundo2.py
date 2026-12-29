import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
# tira o fundo antigo
t = re.sub(r'<style>body\{min-height.*?fundoAnimado.*?</style>', '', t, flags=re.S)
t = re.sub(r'<style>.*?fundoAnimado.*?</style>', '', t, flags=re.S)
css = """<style>
body{
 min-height:100vh;
 background:#05010f;
 background-image:
  radial-gradient(600px 400px at 15% 10%, rgba(255,0,85,.55), transparent 60%),
  radial-gradient(700px 500px at 85% 20%, rgba(122,0,255,.6), transparent 60%),
  radial-gradient(500px 400px at 50% 100%, rgba(0,200,255,.35), transparent 60%),
  url('https://images.unsplash.com/photo-1548191194-b3d4b5c1d3b8?w=900&q=80');
 background-size:cover;
 background-position:center;
 background-attachment:fixed;
}
</style>"""
if 'radial-gradient(600px' not in t:
    t = t.replace('</head>', css + '</head>')
    p.write_text(t)
    print('FUNDO NOVO COLOCADO')
else:
    print('JA ESTA COM O NOVO')
