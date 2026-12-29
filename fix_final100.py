f=open('public/index.html','r',encoding='utf-8',errors='ignore')
i=f.read(); f.close()
orig=i
if 'id="placarFinal"' not in i:
    i=i.replace('<div id="lista"', '<div id="placarFinal" style="display:none;background:#111;border:1px solid #E91E63;border-radius:12px;padding:10px 14px;margin:10px 0;font-weight:700">✅ Último envio: <span id="placarFinalTxt"></span></div><div id="lista"',1)
if '👑 ADM' not in i:
    i=i.replace('members', "members ${g.isAdmin?' 👑 ADM':''} ${g.isChannel?' 📢 CANAL':''}",1)
if 'autoScrollFinal' not in i:
    i=i.replace('async function enviar()', 'async function enviar(){ window.autoScrollFinal=true;',1)
    if 'scrollIntoView' not in i:
        i=i.replace("document.getElementById('progresso')", "try{let _els=document.querySelectorAll('#lista > div'); let _cur=_els[Math.min(enviados, _els.length-1)]; if(_cur && window.autoScrollFinal) _cur.scrollIntoView({behavior:'smooth',block:'center'});}catch(e){} document.getElementById('progresso')",1)
    i=i.replace("window.autoScrollFinal=true;", "window.autoScrollFinal=true; let _checkFim = setInterval(()=>{ try{ let _txt = document.getElementById('progresso')?.innerText || ''; if(_txt.includes('108') || (typeof total!=='undefined' && (enviados+erros)>=total && total>0)){ clearInterval(_checkFim); window.autoScrollFinal=false; setTimeout(()=>{ window.scrollTo({top:0,behavior:'smooth'}); document.querySelectorAll('#lista input[type=checkbox]:checked').forEach(c=>c.checked=false); try{ if(typeof selecionados!=='undefined') selecionados.clear(); }catch(e){} let pf=document.getElementById('placarFinal'); if(pf){ pf.style.display='block'; document.getElementById('placarFinalTxt').innerText = (typeof enviados!=='undefined'?enviados:0)+' enviados • '+(typeof erros!=='undefined'?erros:0)+' erros de '+(typeof total!=='undefined'?total:0); } },800); } }catch(e){} },1000);",1)
if i!=orig:
    open('public/index.html','w',encoding='utf-8').write(i)
    print('index.html ATUALIZADO - só acrescentou')
else:
    print('já estava atualizado, nada mexido')
f=open('server.js','r',encoding='utf-8',errors='ignore'); s=f.read(); f.close()
if 'isAdmin' not in s:
    s=s.replace('name:c.name', "name:c.name,isAdmin:(()=>{try{const me=(c.participants||[]).find(p=>p.id && p.id._serialized===(client.info&&client.info.wid&&client.info.wid._serialized)); return !!(me&&(me.isAdmin||me.isSuperAdmin));}catch(e){return false;}})(),isChannel:!!(c.isChannel||c.isNewsletter)")
    open('server.js','w',encoding='utf-8').write(s)
    print('server.js ATUALIZADO - só acrescentou isAdmin')
else:
    print('server já tinha isAdmin, nada mexido')
