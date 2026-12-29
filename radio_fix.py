import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()

# 1. Deixa a radio com METADE do comprimento
t = t.replace('width:92%;max-width:430px;margin:10px auto;padding:12px;background:linear-gradient(135deg,#ff0055,#7a00ff)', 'width:46%;max-width:215px;margin:10px auto;padding:10px;background:linear-gradient(135deg,#ff0055,#7a00ff)')
# tira a regra que forçava 92% em tudo
t = t.replace('body > div{width:92% !important;max-width:430px !important;', 'body > div{width:92% !important;max-width:430px !important;')
# força a radio a ser metade mesmo com a regra geral
if 'blocoRadio' not in t:
    t = t.replace('<div style="width:46%', '<div id="blocoRadio" style="width:46%')
    css = "<style>#blocoRadio{width:46% !important;max-width:215px !important;padding:10px !important} #blocoRadio input{width:70px !important;font-size:15px !important} #blocoRadio button{font-size:14px !important}</style>"
    t = t.replace('</head>', css + '</head>')

# 2. Troca a função de buscar por uma que toca de verdade
nova = """
async function buscarFreq(){
let lista=document.getElementById('listaRadio');lista.innerHTML='Buscando...';
let fixas=[
 {name:'89.1 RADIO ROCK - 89.1', url:'https://playerservices.streamtheworld.com/api/livestream-redirect/89FM_SP.mp3'},
 {name:'JOVEM PAN FM - 100.9', url:'https://playerservices.streamtheworld.com/api/livestream-redirect/JOVEMPAN_FM.mp3'},
 {name:'BAND FM - 96.1', url:'https://playerservices.streamtheworld.com/api/livestream-redirect/BAND_FM.mp3'},
 {name:'ANTENA 1 - 94.7', url:'https://antena
