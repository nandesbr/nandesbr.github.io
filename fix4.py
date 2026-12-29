import pathlib
p = pathlib.Path("app.js")
t = p.read_text()
print("antes tem Mural Nandes?", "Mural Nandes" in t)
t = t.replace("Mural Nandes", "MURAL @AVAGASSP")
t = t.replace("📌 Mural", "📌 MURAL")
p.write_text(t)
print("salvo MURAL @AVAGASSP no app.js")d