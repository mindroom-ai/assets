"""One opening screen per direction, 1440 x 900, with the site's real words. python3 pages/build.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def mark(frame,roof,outer,inner,foot,top,left,right,size=30,lines=None):
    """The logo's M, flat, in the colours of a direction."""
    L=[('189,233 311,157 493,273 376,350',roof),('189,238 288,300 288,638 189,575',outer),('288,300 376,355 358,366 358,546 405,576 288,638',inner),('189,604 287.5,660 287.5,785 189,729',foot),('287.5,660 405,583 405,709 287.5,785',inner)]
    st=f' stroke="{lines}" stroke-width="13" stroke-linejoin="round"' if lines else ''
    side=''.join(f'<polygon points="{p}" fill="{c}"{st}/>' for p,c in L)
    return f'''<svg width="{size}" height="{size}" viewBox="152 112 720 720" aria-hidden="true"><path d="M168.5 222.5 311.5 134.5 512 264.5 712.5 134.5 855.5 222.5V741.5L735.5 809.5 599.5 719.5V589.5L512 643.5 424.5 589.5V719.5L288.5 809.5 168.5 741.5Z" fill="{frame}"/>{side}<g transform="matrix(-1 0 0 1 1024 0)">{side}</g><path d="M358 361 512 265 666 361V546L512 643 358 546Z" fill="{frame}"/><path d="M394 362 512 292 630 362 512 434Z" fill="{top}"/><path d="M381 398 494 467V602L381 533Z" fill="{left}"/><path d="M643 398 530 467V602L643 533Z" fill="{right}"/></svg>'''
LOGO='<img src="../pictures/logo.png" width="34" height="34" alt="">'
H1='AI agents that know you and your work, in a chat app anyone can use.'
SUB="A personal agent for your calendar, notes, trips, and homelab, and shared agents for your team's email, documents, and code. Pick a local model for your private life or a frontier model for hard problems."
NEED='Needs uv and a model: an API key, a subscription login, or a local model.'
FACTS=['Open source, Apache 2.0','Any model, local or cloud','Self-host the whole stack']
def header(logo,extra=''): return f'<header><a class="brand">{logo}<span>MindRoom</span></a><nav><a>Why MindRoom</a><a>Self-host</a><a>Showcase</a><a>Docs</a><a>GitHub</a></nav><a class="in">Sign in</a><a class="chat">Open Chat</a><a class="go">Get started</a>{extra}</header>'
CMD='<div class="cmd"><code><b>$</b> uvx mindroom run</code><i>Copy</i></div>'
BTN='<div class="btns"><a class="main">Get started</a><a>View on GitHub</a><a>Watch the film</a></div>'
BASE='''*{box-sizing:border-box;margin:0;padding:0}html,body{width:1440px;height:900px;overflow:hidden}body{position:relative;-webkit-font-smoothing:antialiased;font-feature-settings:"kern","liga"}
header{position:absolute;z-index:5;left:72px;right:72px;top:26px;height:44px;display:flex;align-items:center;font-size:14px;font-weight:500}.brand{display:flex;gap:11px;align-items:center;font-size:19px;font-weight:700;margin-right:auto;letter-spacing:-.02em}nav{display:flex;gap:26px;margin-right:30px}.in{margin-right:18px}.chat,.go{height:38px;display:flex;align-items:center;padding:0 16px}.chat{margin-right:8px}
h1,.sub,.cmd,.need,.btns,.facts,.pic,.cap{position:absolute}h1{text-wrap:balance}.cmd{display:flex;align-items:center;justify-content:space-between}.cmd i{font-style:normal}.btns{display:flex;gap:10px}.btns a{height:46px;padding:0 20px;display:flex;align-items:center;font-size:15px;font-weight:600;white-space:nowrap}.facts{display:flex;gap:28px;font-size:13.5px}.pic{display:block}code{font-family:"JetBrains Mono"}'''
FONTS='https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,200..800&amp;family=Hanken+Grotesk:wght@100..900&amp;family=JetBrains+Mono:wght@100..800&amp;family=Jost:wght@100..900&amp;family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800&amp;family=Bodoni+Moda:opsz,wght@6..96,400..900&amp;family=Archivo:wdth,wght@62..125,100..900&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;family=IBM+Plex+Sans:wght@400;500;600;700&amp;family=Pixelify+Sans:wght@400..700&amp;family=Instrument+Sans:wdth,wght@75..100,400..700&amp;family=Geist+Mono:wght@100..900&amp;family=Literata:opsz,wght@7..72,200..900&amp;family=Fraunces:opsz,wght,SOFT,WONK@9..144,100..900,0..100,0..1&amp;display=block'
P={}
def page(name,css,body): P[name]=f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{name}</title><link rel="stylesheet" href="{FONTS}"><style>{BASE}\n{css}</style><body>{body}</body></html>'
facts=lambda:'<div class="facts">'+''.join(f'<span>{f}</span>' for f in FACTS)+'</div>'

