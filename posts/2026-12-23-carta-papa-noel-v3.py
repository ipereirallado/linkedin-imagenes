import random
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilo-nuevo"))
from estilo import *
ROJO="#b5484b"; ORO="#d1a94e"; VERDE1="#1f4a3c"; VERDE2="#2a5d4b"; NIEVE="#cfd6e0"
c=ventana("IA Y EQUIPOS","Querido Papá Noel:","antes que IA, lo básico.","La carta de muchos equipos para 2027.",num=1)
py0,py1=Y0+372,Y1-86
random.seed(3)
for zona,nz in [((760,Y0+70,X1-30,Y0+250),45),((700,Y1-75,X1-30,Y1-70),1),((X0+30,Y1-60,780,Y1-15),12)]:
    for _ in range(nz):
        x=random.uniform(zona[0],zona[2]); y=random.uniform(zona[1],zona[3]); r=random.choice([1.5,2,2.5,3])
        c.d.ellipse([R(x-r),R(y-r),R(x+r),R(y+r)],fill=random.choice(["#2e3746","#3a4556","#4a5668"]))
c.rect(L,py0,X1-70,py1,PANEL,r=18,outline=BORDE,width=2)
# nieve
random.seed(7)
for _ in range(70):
    x=random.uniform(L+14,X1-84); y=random.uniform(py0+14,py1-14); r=random.choice([1.5,2,2.5,3])
    c.d.ellipse([R(x-r),R(y-r),R(x+r),R(y+r)],fill=random.choice(["#3a4556","#4a5668","#5c687a"]))
mono(c,(L+26,py0+30),"LA CARTA",16,SUB)
from PIL import ImageFont
def mano(xy,t,size,col="#24387a",peso=500):
    f=ImageFont.truetype(MANO,int(size*2)); 
    try: f.set_variation_by_axes([peso])
    except Exception: pass
    c.d.text((R(xy[0]),R(xy[1])),t,font=f,fill=col,anchor="ls"); return f.getlength(t)/2
# carta
cx0,cx1=L+30,L+520; cy0,cy1=py0+56,py1-24
c.d.polygon([(R(cx0),R(cy0)),(R(cx1-44),R(cy0)),(R(cx1),R(cy0+44)),(R(cx1),R(cy1)),(R(cx0),R(cy1))],fill="#ece9e2")
c.d.polygon([(R(cx1-44),R(cy0)),(R(cx1-44),R(cy0+44)),(R(cx1),R(cy0+44))],fill="#cbc6bc")
c.rect(cx0,cy0,cx0+8,cy1,ROJO)
# renglones
for yy in range(int(cy0+70),int(cy1-10),34):
    c.line(cx0+24,yy,cx1-20,yy,fill="#d6d1c6",width=1)
lin=34; x=cx0+34; y=cy0+66
mano((x,y),"Querido Papá Noel:",34,peso=600); y+=lin*1.3
mano((x,y),"Para 2027 te pedimos:",30); y+=lin
deseos=[["- Un proceso que sepamos explicar","  de principio a fin."],["- Datos que digan lo mismo en","  todos los informes."],["- Alguien con tiempo para mirar","  las dos cosas."],["- Un Excel menos. Solo UNO."]]
for d in deseos:
    for t in d: mano((x,y),t,30); y+=lin
w=mano((x,y),"- Una IA que lo haga todo",30)
c.d.line([R(x+18),R(y-11),R(x+w*0.55),R(y-9),R(x+w+4),R(y-12)],fill="#24387a",width=R(2.5),joint="curve")
y+=lin*1.25
mano((cx1-200,y),"Atentamente,",30); y+=lin
mano((cx1-200,y),"El Equipo",34,peso=650)
# árbol grande escalonado
cell=36; gap=4; st=cell+gap
filas=[1,3,5,3,5,7,5,7,9]
tx=(cx1+X1-70)/2; top=py0+92
for r,n in enumerate(filas):
    for k in range(n):
        xx=tx-(n*st-gap)/2+k*st; yy=top+r*st
        c.rect(xx,yy,xx+cell,yy+cell,VERDE2 if (r+k)%2 else VERDE1,r=4)
sx=tx-cell/2; sy=top-st
c.rect(sx,sy,sx+cell,sy+cell,ORO,r=4)
c.d.polygon([(R(tx),R(sy-16)),(R(tx-8),R(sy-2)),(R(tx+8),R(sy-2))],fill=ORO)
random.seed(11)
cols=[ROJO,ORO,AMB]
for r,n in enumerate(filas):
    if r==0: continue
    ks=random.sample(range(n),max(1,n//3))
    for i,k in enumerate(ks):
        xx=tx-(n*st-gap)/2+k*st+cell/2; yy=top+r*st+cell/2
        col=cols[(r+i)%3]
        c.d.ellipse([R(xx-9),R(yy-9),R(xx+9),R(yy+9)],fill=col)
        c.d.ellipse([R(xx-4),R(yy-5),R(xx-1),R(yy-2)],fill="#ffffff")
    for k in random.sample(range(n),max(1,n//2)):
        xx=tx-(n*st-gap)/2+k*st+cell-7; yy=top+r*st+7
        c.d.ellipse([R(xx-3),R(yy-3),R(xx+3),R(yy+3)],fill="#f3dc8a")
ty=top+len(filas)*st
c.rect(tx-cell/2,ty,tx+cell/2,ty+cell*0.8,"#4a3b2a",r=3)
def regalo(x,y,w,h,col,cin):
    c.rect(x,y,x+w,y+h,col,r=4); c.rect(x+w/2-4,y,x+w/2+4,y+h,cin); c.rect(x,y+h/2-4,x+w,y+h/2+4,cin)
    c.d.ellipse([R(x+w/2-11),R(y-9),R(x+w/2-1),R(y+1)],outline=cin,width=R(3)); c.d.ellipse([R(x+w/2+1),R(y-9),R(x+w/2+11),R(y+1)],outline=cin,width=R(3))
gy=ty+cell*0.8
regalo(tx-cell/2-96,gy-40,70,40,ROJO,ORO)
regalo(tx+cell/2+22,gy-34,58,34,AMB,NIEVE)
regalo(tx+cell/2+90,gy-26,42,26,ORO,ROJO)
c.line(cx1+24,gy,X1-96,gy,fill="#3a4556",width=2)
c.text((X1-70,Y1-46),"~ Iker Pereira Lladó","m",20,MUT,"rm")
c.save(sys.argv[1])
