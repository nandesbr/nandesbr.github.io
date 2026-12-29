import pathlib, re
p = pathlib.Path('public/index.html')
t = p.read_text()
novo = """
async function buscarFreq(){
let p2=document.getElementById('playerRadio');
let f=freqAtual;
let lista={
'98.5':['Metropolitana','https://ice.fabricahost.com.br/metropolitana985sp'],
'100.9':['Jovem Pan','https://playerservices.streamtheworld.com/api/livestream-redirect/JOVEMPAN_FM.mp3'],
'96.1':['Band FM','https://playerservices.streamtheworld.com/api/livestream-redirect/BAND_FM.mp3'],
'106.3':['Mix FM','https://playerservices.streamtheworld.com/api/livestream-redirect/MIXFM_SP.mp3'],
'95.3':['Nativa','https://playerservices.streamtheworld.com/api/livestream-redirect/NATIVA_FM.mp3'],
'102.1':['Alpha FM','https://playerservices.streamtheworld.com/api/livestream-redirect/ALPHA_FM.mp3'],
'103.3':['CBN','https://playerservices.streamtheworld.com/api/livestream-redirect/CBN_SP.mp3'],
'89.1':['89 FM','https://playerservices.streamtheworld.com/api/livestream-redirect/89FM_SP.mp3'],
'91.7':['Nova Brasil','https://playerservices.streamtheworld.com/api/livestream-redirect/NOVABRASIL_FM.mp3'],
'97.7':['Energia 97','https://ice.fabricahost.com.br/energia97']
};
let chave=f.toFixed(1);
let achado=lista[chave];
if(!achado){
 // pega a mais proxima que tem link
 let ks=Object.keys(lista); let melhor=ks[0], md=999;
 ks.forEach(k=>{ let d=Math.abs(parseFloat(k)-f); if(d<md){md=d; melhor=k;} });
 chave=melhor; achado=lista[chave];
}
document.getElementById('tocandoRadio').innerText='Tocando: '+achado[0]+' '+chave;
p2.src=achado[1]; p2.volume=1; p2.muted=false;
try{ await p2.play(); }catch(e){ document.getElementById('tocandoRadio').innerText='Aperta o PLAY - '+achado[0]; }
}
"""
t=re.sub(r'async function buscarFreq\(\)\{.*?^}', novo.strip()+'\n', t, count=1, flags=re.S|re.M)
# se nao achou pelo regex, tenta pelo marcador antigo
if 'zera_radio' not in t and 'Metropolitana' not in novo:
    pass
p.write_text(t)
print('ZERADO')
