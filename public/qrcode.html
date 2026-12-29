<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>BotNandes QR</title><style>body{background:#0b141a;color:#fff;font-family:system-ui;padding:16px;display:flex;justify-content:center}.c{background:#111b21;border-radius:16px;max-width:420px;width:100%;padding:22px;text-align:center}input{width:100%;padding:14px;border-radius:12px;border:1px solid #2a3942;background:#202c33;color:#fff;margin-top:6px;text-align:center;font-size:16px}button{width:100%;padding:14px;border-radius:12px;border:0;background:#ff2d55;color:#fff;font-weight:800;margin-top:12px}.tab{display:flex;gap:8px;margin-top:12px}.tab button{background:#202c33}.tab button.on{background:#ff2d55}#qrBox{background:#fff;border-radius:12px;min-height:220px;display:flex;align-items:center;justify-content:center;color:#333;margin-top:12px;padding:10px;overflow:hidden}#qrBox img{max-width:100%}#codigo{font-size:32px;letter-spacing:6px;font-weight:900;color:#000;background:#fff;padding:14px;border-radius:12px;margin-top:12px;display:none}#status{font-size:13px;color:#ffb020;margin-top:10px;min-height:18px}.ok{color:#25d366!important}.btn2{background:transparent!important;border:1px solid #2a3942!important;color:#8696a0!important}</style></head><body><div class="c"><h2 style="color:#ff2d55">BotNandes QR</h2><p style="color:#25d366;font-size:13px">Escaneie agora - vale 60 segundos</p><label style="text-align:left;display:block">Seu numero com DDD:</label><input id="numero" placeholder="Ex: 5511999999999" inputmode="numeric"><div class="tab"><button id="btnQR" class="on" onclick="modo('qr')">QR CODE</button><button id="btnCod" onclick="modo('codigo')">CODIGO / LETRAS</button></div><div id="qrBox">Clique em Gerar QR CODE</div><div id="codigo"></div><div id="status">Digite seu numero e gere o codigo</div><button onclick="gerar()">Gerar QR CODE</button><button id=btnParar onclick=pararBusca() style=display:none;background:#666;color:#fff;padding:12px;width:100%;margin-top:10px;border:none;border-radius:8px>PARAR / CANCELAR</button><button class="btn2" onclick="usarCodigo()">Quer usar CODE? Clique aqui</button><button class="btn2" onclick="location.href='index.html'">Voltar Broadcast</button></div><script>
let tipo='qr', timer=null, tentativas=0;
let p=new URLSearchParams(location.search);
if(p.get('novo')==='1'||p.get('limpar')==='1'){['bot_numero','bot_logado','bot_qr_conectado','bot_carregar_grupos','bot_auto_grupos_numero','bot_senha_hash'].forEach(k=>localStorage.removeItem(k));}
let salvo=localStorage.getItem('bot_numero'); if(salvo) document.getElementById('numero').value=salvo;
function modo(t){tipo=t;document.getElementById('btnQR').className=t==='qr'?'on':'';document.getElementById('btnCod').className=t==='codigo'?'on':'';document.getElementById('qrBox').style.display=t==='qr'?'flex':'none';document.getElementById('codigo').style.display=t==='codigo'?'block':'none';}
function setStatus(t,ok){let s=document.getElementById('status');s.innerText=t;s.className=ok?'ok':'';}
async function gerar(){
  let num=document.getElementById('numero').value.replace(/\D/g,'');
  if(num.length<12){alert('Digite o numero com DDD, ex: 5511999999999');return;}
  localStorage.setItem('bot_numero',num);
  tentativas=0; setStatus('Gerando... aguarde');
  try{
    let r=await fetch('/api/qr?numero='+num+'&tipo='+tipo); let d=await r.json();
    if(tipo==='qr'){
      if(d.qr){document.getElementById('qrBox').innerHTML='<img src="'+d.qr+'">'; setStatus('Escaneie agora - esperando conectar...');}
      else{setStatus('Erro ao gerar QR, tentando de novo...');}
    } else {
      if(d.codigo){document.getElementById('codigo').innerText=d.codigo; setStatus('Digite esse codigo no WhatsApp: Aparelhos conectados > Conectar com numero');}
      else{setStatus('Erro ao gerar codigo, tentando de novo...');}
    }
    if(timer) clearInterval(timer);
    timer=setInterval(verificar,3000);
  }catch(e){setStatus('Sem conexao com servidor, tentando de novo...');}
}
async function verificar(){
  let num=document.getElementById('numero').value.replace(/\D/g,'');
  try{
    let r=await fetch('/api/status?numero='+encodeURIComponent(num)); let d=await r.json();
    // So vai pra senha se o servidor confirmar que ESSE numero conectou agora
    if(d.conectado && (!d.numero || d.numero===num || d.numero.includes(num.slice(-8)))){
      clearInterval(timer); setStatus('✅ Conectado! Indo pra criar senha...',true);
      localStorage.setItem('bot_numero',num); localStorage.setItem('bot_qr_conectado','1');
      setTimeout(()=>{location.href='indexsenha.html?numero='+encodeURIComponent(num)+'&conectado=1';},800); return;
    }
    tentativas++;
    if(tentativas>20){ // 60 segundos
      clearInterval(timer); setStatus('QR expirou (60s). Gere um novo QR / codigo.'); document.getElementById('qrBox').innerHTML='QR expirou - clique em Gerar de novo';
    } else {
      setStatus('Esperando voce escanear... ('+tentativas*3+'s) - nao saia dessa tela');
    }
  }catch(e){}
}
function usarCodigo(){modo('codigo'); gerar();}
</script><script>function pararBusca(){location.reload()} document.querySelector("button[onclick*=gerar]").addEventListener("click",()=>{document.getElementById("btnParar").style.display="block"})</script></body></html>
