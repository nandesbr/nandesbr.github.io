import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
# troca a busca pra sempre procurar Bauru
t = t.replace("byname/'+encodeURIComponent(nome)", "byname/'+encodeURIComponent(nome+' Bauru')")
# links diretos certos de Bauru
t = t.replace("'97.7':'https://stream.zeno.fm/2r0r0t0v0a0uv'", "'97.7':'https://playerservices.streamtheworld.com/api/livestream-redirect/ENERGIA97_FM.mp3'")
t = t.replace("'98.5':'https://stream.zeno.fm/9q9q0t0v0a0uv'", "'98.5':'https://onlineradiobox.com/br/metropolitana-985/'")
p.write_text(t)
print('BAURU PRONTO')
