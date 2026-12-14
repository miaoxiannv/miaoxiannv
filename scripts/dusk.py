from pathlib import Path
import random,math
random.seed(32)
r=random.randrange
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="440" viewBox="0 0 400 110"><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#242050"/><stop offset=".45" stop-color="#995d91"/><stop offset=".72" stop-color="#ff996f"/></linearGradient><linearGradient id="shade"><stop stop-color="#161936"/><stop offset="1" stop-color="#191633" stop-opacity="0"/></linearGradient></defs><g shape-rendering="crispEdges">']
def box(x,y,w,h,c):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
ink='#181936'
gold='#ffdf91'
box(0,0,400,110,'url(#sky)')
for i in range(88):
    x,y=r(400),r(43)
    box(x,y,.6,.6,'#ffdabc')
    if i%10==0:
        box(x-1,y,3,.6,gold)
        box(x,y-1,.6,3,gold)
for i in range(19):
    x,y=r(150,400),r(41,75)
    for j in range(4):
        box(x+r(-10,10),y+j,r(7,35),1,'#ffae86' if j==3 else '#c77891')
for y in range(-18,16):
    w=round(math.sqrt(324-y*y))
    if y not in (7,12,15):box(256-w,61+y,2*w,1,'#fff3b3')
for x in range(0,400,2):
    h=int(9+5*math.sin(x/13)+3*math.cos(x/6)+r(2))
    if abs(x-256)>24:box(x,79-h,2,h,'#694976')
box(0,78,400,32,'#343366')
for i in range(380):
    box(r(398),r(78,110),r(1,12),1,random.choice(['#52487d','#796098','#282955']))
for i in range(99):
    y=r(31)
    box(256+r(-13-y//2,12+y//2),78+y,r(2,10),1,random.choice([gold,'#ff9577','#d46780']))
for x in range(284,400,2):
    h=int((x-284)*.33+3*math.sin(x/6)+r(4))
    box(x,95-h,2,h+15,ink)
    box(x,95-h,2,1,'#bb6080')
for x in [352,359,367,374,379,388,397]:
    y=91-int((x-284)*.33)
    for j in range(r(14,30)):
        w=j//5
        box(x-w,y-13+j,1+2*w,1,ink)
s.append('<path fill="#ffdb8b" opacity=".22" d="M320 33L205 18V46L320 36Z"/>')
for j in range(42):
    w=5+j//10
    box(322-w,39+j,w*2,1,'#f6b18b' if j//9%2==0 else '#bd4864')
    box(322,39+j,w,1,'#593157' if j//9%2 else '#a56583')
for j in [8,24,34]:box(319,39+j,2,4,ink)
box(314,38,16,3,ink)
box(316,30,12,8,ink)
box(317,31,9,7,gold)
box(320,31,1,7,'#bb6170')
box(322,19,1,9,ink)
for j in range(8):box(322-j,23+j,2*j+1,1,ink)
box(332,69,15,9,'#914565')
for j in range(7):box(339-j,63+j,2*j+2,1,ink)
box(337,72,3,3,gold)
for x,y in [(277,33),(286,29),(295,36)]:
    s.append(f'<path d="M{x} {y}l3 1 3-1-3 3Z" fill="{ink}"/>')
box(0,0,236,110,'url(#shade)')
s.append('</g><g font-family="Consolas,monospace" fill="#fff2da"><text x="19" y="29" font-size="5" letter-spacing="1.2" fill="#ffbe91">RNA  /  FIELD NOTES</text><text x="17" y="60" font-weight="bold" font-size="24" letter-spacing="-1">miaoxiannv</text><text x="19" y="78" font-size="6">Bioinformatics + Scientific Tools</text></g></svg>')
Path('assets/dusk.svg').write_text('\n'.join(s))
