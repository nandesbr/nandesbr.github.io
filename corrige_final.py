import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
# links certos com reserva
t = t.replace("https://onlineradiobox.com/br/metropolitana-985/", "https://ice.fabricahost.com.br/metropolitana985sp")
# se ainda tiver o link velho da 97.7, troca
t = t.replace("https://playerservices.streamtheworld.com/api/livestream-redirect/ENERGIA97_FM.mp3", "https://stream.zeno.fm/2r0r0t0v0a0uv")
p.write_text(t)
print('CORRIGIDO')