# 5 the name, taken literally
def num(n,x,y): return f'<b class="n" style="left:{x}px;top:{y}px">{n}</b>'
LEG=[('Sees','your images and documents'),('Speaks','in chat and on calls'),('Listens','to voice messages'),('Remembers','what matters to you'),('Works','with 100+ tools'),('Keeps time','with schedules, also at night')]
page('05-mind','''body{background:#f5dab3 url(../pictures/mind.jpg) 0 0/1440px 900px;color:#2b211c;font-family:"Jost"}
header{font-size:15.5px;font-weight:400}.brand{font-size:21px;font-weight:700;margin-right:34px}header nav{gap:20px}header nav a:last-child,header .in,header .chat{display:none}.go{background:#b03a28;color:#fff3df;border-radius:3px;margin-left:0;display:none}
h1{left:72px;top:132px;width:520px;font-size:57px;line-height:.99;font-weight:700;letter-spacing:-.028em;color:#1d3f47}
.sub{left:72px;top:386px;width:396px;font-size:17px;line-height:1.42;font-weight:400}
.cmd{left:72px;top:556px;width:346px;height:50px;padding:0 16px;background:#1d3f47;color:#fbe9cb;border-radius:3px;font-size:15.5px}.cmd b{color:#f0b34a;font-weight:500}.cmd i{font-size:13px;opacity:.75}
.btns{left:72px;top:620px}.btns a{border-radius:3px;border:1.5px solid #1d3f47;color:#1d3f47;font-size:16px;font-weight:500;padding:0 17px}.btns .main{background:#b03a28;border-color:#b03a28;color:#fff3df}.btns a:nth-child(3){display:none}
.leg{position:absolute;left:72px;top:716px;width:420px;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:9px 20px;font-size:14px;line-height:1.24}.leg li{display:grid;grid-template-columns:21px 1fr;gap:9px;align-items:start}.leg b{font-weight:600}
.n{width:21px;height:21px;border-radius:50%;background:#1d3f47;color:#fbe9cb;font:600 12px/21px "Jost";text-align:center;display:block}.at .n{position:absolute;transform:translate(-50%,-50%);background:#fbe9cb;color:#1d3f47;box-shadow:0 0 0 1.5px #1d3f47}
''',header(mark('#1d3f47','#8fb9b3','#3d6f74','#d99a4a','#3d6f74','#ffd98a','#f3b54e','#e09a36',34))+f'<h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}<ol class="leg">'+''.join(f'<li><span class="n">{i}</span><span><b>{a}</b><br>{b}</span></li>' for i,(a,b) in enumerate(LEG,1))+'</ol><div class="at">'+num(1,664,340)+num(2,628,612)+num(3,1402,556)+num(4,1032,300)+num(5,852,702)+num(6,858,268)+'</div>')

