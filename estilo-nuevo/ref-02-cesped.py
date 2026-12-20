import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import *
c=ventana("PROCESOS","Si la gente pisa el césped,","el problema es el camino.","Los atajos dicen por dónde va el trabajo de verdad.")
import math as _m, random as _r
GRASS="#15211f"; TUFT="#22332f"; PAVE="#c9ced6"
def foot(x,y,ang,col):
    t=_m.radians(ang)
    for side in (-1,1):
        ox,oy=-_m.sin(t)*6*side,_m.cos(t)*6*side
        c.d.ellipse([R(x+ox-4),R(y+oy-5),R(x+ox+4),R(y+oy+5)],fill=col)
def steps(pts,col,gap=22):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        d=_m.hypot(x1-x0,y1-y0); ang=_m.degrees(_m.atan2(y1-y0,x1-x0)); n=max(1,int(d//gap))
        for k in range(n):
            f=(k+0.5)/n; foot(x0+(x1-x0)*f,y0+(y1-y0)*f,ang,col)
def person(x,y,col=LIGHT):
    c.d.ellipse([R(x-8),R(y-30),R(x+8),R(y-14)],fill=col)
    c.d.rounded_rectangle([R(x-10),R(y-11),R(x+10),R(y+14)],radius=R(6),fill=col)
def office(x,y):
    c.rect(x-22,y-20,x+22,y+20,"#3a4656",r=3)
    for i in range(3): c.rect(x-15+i*11,y-13,x-9+i*11,y-7,"#9ea8b6")
    c.rect(x-6,y+4,x+6,y+20,"#9ea8b6",r=2)
def panel(px,py,n,title,faded=False):
    s=280
    c.rect(px,py,px+s,py+s,GRASS,r=18,outline=LINE2,width=2)
    _r.seed(n)
    for _ in range(26):
        tx=px+_r.randint(20,s-20); ty=py+_r.randint(20,s-20)
        c.line(tx-4,ty-6,tx,ty,fill=TUFT,width=2); c.line(tx+4,ty-6,tx,ty,fill=TUFT,width=2)
    col="#2a3442" if faded else PAVE
    c.rect(px+20,py+s-78,px+s-48,py+s-44,col,r=4); c.rect(px+s-82,py+70,px+s-48,py+s-44,col,r=4)
    office(px+s-65,py+48)
    paso(c,R,px,py+s+50,n,title,AMB)
    return s
y=Y0+365; gx=[L, L+330, L+660]
s=panel(gx[0],y,1,"La gente ataja")
px=gx[0]; steps([(px+60,y+s-90),(px+s-95,y+70)],AMB); person(px+48,y+s-82)
s=panel(gx[1],y,2,"Se ponen parches")
px=gx[1]
def blob(cx,cy,w,h,ang=-45,col="#3a4656"):
    t=_m.radians(ang); pts=[]
    for dx,dy in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]:
        pts.append((R(cx+dx*_m.cos(t)-dy*_m.sin(t)),R(cy+dx*_m.sin(t)+dy*_m.cos(t))))
    c.d.polygon(pts,fill=col)
blob(px+146,y+138,70,20,45,"#2d4a3c")      # seto
blob(px+95,y+178,40,14,-45)                 # banco
c.d.ellipse([R(px+165),R(y+100),R(px+183),R(y+118)],fill="#3a4656")  # papelera
steps([(px+60,y+s-92),(px+58,y+140),(px+82,y+92),(px+130,y+66),(px+s-95,y+62)],AMB); person(px+48,y+s-82)
s=panel(gx[2],y,3,"Se traza el camino",faded=True)
px=gx[2]
c.d.line([R(px+40),R(y+s-60),R(px+s-75),R(y+62)],fill=PAVE,width=R(32))
office(px+s-65,y+48)
person(px+130,y+150)
c.text((gx[0],y+s+86),"El de siempre, por fuera","r",20,SUB)
c.text((gx[1],y+s+86),"Y la gente los rodea","r",20,SUB)
c.text((gx[2],y+s+86),"Por donde ya pasaba","r",20,AMB)
cierre(c,"Ningún parche arregla un camino mal trazado.")
c.save(sys.argv[1])
