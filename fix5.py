import pathlib
p = pathlib.Path("mural/index.html")
t = p.read_text()
t = t.replace("MURAL Nandes", "MURAL @AVAGASSP")
t = t.replace("Mural Nandes", "MURAL @AVAGASSP")
p.write_text(t)
print("salvo h1")
