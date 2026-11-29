import math
W=960
NAVY='#123a5e';BLUE='#1f6fb2';LB='#eaf2fa';INK='#1d2733';MUTE='#5b6775';LINE='#c9d3de';CH='#3f4a56';WALL='#f4f6f8'
F="font-family=\"Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif\""
o=[]
def t(x,y,s,size=14,w=400,fill=INK,anchor='start',extra=''):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')
def line(x1,y1,x2,y2,c=INK,w=1.5,dash=None,extra=''):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d} {extra}/>')
def rect(x,y,w,h,fill='none',stroke='none',sw=1,rx=0):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def dimh(x1,x2,y,label,above=True):
    line(x1,y,x2,y,BLUE,1.2,extra='marker-start="url(#a)" marker-end="url(#a)"')
    t((x1+x2)/2,y-6 if above else y+16,label,12.5,600,BLUE,'middle')
def dimv(x,y1,y2,label,right=True):
    line(x,y1,x,y2,BLUE,1.2,extra='marker-start="url(#a)" marker-end="url(#a)"')
    t(x+7 if right else x-7,(y1+y2)/2+4,label,12.5,600,BLUE,'start' if right else 'end')
def box(x,y,w,h,lines,head=None,fill=LB,stroke=BLUE):
    rect(x,y,w,h,fill,stroke,1.2,8)
    yy=y+22
    if head:
        t(x+14,yy,head,13,700,NAVY);yy+=19
    for s in lines:
        t(x+14,yy,s,13,400,INK);yy+=18
def badge(cx,cy,n):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{NAVY}"/>');t(cx,cy+5,str(n),14,700,'#fff','middle')
# header
rect(0,0,W,78,NAVY)
t(32,34,'StartKlart',14,600,'#bcd3ea');t(32,62,'Skorstenens höjd över tak',24,700,'#ffffff')
t(32,112,'I samtliga fall ska skorstenen <tspan font-weight="700">alltid mynna minst 1,0 meter ovan taktäckningen</tspan>.',15)
t(32,134,'För övriga angivna mått tolereras avvikelser med ±10 %. Vilket ytterligare krav som gäller beror på',15,400,MUTE)
t(32,154,'skorstenens avstånd till nock och takets lutning:',15,400,MUTE)
# decision tree
Y=180
box(32,Y,420,40,['Är avståndet mellan skorsten och nock mindre än 2,3 m?'],fill='#fff',stroke=NAVY)
box(520,Y+64,300,40,['Är taklutningen mer än 25°?'],fill='#fff',stroke=NAVY)
cols=[32+140,32+140+320,32+140+640]
# arrows
line(120,Y+40,120,Y+130,NAVY,1.6,extra='marker-end="url(#b)"');t(128,Y+70,'Ja',13,600,NAVY)
line(452,Y+20,480,Y+20,NAVY,1.6);line(480,Y+20,480,Y+84,NAVY,1.6);line(480,Y+84,520,Y+84,NAVY,1.6,extra='marker-end="url(#b)"');t(458,Y+14,'Nej',13,600,NAVY)
line(600,Y+104,600,Y+130,NAVY,1.6,extra='marker-end="url(#b)"');t(608,Y+124,'Ja',13,600,NAVY)
line(820,Y+84,880,Y+84,NAVY,1.6);line(880,Y+84,880,Y+130,NAVY,1.6,extra='marker-end="url(#b)"');t(856,Y+78,'Nej',13,600,NAVY)
BY=Y+134
bx=[32,342,652];bw=280
texts=[['Skorstenen ska mynna minst','1,0 m ovan taktäckningen och','minst 0,4 m över nock.'],
       ['Det horisontella avståndet mellan','skorstensmynningen och','taktäckningen ska vara mer än 2,3 m.'],
       ['Skorstenen ska mynna minst','1,0 m ovan taktäckningen.']]
for i in range(3):
    box(bx[i],BY,bw,92,texts[i],head=f'Fall {i+1}')
    badge(bx[i]+bw-22,BY+20,i+1)
# panels
PY=BY+112;PH=270;S=30.0
def panel(i,ang,dist_m,mode):
    x0=bx[i];rect(x0,PY,bw,PH,'#fbfcfd',LINE,1,8)
    ey=PY+PH-30;ex=x0+18;rx=x0+bw-80
    tan=math.tan(math.radians(ang))
    run=rx-ex;ry=ey-run*tan
    run2=(x0+bw-10)-rx;ex2=x0+bw-10;ey2=ry+run2*tan
    o.append(f'<polygon points="{ex:.1f},{ey:.1f} {rx:.1f},{ry:.1f} {ex2:.1f},{ey2:.1f} {ex2:.1f},{ey+22:.1f} {ex+6:.1f},{ey+22:.1f}" fill="{WALL}"/>')
    line(ex+6,ey,ex+6,ey+22,INK,1.4)
    line(ex-8,ey+5,rx,ry,INK,3);line(rx,ry,ex2,ey2,INK,3)
    line(rx,ry-26,rx,ey+22,MUTE,1,'4 3');t(rx,ry-30,'Nock',11.5,600,MUTE,'middle')
    xc=rx-dist_m*S
    roofy=ry+(rx-xc)*tan
    if mode==1: top=min(ry-0.4*S,roofy-1.0*S)
    elif mode==2: top=roofy-2.3*tan*S
    else: top=roofy-1.0*S
    cw=16
    o.append(f'<polygon points="{xc-cw/2:.1f},{top:.1f} {xc+cw/2:.1f},{top:.1f} {xc+cw/2:.1f},{roofy-(cw/2)*tan+2:.1f} {xc-cw/2:.1f},{roofy+(cw/2)*tan+2:.1f}" fill="{CH}"/>')
    rect(xc-cw/2-2,top-4,cw+4,4,INK)
    t(x0+14,PY+24,f'Taklutning {ang}\u00b0',12,600,MUTE)
    if mode==1:
        line(xc+cw/2+2,top-4,rx+30,top-4,MUTE,0.8,'3 3')
        dimv(rx+24,top-4,ry,'\u2265 0,4 m',True)
        dimv(xc-cw/2-14,top-4,roofy+(cw/2)*tan+2,'\u2265 1,0 m',False)
        dimh(xc,rx,ey-18,'&lt; 2,3 m',True);line(xc,roofy+10,xc,ey-12,MUTE,0.8,'3 3')
    elif mode==2:
        xr=rx-(top-ry)/tan
        dimh(xc+cw/2,xr,top-10,'&gt; 2,3 m',True)
        dimv(xc-cw/2-14,top-4,roofy+(cw/2)*tan+2,'H',False)
    else:
        dimv(xc-cw/2-14,top-4,roofy+(cw/2)*tan+2,'\u2265 1,0 m',False)
        dimh(xc,rx,ey+6,'\u2265 2,3 m',False);line(xc,roofy+10,xc,ey+12,MUTE,0.8,'3 3')
