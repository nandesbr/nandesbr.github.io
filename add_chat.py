t=open('server.js').read()
if '/api/chat' in t:
    print("JA TEM CHAT")
else:
    chat = """
// --- CHATNANDES COMPARTILHADO ---
let mensagensChat = [];
app.get('/api/chat', (req,res)=>res.json(mensagensChat));
app.post('/api/chat', (req,res)=>{
  const m = req.body;
  if(!m.nome || !m.texto) return res.json({ok:false});
  m.id = Date.now()+Math.random();
  mensagensChat.push(m);
  if(mensagensChat.length>200) mensagensChat = mensagensChat.slice(-200);
  res.json({ok:true});
});
app.delete('/api/chat/:id', (req,res)=>{
  mensagensChat = mensagensChat.filter(x=>String(x.id)!==req.params.id);
  res.json({ok:true});
});
app.delete('/api/chat', (req,res)=>{ mensagensChat=[]; res.json({ok:true}); });
// --- FIM CHAT ---
"""
    # coloca antes do app.listen
    t=t.replace("app.listen", chat + "\napp.listen")
    open('server.js','w').write(t)
    print("CHAT ADICIONADO SEM APAGAR NADA")