# 1 cross-section, by day and as a blueprint
def label(x,y,w,t,line,al='left'): return f'<span class="l" style="left:{x}px;top:{y}px;width:{w}px;text-align:{al}">{t}</span>',line
KEY='<svg width="17" height="17" viewBox="0 0 17 17" style="position:absolute;left:-25px;top:0" stroke="#96541a" stroke-width="1" stroke-linejoin="round"><path d="M8.5 1 15.5 4 8.5 7.2 1.5 4Z" fill="#fff0be"/><path d="M1.5 4 8.5 7.2V16L1.5 12.8Z" fill="#ffdd80"/><path d="M15.5 4 8.5 7.2V16L15.5 12.8Z" fill="#ffcb5c"/></svg>'
LAB=[label(1262,214,150,KEY+'<b>An agent in every room</b> with its own tools and memory',''),label(1262,296,150,'<b>100+ tools</b> and any MCP server','M1254 305H1236L1186 361'),label(1262,362,126,'<b>Drafts your email</b><br>and sends it<br>after your OK','M1254 371H1244L1157 483'),
     label(812,112,200,'<b>One shared room</b> for people and agents','M912 150V256','center'),label(510,548,80,'<b>Bridge</b><br>to Slack',''),label(1248,548,90,'<b>Bridge</b><br>to Telegram',''),
     label(640,796,190,'<b>Your own server</b><br>chat, memory, local models','M727 790V760')]
import re
def end(l):
    x=y=0
    for c,v in re.findall(r'([MHVL])([\d. ]+)',l):
        n=[float(q) for q in v.split()]
        if c in 'ML': x,y=n
        elif c=='H': x=n[0]
        else: y=n[0]
    return f'<circle cx="{x:g}" cy="{y:g}" r="2.6"/>'
CUT='''body{font-family:"IBM Plex Sans"}h1{left:72px;top:116px;width:480px;font-size:50px;line-height:1.04;font-weight:600;letter-spacing:-.035em}
.sub{left:72px;top:340px;width:292px;font-size:15px;line-height:1.5}
.cmd{left:72px;top:706px;width:392px;height:52px;padding:0 16px;font-size:16px}.cmd code{font-family:"IBM Plex Mono"}.cmd i{font:500 12.5px "IBM Plex Mono"}
.need{left:72px;top:768px;width:392px;font:400 12.5px/1.45 "IBM Plex Mono"}.btns{left:72px;top:818px}.btns a{font-size:14.5px;padding:0 17px;height:42px}
.l{position:absolute;font:400 12px/1.42 "IBM Plex Mono"}.l b{font-weight:600}svg.lines{position:absolute;inset:0;fill:none;stroke-width:1}.brand{font-weight:600}'''
CUTB=lambda m:header(m)+f'<h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}<p class="need">{NEED}</p>{BTN}<svg class="lines" width="1440" height="900">'+''.join(f'<path d="{l}"/>{end(l)}' for _,l in LAB if l)+'</svg>'+''.join(t for t,_ in LAB)
page('01-cross-section-light',CUT+'''body{background:#faf3eb url(../pictures/cross-section.jpg) 0 0/1440px 900px;color:#12363f}.cmd{background:#12363f;color:#faf3eb}.cmd b{color:#f0b34a}.go,.btns .main{background:#12363f;color:#faf3eb}.chat,.btns a{border:1px solid #12363f}.l{color:#2c525a}.l b{color:#12363f}svg.lines{stroke:#12363f}svg.lines circle{fill:#12363f}''',CUTB(mark('#12363f','#cfe3e0','#faf3eb','#faf3eb','#faf3eb','#f6c667','#f3b54e','#eda63a',32)))
page('01-cross-section-dark',CUT+'''body{background:#103152 url(../pictures/blueprint.jpg) 0 0/1440px 900px;color:#e4eff6}.sub{color:#c3d6e4}.cmd{border:1px solid #dcedf7}.cmd b{color:#ffc95e}.go,.btns .main{background:#ffc95e;color:#0e2d4c}.chat,.btns a{border:1px solid #8fb0c8}.btns .main{border-color:#ffc95e}.l{color:#c6dbe9}.l b{color:#fff}.need{color:#c6dbe9}svg.lines{stroke:#a9c6da}svg.lines circle{fill:#a9c6da}''',CUTB(mark('#dcedf7','#2a5578','#103152','#103152','#103152','#ffd987','#ffc95e','#f5b843',32)))

