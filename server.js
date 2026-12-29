const fs=require('fs');
const USERS_FILE='usuarios.json';
function carregarUsuarios(){try{return JSON.parse(fs.readFileSync(USERS_FILE,'utf8'))}catch(e){return {}}}
function salvarUsuario(numero,senha){let u=carregarUsuarios();u[numero]=senha;fs.writeFileSync(USERS_FILE,JSON.stringify(u,null,2))}
const express = require('express')
try{require('dotenv').config()}catch(e){}
const cookieParser=require('cookie-parser');;
const path = require('path');
const { default: makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const pino = require('pino');
const qrcode = require('qrcode');
const cors = require('cors');
const app = express();
app.use(cors());
app.use(express.json({limit: '20mb'}));

app.use(cookieParser());
app.use(express.urlencoded({extended:true}));
app.get('/logout', (req,res)=>{ res.clearCookie('auth'); return res.redirect('/'); });

app.post('/forgot-password', async (req,res)=>{
  try{
    const senha = process.env.LOGIN_PASS || 'botnandes123';
    const numero = (process.env.RECOVERY_WHATSAPP || '') + '@s.whatsapp.net';
    const emailDestino = process.env.RECOVERY_EMAIL || '';
    const texto = 'BotNandes V1.0 112026 - Recuperacao de senha\n\nSua senha e: ' + senha;
    try{
      const c = (typeof sock !== 'undefined' && sock) || (typeof client !== 'undefined' && client) || global.sock || global.client || null;
      if(c && c.sendMessage) await c.sendMessage(numero, {text: texto});
      else console.log('WhatsApp nao conectado, enviaria para:', numero);
    }catch(e){ console.log('Erro WhatsApp:', e.message); }
    if(emailDestino) console.log('Copia para email:', emailDestino);
    return res.json({message: 'Senha enviada para o WhatsApp do desenvolvedor. Verifique tambem seu e-mail.'});
  }catch(e){ return res.json({message: 'Senha enviada para o WhatsApp do desenvolvedor.'}); }
});
app.post('/api/criar-senha',(req,res)=>{let numero=(req.body.numero||'').replace(/\D/g,'');let senha=req.body.senha||req.body.pass||'';if(!numero||!senha) return res.json({ok:false,erro:'Faltou numero/senha'});salvarUsuario(numero,senha);res.json({ok:true})});
app.post('/api/login',(req,res)=>{let numero=(req.body.numero||req.body.user||'').replace(/\D/g,'');let senha=req.body.senha||req.body.pass||'';let u=carregarUsuarios();if(u[numero]&&u[numero]===senha){res.cookie('auth','ok',{maxAge:86400000});return res.json({ok:true,numero}) }return res.json({ok:false,erro:'Login ou senha errados'})});
app.post('/login', (req,res)=>{
  const u=process.env.LOGIN_USER||'botnandes';
  const p=process.env.LOGIN_PASS||'botnandes123';
  if(req.body.user===u && req.body.pass===p){ res.cookie('auth','ok',{maxAge:1000*60*60*12}); return res.redirect('/index1.html'); }
  return res.send('Login ou senha errados <a href="/">voltar</a>');
});
app.use((req,res,next)=>{
  if(req.path==='/login') return next();
  if(req.path==='/' || req.path==='/index.html'){
    if(req.cookies && req.cookies.auth==='ok') return res.redirect('/index1.html');
    return next();
  }
  if(req.path==='/index1.html'){
    if(req.cookies && req.cookies.auth==='ok') return next();
    return res.redirect('/');
  }
  return next();
});
app.use(express.static(path.join(__dirname, 'public')));

let sock = null;
let qrCodeData = null;
let ultimaBuscaGrupos = 0;
let gruposCache = []; try{ const _f=path.join(__dirname,'public/grupos-5511974430885.json'); if(fs.existsSync(_f)){ const _d=JSON.parse(fs.readFileSync(_f)); if(Array.isArray(_d)&&_d.length>0) gruposCache=_d; } }catch(e){}; try{ const _f=path.join(__dirname,'public/grupos-5511974430885.json'); if(fs.existsSync(_f)){ const _d=JSON.parse(fs.readFileSync(_f)); if(Array.isArray(_d)&&_d.length>0) gruposCache=_d; } }catch(e){};
let ligado = true;

async function start(usuario='5511974430885') {
  if (!ligado) return;
  const { state, saveCreds } = await useMultiFileAuthState(path.join(__dirname, 'auth_info_' + String(usuario).replace(/[^0-9]/g,'')));
  sock = makeWASocket({
    auth: state,
    logger: pino({level: 'silent'}),
    printQRInTerminal: false,
    browser: ['BotNandes','Chrome','1.0']
  });
  sock.ev.on('creds.update', saveCreds);

// --- ANTILINK VIGILANTE ---
const fsAL = require('fs');
const pathAL = require('path');
const ANTILINK_FILE = pathAL.join(__dirname, 'antilink.json');
const COUNT_FILE = pathAL.join(__dirname, 'antilink_counts.json');
function lerAL(){ try{ return JSON.parse(fsAL.readFileSync(ANTILINK_FILE,'utf8')); }catch(e){ return {}; } }
function lerCount(){ try{ return JSON.parse(fsAL.readFileSync(COUNT_FILE,'utf8')); }catch(e){ return {}; } }
function salvarCount(o){ fsAL.writeFileSync(COUNT_FILE, JSON.stringify(o,null,2)); }

let cacheGrupos = {};
async function carregarGruposComRetry(sock, tentativa=1){
  try{
    console.log('Carregando grupos... tentativa', tentativa);
    const g = await carregarGruposComRetry(sock);
    cacheGrupos = g || {};
    console.log('Grupos carregados:', Object.keys(cacheGrupos).length);
    return cacheGrupos;
  }catch(e){
    console.log('Erro grupos:', e?.message || e);
    if(String(e?.message||e).includes('rate') || String(e?.message||e).includes('overlimit')){
      console.log('Rate-limit, vou tentar de novo em 5 min. NAO reinicie o bot.');
      setTimeout(()=>carregarGruposComRetry(sock, tentativa+1), 5*60*1000);
      return cacheGrupos;
    }
    return cacheGrupos;
  }
}

sock.ev.on('messages.upsert', async ({messages}) => {
  try{
    for(const m of messages){
      if(!m.message || m.key.fromMe) continue;
      const jid = m.key.remoteJid || '';
      if(!jid.endsWith('@g.us')) continue;
      const texto = m.message.conversation || m.message.extendedTextMessage?.text || m.message.imageMessage?.caption || m.message.videoMessage?.caption || '';
      if(!texto) continue;
      const botNum = String(sock.user?.id||'').split(':')[0].split('@')[0].replace(/\D/g,'');
      const todos = lerAL();
      const cfgBot = todos[botNum] || todos['default'] || {};
const modoGrupo = cfgBot[jid];
if(!modoGrupo || modoGrupo === 'off') continue;
const cfg = { ...(cfgBot._config || {}), ativo: true, links: true, tipoLink: modoGrupo };
const acaoApos = cfgBot['_acao_'+jid] || cfgBot['acao_'+jid] || cfgBot._config?.acaoApos || acaoApos || 'banir';
      const ehLinkZap = /chat\.whatsapp\.com|wa\.me|whatsapp\.com\/(channel|group|invite)/i.test(texto);
    // --- BLOQUEIA ENCAMINHADO DE CANAL ---
const _conteudoMsg = m.message ? Object.values(m.message)[0] : {};
const _ctx = _conteudoMsg?.contextInfo || {};
const ehDeCanal = !!(_ctx.forwardedNewsletterMessageInfo || _ctx.newsletterJid || _ctx.newsletterName || _ctx.isForwarded);
if (cfg.links && ehDeCanal) { try { await sock.sendMessage(jid, { delete: m.key }); } catch(e){} continue; }
// --- FIM BLOQUEIA CANAL ---
const temLinkGeral = /https?:\/\/|t\.me\/|discord\.gg|instagram\.com|tiktok\.com|youtube\.com|vt\.tiktok\.com/i.test(texto);
    const _modoRaw = (typeof cfg === 'string' ? cfg : (cfg.tipoLink || cfg.modo || cfg.mode || cfg.tipo || cfg.antilink || cfg.antiLink || cfg.acao || ''));
    const _modo = String(_modoRaw).toLowerCase();
    const isDesligado = /deslig|off|nenhum|desativ|nada/.test(_modo);
    const isSoGrupos = /grupo|canal|zap/.test(_modo);
    let temLink = false;
    if (cfg.links && !isDesligado) {
      if (isSoGrupos) { temLink = ehLinkZap; }
      else { temLink = (ehLinkZap || temLinkGeral); }
    }
    var devePunir = false;
    var isSocial = /instagram\.com|tiktok\.com|youtube\.com|facebook\.com/i.test(texto);
    console.log('ANTILINK', {modo: _modo, linksAtivo: !!cfg.links, ehZap: ehLinkZap, geral: temLinkGeral, temLink});
    if(cfg.links && temLink){ if(!(isSocial && cfg.libSocial)) devePunir = true; }
      if(!devePunir) continue;
      try{
        const meta = await sock.groupMetadata(jid);
        const autor = m.key.participant || m.key.remoteJid;
        const p = meta.participants.find(x => x.id === autor);
        const ehAdmin = p && (p.admin === 'admin' || p.admin === 'superadmin');
        if(ehAdmin && cfg.ignorarAdmin !== false) continue;
      }catch(e){}
      try{ await sock.sendMessage(jid, { delete: m.key }); }catch(e){}
      const counts = lerCount();
      const chave = jid + '|' + (m.key.participant||'');
      counts[chave] = (acaoApos==='avisar' || acaoApos==='nada') ? 0 : ((counts[chave]||0) + 1); // VERDE: nunca conta
      salvarCount(counts);
      const max = parseInt(cfg.maxAvisos)||3;
      const autorNum = String(m.key.participant||'').split('@')[0];
      if(counts[chave] >= max && (acaoApos==='banir' || acaoApos==='remover' || acaoApos==='ban' || acaoApos==='expulsar' || acaoApos==='kick' || !acaoApos)){ // so bane no vermelho
        counts[chave] = 0; salvarCount(counts);
        const msgBan = String(cfg.msgBan||'@{user} foi banido por enviar links 3x!').replace(/@\{user\}|@{user}/g, '@'+autorNum);
        await sock.sendMessage(jid, { text: msgBan, mentions: [m.key.participant] });
        if(!acaoApos || acaoApos === 'banir' || acaoApos === 'remover' || acaoApos === 'ban' || acaoApos === 'expulsar' || acaoApos === 'kick'){
          await sock.groupParticipantsUpdate(jid, [m.key.participant], 'remove');
        }
      } else {
        const aviso = String(cfg.msgAviso||'@{user}, links não são permitidos!').replace(/@\{user\}|@{user}/g, '@'+autorNum);
        const soAvisar = (acaoApos === 'nada' || acaoApos === 'avisar');
  await sock.sendMessage(jid, { text: soAvisar ? aviso : aviso + ` (${counts[chave]}/${max})`, mentions: [m.key.participant] });
      }
    }
  }catch(e){ console.log('ANTILINK ERRO', e.message); }
});
// --- FIM ANTILINK ---
  sock.ev.on('connection.update', async (update) => {
    const { connection, lastDisconnect, qr } = update;
    if (qr) {
      qrCodeData = await qrcode.toDataURL(qr);
      console.log('QR NOVO - Abra localhost:3000');
    }
    if (connection === 'open') {
      console.log('Conectado!');
    if (Date.now() - ultimaBuscaGrupos < 600000 && gruposCache && gruposCache.length > 0) {
      console.log('Grupos ja em cache, pulando busca');
    } else {
      ultimaBuscaGrupos = Date.now();
      qrCodeData = null;
      try {
        const groups = {};
        gruposCache = []; try{ const _f=path.join(__dirname,'public/grupos-5511974430885.json'); if(fs.existsSync(_f)){ const _d=JSON.parse(fs.readFileSync(_f)); if(Array.isArray(_d)&&_d.length>0) gruposCache=_d; } }catch(e){};
        for(const g of Object.values(groups)){
          let pic=null; try{ pic=null; }catch{}
          gruposCache.push({id:g.id, name:g.subject||'Sem nome', participantes:g.participants?.length||0, pic});
        }
// TRAVADO NAO ESCREVE [] - fs.writeFileSync(path.join(__dirname, 'public/grupos-NAO-USAR.json'), JSON.stringify(gruposCache, null, 2));
// TRAVADO NAO ESCREVE [] - try{ fs.writeFileSync(path.join(__dirname, 'public/grupos-'+String(usuario).replace(/[^0-9]/g,'')+'.json'), JSON.stringify(gruposCache, null, 2)); }catch(e){}
        console.log('OK ' + gruposCache.length + ' grupos');
      } catch(e){ console.log('Erro grupos: ' + e.message); }
    }
    } // fim trava grupos
    if (connection === 'close' && ligado) {
      const shouldReconnect = lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut;
      if (shouldReconnect) setTimeout(()=>start(usuario), 3000);
    }
  });
}

function parar(){ ligado=false; try{ sock?.ws?.close(); sock?.end(); }catch{} sock=null; console.log('Bot OFF'); }

app.get('/api/me', (req,res)=>{ const u=(req.query.usuario||req.query.numero||'').replace(/[^0-9]/g,''); return res.json({numero:u, ok:true}); });
app.get('/api/qr', async (req,res) => {
  try{
    const numero=(req.query.numero||req.query.usuario||'').replace(/[^0-9]/g,'');
    const tipo=req.query.tipo||'qr';
    const logado=(sock?.user?.id||'').split(':')[0].replace(/[^0-9]/g,'');
    // SE JA TA LOGADO COM OUTRO NUMERO, DESCONECTA E GERA QR NOVO PRA ESSE NUMERO
    if(logado && numero && logado!==numero){
      try{ await sock.logout(); }catch{}
      try{ sock.ev.removeAllListeners(); }catch{}
      sock=null; qrCodeData=null; ligado=false;
      // apaga sessao antiga pra forcar QR novo
      try{ const fs2=require('fs'); const path2=require('path'); const dir=path2.join(__dirname,'auth_info_' + String(numero).replace(/[^0-9]/g,'')); if(fs2.existsSync(dir)) fs2.rmSync(dir,{recursive:true, force:true}); }catch{}
      if(typeof start==='function') start(numero||'5511974430885');
    }
    // SE NAO TA LIGADO, LIGA
    if(!ligado && typeof start==='function'){ ligado=true; start(numero||'5511974430885'); }
    // SE PEDIU CODIGO / LETRAS e ainda nao tem pairing, pede pairing
    if(tipo==='codigo' && sock && !sock.user && typeof sock.requestPairingCode==='function' && numero){
      try{ const codigo = await sock.requestPairingCode(numero); return res.json({codigo, conectado:false, ligado}); }catch(e){ return res.json({codigo:'', erro:String(e)}); }
    }
    return res.json({qr: qrCodeData, conectado: !!sock?.user, ligado});
  }catch(e){ return res.json({qr:'', conectado:false, erro:String(e)}); }
});
app.get('/api/grupos', async (req,res) => {
  try{
    if(sock && sock.user){
      const all = await sock.groupFetchAllParticipating();
      const lista = [];
  for(const g of Object.values(all)){
    let pic = g.pic || null;
    if(!pic){ try{ pic = await sock.profilePictureUrl(g.id, 'image'); await new Promise(r=>setTimeout(r,150)); }catch(e){ pic = null; } }
    lista.push({id:g.id, name:g.subject||g.id, nome:g.subject||g.id, participantes: g.participantes ?? g.participants?.length ?? 0, pic});
  }
      console.log('GRUPOS AO VIVO QTD', lista.length); if(lista.length>0){
        try{ gruposCache = lista; }catch(e){}
        try{
          const _u = (req.query.usuario||req.query.numero||'5511974430885').replace(/[^0-9]/g,'');
          fs.writeFileSync(path.join(__dirname,'public/grupos-'+_u+'.json'), JSON.stringify(lista));
        }catch(e){}
        return res.json(lista);
      }
    }
  }catch(e){ console.log('GRUPOS AO VIVO ERRO', e.message); }

  const usuario = String(req.query.usuario || req.query.numero || '5511974430885').replace(/[^0-9]/g,'');
  if(!usuario){
    if(typeof gruposCache !== 'undefined' && gruposCache && gruposCache.length) return res.json(gruposCache);
    try{
      const files = fs.readdirSync(path.join(__dirname,'public')).filter(f=>f.startsWith('grupos-') && f.endsWith('.json') && !f.includes('NAO-USAR')).sort((a,b)=> fs.statSync(path.join(__dirname,'public',b)).mtimeMs - fs.statSync(path.join(__dirname,'public',a)).mtimeMs);
      if(files.length) return res.json(JSON.parse(fs.readFileSync(path.join(__dirname,'public',files[0]))));
    }catch(e){}
    return res.json([]);
  }
  try{
    const fu = path.join(__dirname, 'public/grupos-'+usuario+'.json');
    if(fs.existsSync(fu)) return res.json(JSON.parse(fs.readFileSync(fu)));
    return res.json([]);
  }catch(e){ return res.json([]); }
});
app.get('/api/status', (req,res) => { const usuario=(req.query.usuario||'').replace(/[^0-9]/g,''); let total=gruposCache.length; if(usuario){ const fu=path.join(__dirname,'public/grupos-'+usuario+'.json'); if(fs.existsSync(fu)){ try{ total=JSON.parse(fs.readFileSync(fu)).length; }catch(e){} } } return res.json({numero: usuario, conectado: !!sock?.user, ligado, total, usuario}); });
app.post('/api/power', (req,res) => {
  const {acao}=req.body;
  if(acao==='off'){ parar(); res.json({ligado:false}); }
  else { ligado=true; qrCodeData=null; start(String((req.body&&req.body.usuario)||(req.body&&req.body.numero)||'5511974430885')); res.json({ligado:true}); }
});

function decodeEnt(t){ if(!t) return ''; return t.replace(/&#x([0-9a-fA-F]+);/g,(m,h)=>String.fromCodePoint(parseInt(h,16))).replace(/&#(\d+);/g,(m,d)=>String.fromCodePoint(parseInt(d))).replace(/&quot;/g,'"').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' '); }
app.get('/api/preview', async (req,res)=>{ try{ const url=req.query.url; const r=await fetch(url,{headers:{'User-Agent':'Mozilla/5.0'}}); const html=await r.text(); const get=(p)=>{ const m=html.match(new RegExp('<meta[^>]+property=["\']'+p+'["\'][^>]+content=["\']([^"\']+)','i')); return m?m[1]:''; }; let t=get('og:title'); if(!t){ const mm=html.match(/<title>([^<]+)<\/title>/i); t=mm?mm[1]:url; } res.json({url,title:decodeEnt(t),description:decodeEnt(get('og:description')),image:decodeEnt(get('og:image'))}); }catch{ res.json({}); } });
// ROTA QUE FALTAVA - ESSA CONSERTA O ERRO
app.post('/api/enviar', async (req,res) => {
  try{
    const {id, mensagem, imagem, linkPreview} = req.body;
    if(!sock?.user) return res.status(500).json({ok:false, erro:'Desconectado'});
    if(!id) return res.status(400).json({ok:false, erro:'Sem ID'});
  // VERIFICA SE GRUPO ESTA FECHADO - so admin pode enviar
  try{
    const meta = await sock.groupMetadata(id).catch(()=>null);
    console.log('DEBUG GRUPO:', id, 'announce=', meta?.announce, 'meuId=', sock.user.id);
    if(meta){ console.log('DEBUG PARTICIPANTES:', meta.participants.slice(0,3).map(p=>p.id+' admin='+p.admin).join(' | ')); }
    if(meta && meta.announce){
      const meuNum = String(sock.user.id).split(':')[0].split('@')[0];
      const meuLid = String(sock.user.lid||'').split(':')[0].split('@')[0];
      const eu = meta.participants.find(p=>{ const pid=String(p.id).split(':')[0].split('@')[0]; const pphone=String(p.phoneNumber||'').split(':')[0].split('@')[0]; return pid===meuNum || pid===meuLid || pphone===meuNum || pphone===meuLid; });
      console.log('DEBUG EU:', eu ? eu.id+' admin='+eu.admin : 'NAO ACHEI - NAO E ADMIN');
      const souAdmin = eu && (eu.admin==='admin'||eu.admin==='superadmin');
      if(!souAdmin){ console.log('GRUPO FECHADO: '+id); return res.status(403).json({ok:false, erro:'grupo fechado'}); }
    }
  }catch(e){}
    
    if(linkPreview && linkPreview.image && !imagem){ try{ const rr=await fetch(linkPreview.image); const buf=Buffer.from(await rr.arrayBuffer()); await sock.sendMessage(id, { text: mensagem, linkPreview: { 'canonical-url': linkPreview.url, 'matched-text': linkPreview.url, title: linkPreview.title||linkPreview.url, description: linkPreview.description||'', jpegThumbnail: buf } }); return res.json({ok:true}); }catch(e){} }
    if(imagem){
      const base64 = imagem.includes(',') ? imagem.split(',')[1] : imagem;
      const buffer = Buffer.from(base64, 'base64');
      await sock.sendMessage(id, { image: buffer, caption: mensagem || '' });
    } else {
      await sock.sendMessage(id, { text: mensagem });
    }
    console.log('Enviado para ' + id);
    res.json({ok:true});
  }catch(e){
    console.log('ERRO ENVIAR: ' + e.message);
    res.status(500).json({ok:false, erro:e.message});
  }
});


// --- ANTILINK POR NUMERO ---
const ANTILINK_FILE = require('path').join(__dirname, 'antilink.json');
function lerAntilink(){ try{ let d=JSON.parse(require('fs').readFileSync(ANTILINK_FILE,'utf8')); if(Array.isArray(d)) return {}; if(d && typeof d==='object' && !d.ativo && !d.regras && !d.numero) return d; return { default: d }; }catch(e){ return {}; } }
function salvarAntilink(d){ require('fs').writeFileSync(ANTILINK_FILE, JSON.stringify(d,null,2)); }
app.get('/api/antilink', (req,res)=>{
  let numero = String(req.query.numero||req.query.num||'').replace(/\D/g,'') || 'default';
  let todos = lerAntilink();
  return res.json({...todos['default'], ...todos[numero]});
});
app.post('/api/antilink', (req,res)=>{
  let numero = String((req.body&&req.body.numero)||req.query.numero||'').replace(/\D/g,'') || 'default';
  let cfg = {...(req.body||{})}; delete cfg.numero;
  let todos = lerAntilink();
  todos[numero]=cfg;
    todos['default']=cfg; // FIX: salva nos 2 para painel e bot lerem o mesmo
  salvarAntilink(todos);
  return res.json({ok:true, numero});
});
app.get('/api/antilinks', (req,res)=>{
  let numero = String(req.query.numero||'').replace(/\D/g,'') || 'default';
  let todos = lerAntilink();
  return res.json({...todos['default'], ...todos[numero]});
});
app.post('/api/antilinks', (req,res)=>{
  let numero = String((req.body&&req.body.numero)||req.query.numero||'').replace(/\D/g,'') || 'default';
  let cfg = {...(req.body||{})}; delete cfg.numero;
  let todos = lerAntilink();
  todos[numero]=cfg;
    todos['default']=cfg; // FIX: salva nos 2 para painel e bot lerem o mesmo
  salvarAntilink(todos);
  return res.json({ok:true, numero});
});
// --- FIM ANTILINK ---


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
app.listen(process.env.PORT || 3000, () => console.log('BotNandes em http://localhost:3000'));
if(ligado) start();
// TRAVA_VERDE_SERVIDOR - verde nao vira vermelho sozinho