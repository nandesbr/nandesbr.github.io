import pathlib
p = pathlib.Path("mural/index.html")
t = p.read_text()
t = t.replace("Mural @AVAGASSP", "MURAL @AVAGASSP")
t = t.replace("📌 Mural", "📌 MURAL")
p.write_text(t)
print("salvo MURAL @AVAGASSP")