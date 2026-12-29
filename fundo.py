import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
css = "<style>body{min-height:100vh;background:linear-gradient(135deg,#0f0c29,#302b63,#24243e,#ff0055,#7a00ff);background-size:300% 300%;animation:fundoAnimado 12s ease infinite;background-attachment:fixed;} @keyframes fundoAnimado{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}</style>"
if 'fundoAnimado' not in t:
    t = t.replace('</head>', css + '</head>')
    p.write_text(t)
    print('COLOQUEI O FUNDO')
else:
    print('JA TEM FUNDO')