# 2 print: the page is built from the same rooms
page('02-print','''body{background:#fdf9f3;color:#17161a;font-family:"Archivo"}.pic{left:594px;top:52px;width:828px;height:828px;mix-blend-mode:multiply}
header{font-size:14px;font-weight:600}.brand{font-weight:800;font-size:20px;letter-spacing:-.035em}header .in{display:none}header .chat{display:none}header .go{display:none}header nav{margin-right:0}
header{right:auto;left:612px;width:810px;display:none}.top{position:absolute;left:72px;top:28px;display:flex;align-items:center;gap:11px;font-weight:800;font-size:21px;letter-spacing:-.04em}.links{position:absolute;left:72px;top:88px;display:flex;gap:22px;font-size:13.5px;font-weight:600}
h1{left:69px;top:160px;width:530px;font-size:59.5px;line-height:.95;font-weight:850;font-stretch:96%;letter-spacing:-.045em;word-spacing:.07em;text-wrap:initial}
.sub{left:72px;top:432px;width:420px;font-size:17px;line-height:1.46;font-weight:450}
.r{position:absolute;top:664px;height:183px;padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between}.r code{font-weight:600;font-size:19px}.r small{font-size:12.5px;line-height:1.35;font-weight:500}.r strong{font-weight:800;font-size:25px;letter-spacing:-.04em;line-height:1}.y{width:26px;height:26px;background:#ffc21a;display:block}
''','<div class="top">'+mark('#17161a','#bfd3ee','#1d3c8f','#e8432e','#1d3c8f','#ffc21a','#ffc21a','#f2b000',34)+'MindRoom</div><div class="links"><a>Why MindRoom</a><a>Self-host</a><a>Showcase</a><a>Docs</a><a>GitHub</a><a>Sign in</a></div>'+f'<img class="pic" src="../pictures/print.jpg"><h1>AI agents that<br>know you and your<br>work, in a chat app<br>anyone can use.</h1><p class="sub">{SUB}</p><div class="r" style="left:72px;width:262px;background:#17161a;color:#fff"><code>uvx mindroom run</code><small>{NEED}</small></div><div class="r" style="left:340px;width:134px;background:#e8432e;color:#fff"><strong>Get<br>started</strong><span class="y"></span></div><div class="r" style="left:480px;width:126px;background:#1d3c8f;color:#fff"><strong>Watch<br>the film</strong><small>0:55</small></div>')

# 4 tiles: the wall's grid is the page's grid
page('04-tiles','''body{background:#eceef4 url(../pictures/tiles.jpg) 0 0/1440px 900px;color:#142c78;font-family:"Literata"}
header{left:86px;right:84px;top:38px;font-size:15px;font-weight:500}.brand{font-weight:700;font-size:21px}.chat{display:none}.go{color:#fff;background:#1b3a94;border-radius:5px;height:40px}
h1{left:84px;top:102px;width:560px;font-size:56px;line-height:80px;font-weight:600;letter-spacing:-.035em;mix-blend-mode:multiply;text-wrap:initial}
.sub{left:86px;top:434px;width:470px;font-size:17.5px;line-height:1.56;font-weight:450;mix-blend-mode:multiply}
.cmd{left:82px;top:582px;width:396px;height:76px;padding:0 24px;font-size:18px;border-radius:7px;color:#fff}.cmd b{color:#ffd45c}.cmd i{font:500 14px "Literata";opacity:.8}
.btns{left:82px;top:662px;gap:4px}.btns a{height:76px;width:156px;padding:0;justify-content:center;font-size:17px;border-radius:7px;color:#142c78;background:none}.btns a.main{color:#142c78}
.g{background:linear-gradient(160deg,#27499f 0,#17338a 45%,#122b78 100%);box-shadow:inset 0 0 14px #0b1f5e88,inset 0 1.5px 0 #ffffff55,0 1px 1px #6b6f7c66}.btns .main{background:linear-gradient(160deg,#ffd970,#f8bd35 60%,#eeac1f);box-shadow:inset 0 0 14px #c9850a55,inset 0 1.5px 0 #ffffff88,0 1px 1px #6b6f7c66}.btns a:nth-child(n+2){text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1.5px}
''',header(mark('#1b3a94','#c3cdea','#8197d4','#e9ecf6','#8197d4','#ffd970','#ffcf55','#f5bd38',36))+f'<h1>AI agents that know<br>you and your work,<br>in a chat app<br>anyone can use.</h1><p class="sub">{SUB}</p>'+CMD.replace('"cmd"','"cmd g"')+BTN)

