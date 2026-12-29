import pathlib
p = pathlib.Path('public/index.html')
t = p.read_text()
old = "async function buscarFreq(){"
novo = """async function buscarFreq(){
try{
let inputs=document.querySelectorAll('input');
for(let i of inputs){ let v=(i.value||'').replace(',','.'); if(v && !isNaN(parseFloat(v)) && parseFloat(v)>80 && parseFloat(v)<110){ freqAtual=parseFloat(v); } }
let topo=document.querySelector('h1,h2');
}catch(e){}
"""
if old in t and 'fix_sync' not in t:
    t = t.replace(old, novo + "//fix_sync\n")
    p.write_text(t)
    print('SINCRONIZADO')
else:
    print('JA TEM OU NAO ACHEI')
