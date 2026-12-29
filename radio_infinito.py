import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
inicio = t.find('async function buscarFreq')
fim = t.find('mostrarFreq();', inicio)
nova = open('nova.txt').read() if False else ""
print('cola de novo')
