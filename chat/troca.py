t=open('chat.html').read()
t=t.replace('<h1>ChatNandes</h1>', '<h1 class="logo-flash">ChatNandes</h1>')
css='.logo-flash{font-size:42px;font-weight:900;background:linear-gradient(90deg,#ff2d95,#7b2dff,#00d4ff,#00ff88,#ffea00,#ff2d95);background-size:300% 100%;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:flash 2s linear infinite}@keyframes flash{0%{background-position:0% 50%}100%{background-position:300% 50%}}'
t=t.replace('</style>', css + '</style>')
open('chat.html','w').write(t)
print("OK TROCOU")