# 3 a real object
page('03-wooden-model','''body{background:#f3c471 url(../pictures/model.jpg) 0 0/1440px 900px;color:#10363b;font-family:"Instrument Sans"}
.go{background:#10363b;color:#fdf3df;border-radius:8px}.chat{border-radius:8px;background:#fff5}h1{left:72px;top:158px;width:446px;font-size:52px;line-height:1.03;font-weight:600;letter-spacing:-.04em;font-stretch:96%}
.sub{left:72px;top:402px;width:392px;font-size:16.5px;line-height:1.52}.cmd{left:72px;top:556px;width:392px;height:56px;border-radius:10px;background:#10363b;color:#fdf3df;padding:0 18px;font-size:16px;box-shadow:0 14px 26px -14px #6b3f0077}.cmd b{color:#f7b84b}.cmd i{font-size:13.5px;opacity:.75}
.btns{left:72px;top:628px}.btns a{border-radius:10px;padding:0 17px;background:#fff6;font-size:14.5px}.btns .main{background:#10363b;color:#fdf3df}.facts{left:72px;top:718px;color:#5b4419;font-weight:500;gap:7px;font-size:14px;flex-direction:column}
.card{position:absolute;left:891px;top:812px;width:128px;height:44px;background:linear-gradient(#fffaf0,#f7ecd9);box-shadow:0 1px 0 #d9c39a,3px 7px 9px -3px #7a4c0a88;font-size:11.5px;line-height:1.28;padding:7px 10px;color:#3c3a33;font-weight:500;border-radius:1.5px}
''',header(LOGO)+f'<h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}{facts()}<div class="card">Every small light is an agent.</div>')

# 6 chat rooms, year 2000
px=lambda c,n=3:f'box-shadow:0 -{n}px 0 {c},0 {n}px 0 {c},-{n}px 0 0 {c},{n}px 0 0 {c}'
page('06-chat-rooms',f'''body{{background:#1e3455;color:#fdf1d3;font-family:"Geist Mono"}}.pic{{left:604px;top:66px;width:816px;height:816px}}
header{{font-size:13px}}.brand{{font-family:"Pixelify Sans";font-size:25px;font-weight:600;letter-spacing:0}}.brand img{{image-rendering:pixelated}}nav{{gap:22px}}.chat{{display:none}}.go{{background:#ffcb52;color:#1b2540;font-weight:600;{px("#0f1c33")};height:34px}}
h1{{left:72px;top:142px;width:540px;font-family:"Pixelify Sans";font-size:54px;line-height:1.02;font-weight:600;text-shadow:3px 3px 0 #0f1c33;text-wrap:initial}}
.sub{{left:72px;top:398px;width:462px;font-size:14px;line-height:1.66;color:#c9d6ea}}
.cmd{{left:75px;top:556px;width:410px;height:56px;background:#0f1c33;padding:0 18px;font-size:16.5px;{px("#3fa7a3")}}}.cmd code{{font-family:"Geist Mono";font-weight:500}}.cmd b{{color:#ffcb52}}.cmd i{{font-size:12.5px;color:#8fd6d0}}
.btns{{left:75px;top:640px;gap:16px}}.btns a{{font-size:13.5px;height:44px;padding:0 16px;background:#2c4b78;{px("#0f1c33")}}}.btns .main{{background:#ffcb52;color:#1b2540}}.facts{{left:72px;top:738px;font-size:13px;color:#9db3d2;gap:8px;flex-direction:column}}
''',header('<img src="../pictures/mark-pixels.png" width="38" height="38" alt="">')+f'<img class="pic" src="../pictures/chat-rooms.jpg"><h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}{facts()}')

