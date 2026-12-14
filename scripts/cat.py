from pathlib import Path
# Reuse the sunset landscape before the old title layer.
source = Path('scripts/dusk.py').read_text(encoding='utf8')
exec(source.split("box(0,0,236")[0].replace('400 110','400 150').replace('height="440"','height="600"').replace('0,78,400,32','0,78,400,72').replace('range(380)','range(990)').replace('78,110','78,150').replace('r(31)','r(71)').replace('h+15','h+17'))
base=s.copy()
def group(name):
    s.append(f'<g class="{name}">')
def end():
    s.append('</g>')
def path(d,c):
    s.append(f'<path d="{d}" fill="{c}"/>')
def sprite(x,y,rows,scale=1):
    for j,row in enumerate(rows.split()):
        for i,k in enumerate(row):
            if k!='.':box(x+i*scale,y+j*scale,scale,scale,palette[k])
palette=dict(k=ink,o='#ff994a',w='#fff3cc',b='#d35938',p='#ff8383',y='#ffcc54',r='#e44156',t='#4fcacf')
star='...w... ..wyw.. wwyyyww .wyyyo. ..yyo.. .yo.oo.'
heart='.rr.rr. rwrrrrr rrrrrrr .rrrrr. ..rrr.. ...r...'
for fed in (False,True):
    s=base.copy()
    s.append("""<style>
    .glow{animation:glow 2s ease-in-out infinite alternate}
    .bob{animation:bob 1.6s ease-in-out infinite alternate}
    .wink{animation:wink 4s infinite}
    .wish{animation:wish 7s infinite}
    .love{animation:love 2.8s infinite}
    .fish{animation:jump 5s infinite}
    @keyframes glow{to{opacity:.2}}
    @keyframes bob{to{transform:translateY(-4px)}}
    @keyframes wink{0%,46%,51%,100%{opacity:1}47%,50%{opacity:0}}
    @keyframes wish{0%,66%{opacity:0;transform:translate(55px,-26px)}71%{opacity:1}86%,100%{opacity:0;transform:translate(-60px,25px)}}
    @keyframes love{0%{opacity:0;transform:translateY(6px)}30%{opacity:1}100%{opacity:0;transform:translateY(-18px)}}
    @keyframes jump{0%,60%,90%,100%{opacity:0;transform:translate(-23px,14px)}61%{opacity:1}74%{transform:translate(0,-9px)}87%{opacity:1;transform:translate(22px,14px)}89%{opacity:0;transform:translate(23px,15px)}}
    @media(prefers-reduced-motion:reduce){g{animation:none!important}}
    </style>""")
    if fed:box(0,0,400,150,'#19145577')
    group('wish')
    path('M205 23l42 -16 -39 19Z',gold)
    end()
    group('glow')
    for x,y in [(19,25),(92,12),(242,22),(371,39),(64,44),(275,11),(213,64),(117,54),(344,18)]:
        box(x-2,y,5,1,gold);box(x,y-2,1,5,gold)
    for i in range(45):box(r(400),r(96,150),r(2,8),1,'#ffcbbb')
    end()
    # Pier
    for x in (8,76,115):
        box(x,122,10,28,ink);box(x,132,3,15,'#6f4052')
    box(0,119,134,12,ink)
    for x in range(0,131,19):
        box(x,119,18,7,'#a45550');box(x,119,18,2,'#ffad65');box(x+3,123,10,1,'#713651')
    # Rod and line
    if not fed:
        path('M90 110L142 56H146L92 116Z',ink)
        path('M91 109L142 56H144L92 111Z',gold)
        box(144,57,1,42,'#fff1c6')
        group('bob')
        box(144,96,1,10,'#fff1c6')
        sprite(134,103,star,3)
        box(141,111,1,3,ink);box(147,111,1,3,ink)
        end()
        box(132,126,25,1,'#ffb985')
    # Ginger cat
    sprite(22,53,"""
    ....kkk..........kkk.....
    ....kokk........kkok.....
    ....koopkkkkkkkkpook.....
    ....koooooboobooooook....
    ...kooooooboobooooook....
    ...kboooooooooooooobk....
    ...kooooooooooooooook....
    ...kbooowwwwowwwwoobk....
    ...kooppwwwwkwwwwppok....
    ....koowwwwwwwwwwwok.....
    .....kkwwwwwwwwwwkk......
    ......krrrrrrrrrrk.......
    ......kooorryroook.......
    .....kbooowwwwwoook......
    .kkk.kboowwwwwwwoook.....
    koookkooowwwwwwwowwk.....
    koboobboowwwwwwwowwk.....
    .kkbooookwwwwwwwkwwk.....
    ...kkkkkkkkkkkkkkkkk.....
    """,3.5)
    for x in (49,76):
        if not fed:
            group('wink')
            box(x,73,5,7,ink);box(x+1,74,2,2,'white')
            end()
            box(x,79,5,1,ink)
        else:
            box(x,75,6,2,ink);box(x-1,77,2,2,ink);box(x+5,77,2,2,ink)
    box(61,85,3,1,ink);box(67,85,3,1,ink)
    if fed:
        group('love')
        sprite(52,33,heart,3);sprite(90,45,heart,1.5)
        end()
        sprite(101,107,'..w.....w.. ..w.w.w.w.. wwwwwwwwwww ..w.w.w.w.. ..w.....w..',2)
    group('fish')
    sprite(190,110,'....t.... ...ttt..t .ttwwtttt ttwkwwttt .wwwww..t ...tt....',2)
    end()
    for x,y in [(183,127),(207,132),(305,119),(348,138)]:
        box(x,y,11,1,'#edb3ce');box(x+5,y+2,12,1,'#a783bd')
    title='nom nom!' if fed else 'miaoxiannv'
    s.append('</g><g font-family="Consolas,monospace" text-anchor="middle" font-weight="bold" font-size="22">')
    for y,c in [(44,ink),(42,'#fff2cc')]:
        s.append(f'<text x="180" y="{y}" fill="{c}">{title}</text>')
    s.append('</g></svg>')
    Path('assets/'+('happy' if fed else 'fishing')+'.svg').write_text('\n'.join(s))