panel(0,30,1.5,1);panel(1,38,4.2,2);panel(2,18,4.4,3)
# lathund
LY=PY+PH+28
t(32,LY,'Lathund för höjden H (fall 2)',16,700,NAVY)
tx=32;ty=LY+14;cw1=160;cw2=160
rect(tx,ty,cw1+cw2,34,NAVY,'none',1,0)
t(tx+14,ty+22,'Taklutning',13,600,'#fff');t(tx+cw1+14,ty+22,'H',13,600,'#fff')
for k,(a,h) in enumerate([('27°','1 200 mm'),('34°','1 550 mm'),('45°','2 300 mm')]):
    yy=ty+34+k*32;rect(tx,yy,cw1+cw2,32,LB if k%2==0 else '#fff',LINE,0.8)
    t(tx+14,yy+21,a,13);t(tx+cw1+14,yy+21,h,13)
t(tx+cw1+cw2+28,ty+30,'H = skorstenens höjd över taktäckningen',13,400,MUTE)
t(tx+cw1+cw2+28,ty+50,'vid skorstenen, när fall 2 gäller.',13,400,MUTE)
# utanför fasad
UY=ty+34+3*32+46
line(32,UY-22,W-32,UY-22,LINE,1)
t(32,UY+4,'Skorsten utanför fasad, intill högre byggnad',16,700,NAVY)
t(32,UY+28,'Dra en linje från toppen av den intilliggande höga byggnaden till en punkt 10 m från den byggnaden.',14,400,INK)
t(32,UY+48,'Skorstenen ska mynna <tspan font-weight="700">minst 0,6 m ovanför linjen</tspan>.',14,400,INK)
G=UY+250
line(32,G,W-32,G,INK,1.6)
# high building
hx=300;hw=200;hy=G-170
rect(hx,hy,hw,170,WALL,INK,1.6);rect(hx-8,hy-10,hw+16,10,'#dfe5eb',INK,1.4)
for k in range(2):
    for j in range(2):
        rect(hx+35+k*90,hy+30+j*70,40,40,'#fff',INK,1.2)
# low building right
lx=hx+hw;lw=300;ly=G-80
rect(lx,ly,lw,80,WALL,INK,1.6);rect(lx,ly-8,lw+8,8,'#dfe5eb',INK,1.4)
rect(lx+190,ly+22,36,36,'#fff',INK,1.2)
# line from top of high building to point 10 m away
px=lx+250;pyy=ly-8
line(hx+hw+8,hy-10,px,pyy,BLUE,1.4,'6 4')
dimh(hx+hw+8,px,G+22,'10 m',False)
line(px,pyy,px,G+28,MUTE,0.8,'3 3');line(hx+hw+8,hy-10,hx+hw+8,G+28,MUTE,0.8,'3 3')
# chimney on low building
cx=lx+150;s=(pyy-(hy-10))/(px-(hx+hw+8));ly_line=(hy-10)+(cx-(hx+hw+8))*s
ctop=ly_line-0.6*25
o.append(f'<rect x="{cx-8}" y="{ctop:.1f}" width="16" height="{ly-8-ctop:.1f}" fill="{CH}"/>')
rect(cx-10,ctop-4,20,4,INK)
dimv(cx+22,ctop-4,ly_line,'≥ 0,6 m',True)
o.append(f'<circle cx="{cx+22}" cy="{ly_line:.1f}" r="2.5" fill="{BLUE}"/>')
# footer
FY=G+70
line(32,FY-24,W-32,FY-24,LINE,1)
t(32,FY,'Källa: NVI Skorstenssystem, NVI 3000 (NVI Industrier AB), avsnitten Skorstenshöjd över tak och Skorsten utanför fasad.',12,400,MUTE)
t(32,FY+18,'Illustration: StartKlart. Principskiss, ej skalenlig.',12,400,MUTE)
H=FY+40
defs=f'<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="{BLUE}" stroke-width="1.6"/></marker><marker id="b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/></marker></defs>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'+defs+f'<rect width="{W}" height="{H}" fill="#ffffff"/>'+''.join(o)+'</svg>'
open('skorstenshojd_branschstandard.svg','w',encoding='utf-8').write(svg)
print(H)