# 7 the impossible house
page('07-impossible-house','''body{background:#fefefe;color:#111;font-family:"Newsreader"}.pic{left:622px;top:84px;width:760px;height:760px;mix-blend-mode:multiply}
header{font-size:16px;font-weight:450}.brand{font-family:"Bodoni Moda";font-optical-sizing:none;font-variation-settings:"opsz" 11;font-weight:700;font-size:22px;letter-spacing:-.03em}.go{background:#111;color:#fff}.chat{border:1px solid #111}
h1{left:70px;top:140px;width:540px;font-family:"Bodoni Moda";font-optical-sizing:none;font-variation-settings:"opsz" 11;font-size:55px;line-height:1.04;font-weight:600;letter-spacing:-.045em}
.sub{left:72px;top:402px;width:430px;font-size:18.5px;line-height:1.42}.cmd{left:72px;top:556px;width:430px;height:56px;border:1px solid #111;padding:0 18px;font-size:16.5px}.cmd b{color:#c98600}.cmd i{font:italic 400 16px "Newsreader"}
.btns{left:72px;top:628px}.btns a{border:1px solid #111;font-size:17px;font-weight:500;padding:0 19px}.btns .main{background:#ffc54a;border-color:#111}.facts{left:72px;top:718px;gap:7px;font-size:16.5px;color:#444;flex-direction:column}.cap{left:622px;width:760px;top:850px;text-align:center;font-style:italic;font-size:17px}
''',header(mark('#111','#d9d9d9','#777','#efefef','#777','#ffd980','#ffc54a','#f0b02f',34))+f'<img class="pic" src="../pictures/impossible-house.jpg"><h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}{facts()}<p class="cap">Fig. 1. It cannot be built. It can be run.</p>')

# 8 stained glass
page('08-stained-glass','''body{background:#0a1d23 url(../pictures/stained-glass.jpg) 0 0/1440px 900px;color:#f8edd2;font-family:"Hanken Grotesk"}
.go{background:#f5b63d;color:#1c1405;border-radius:6px;font-weight:600}.chat{border:1px solid #f8edd255;border-radius:6px}h1{left:72px;top:142px;width:500px;font-family:"Fraunces";font-variation-settings:"SOFT" 60,"WONK" 0;font-size:53px;line-height:1.04;font-weight:480;letter-spacing:-.028em}
.sub{left:72px;top:396px;width:412px;font-size:16.5px;line-height:1.54;color:#e2dcc8}.cmd{left:72px;top:556px;width:412px;height:56px;border-radius:7px;background:#04101499;border:1px solid #f8edd23d;padding:0 18px;font-size:16px}.cmd b{color:#f5b63d}.cmd i{font-size:13.5px;opacity:.7}
.btns{left:72px;top:628px}.btns a{border-radius:7px;border:1px solid #f8edd255;padding:0 17px;font-size:14.5px;background:#04101455}.btns .main{background:#f5b63d;color:#1c1405;border-color:#f5b63d}.facts{left:72px;top:718px;color:#d8d2bd;font-size:14px;gap:7px;flex-direction:column}
''',header(LOGO)+f'<h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}{facts()}')

# 9 same painting, new address
page('09-dutch-square','''body{background:#c9d2bd;color:#1b2430;font-family:"Hanken Grotesk"}.pic{left:-104px;top:0;width:1600px;height:900px}
.go,.btns .main{background:#5b3fc4;color:#fff}.go,.chat{border-radius:10px}.chat{background:#fffa}h1{left:72px;top:112px;width:470px;font-family:"Bricolage Grotesque";font-size:49px;line-height:1.02;font-weight:700;letter-spacing:-.04em}
.sub{left:72px;top:336px;width:400px;font-size:16px;line-height:1.52}.cmd{left:72px;top:456px;width:400px;height:56px;border-radius:14px;background:#1b1a30;color:#fff;padding:0 18px;font-size:16px}.cmd b{color:#b9a7ff}.cmd i{font-size:13.5px;opacity:.75}
.btns{left:72px;top:524px}.btns a{border-radius:12px;background:#fffc;padding:0 17px;font-size:14.5px}.btns .main{background:#5b3fc4}
''',header(LOGO)+f'<img class="pic" src="../pictures/dutch-square.jpg"><h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}')

