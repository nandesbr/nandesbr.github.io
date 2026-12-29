linhas=open('server.js').read().splitlines()
codigo='''
let postsMural=[];
app.get('/api/mural',(req,res)=>res.json(postsMural));
app.post('/api/mural',(req,res)=>{
  const m=req.body||{};
  if(!m.texto) return res.json({ok:false});
  m.id=Date.now()+Math.random();
  m.likes=m.likes||0;
  m.comentarios=m.comentarios||[];
  m.data=m.data||new Date().toISOString();
  postsMural.unshift(m);
  res.json({ok:true});
});
app.post('/api/mural/:id/like',(req,res)=>{
  const p=postsMural.find(x=>String(x.id)===String(req.params.id));
  if(p) p.likes=(p.likes||0)+1;
  res.json({ok:true});
});
'''.splitlines()
novo=[]
for l in linhas:
    if 'app.listen(3000' in l:
        novo.extend(codigo)
    novo.append(l)
open('server.js','w').write('\n'.join(novo))
print('colado')