# 10 one house, every room by another Dutch hand
DU='''h1{left:72px;top:106px;width:480px;font-family:"Bricolage Grotesque";font-size:49px;line-height:1.02;font-weight:700;letter-spacing:-.04em}body{font-family:"Hanken Grotesk"}
.sub{left:72px;top:330px;width:432px;font-size:16.5px;line-height:1.52;font-weight:450}.go,.chat{border-radius:10px}.cmd{left:72px;top:742px;width:393px;height:56px;border-radius:14px;padding:0 18px;font-size:16px}.cmd i{font-size:13.5px;opacity:.75}
.btns{left:72px;top:812px}.btns a{border-radius:12px;padding:0 17px;font-size:14.5px}'''
DUB=header(LOGO)+f'<h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}'
page('10-nine-painters-light',DU+'''body{background:#c3cdbf url(../pictures/nine-painters-evening.jpg) 0 0/1440px 900px;color:#17233f}.go,.btns .main{background:#1f3f9a;color:#fff}.chat{background:#fff9}.cmd{background:#14244f;color:#fff}.cmd b{color:#ffcf63}.btns a{background:#fffd}.btns .main{background:#1f3f9a}''',DUB)
page('10-nine-painters-dark',DU+'''body{background:#06204a url(../pictures/nine-painters-night.jpg) 0 0/1440px 900px;color:#fbf3df}.sub{color:#d9e2f0}.go,.btns .main{background:#ffc85c;color:#14203f}.chat{border:1px solid #ffffff4d}.cmd{background:#071739e6;border:1px solid #ffffff2e;color:#fff}.cmd b{color:#ffc85c}.btns a{background:#0b1f48d9;border:1px solid #ffffff40}.btns .main{background:#ffc85c;border-color:#ffc85c}''',DUB)
# 11 five rooms, one painter, a true cube
FV='''h1{left:72px;top:110px;width:480px;font-family:"Bricolage Grotesque";font-size:49px;line-height:1.02;font-weight:700;letter-spacing:-.04em}body{font-family:"Hanken Grotesk"}
.sub{left:72px;top:334px;width:424px;font-size:16.5px;line-height:1.52;font-weight:450}.go,.chat{border-radius:10px}.cmd{left:72px;top:460px;width:404px;height:56px;border-radius:14px;padding:0 18px;font-size:16px}.cmd i{font-size:13.5px;opacity:.75}
.btns{left:72px;top:530px}.btns a{border-radius:12px;padding:0 17px;font-size:14.5px}.key{position:absolute;left:97px;top:851px;font-size:15px;font-weight:550;color:#fff6e0}'''
FVB=header(LOGO)+f'<h1>{H1}</h1><p class="sub">{SUB}</p>{CMD}{BTN}<p class="key">{KEY}Every small light is an agent.</p>'
page('11-five-rooms-light',FV+'''body{background:#c9a9cc url(../pictures/five-rooms-evening.jpg) 0 0/1440px 900px;color:#241a47}.go,.btns .main{background:#14505c;color:#fff}.chat{background:#fff8}.cmd{background:#241a47;color:#fff}.cmd b{color:#ffcf63}.btns a{background:#fffb}.btns .main{background:#14505c}''',FVB)
page('11-five-rooms-dark',FV+'''body{background:#06204a url(../pictures/five-rooms-night.jpg) 0 0/1440px 900px;color:#fbf3df}.sub{color:#d9e2f0}.go,.btns .main{background:#ffc85c;color:#14203f}.chat{border:1px solid #ffffff4d}.cmd{background:#071739e6;border:1px solid #ffffff2e;color:#fff}.cmd b{color:#ffc85c}.btns a{background:#0b1f48d9;border:1px solid #ffffff40}.btns .main{background:#ffc85c;border-color:#ffc85c}''',FVB)
for n,h in P.items(): open(n+'.html','w').write(h)
print(' '.join(P))
