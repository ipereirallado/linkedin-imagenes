"""Base del estilo nuevo (dic 2026): ventana con botones de Mac, etiqueta '01 | TEMA', título, subtítulo, cierre IDEA CLAVE y firma."""
import sys; sys.path.insert(0,'/home/claude/linkedin-imagenes/plantilla'); sys.path.insert(0,'/home/claude/pruebas-img')
from pantalla import *
from cita import cita, paso, etiqueta, MONO
from PIL import ImageFont
AMB="#4f6f99"; CARDBG="#0f151d"; BAR="#161d27"; LINE2="#242d39"; PATTY="#203552"; SUB="#9ea8b6"; MUT="#728090"; LIGHT="#e9ebef"
PANEL="#141c26"; PANEL2="#1a2431"; BORDE="#2a3544"
X0,Y0,X1,Y1=60,90,1140,1110; L=X0+70
def ventana(num,tag,t1,t2,sub):
    c=Canvas()
    c.card(X0,Y0,X1,Y1,fill=CARDBG,outline=LINE2)
    c.d.rounded_rectangle([R(X0),R(Y0),R(X1),R(Y0+56)],radius=R(28),fill=BAR,corners=(True,True,False,False))
    c.line(X0,Y0+56,X1,Y0+56,fill=LINE2)
    for i,col in enumerate(["#ff5f57","#febc2e","#28c840"]):
        cx=X0+34+i*28; c.d.ellipse([R(cx-8),R(Y0+20),R(cx+8),R(Y0+36)],fill=col)
    c.text(((X0+X1)/2,Y0+28),tag,"sb",18,MUT,"mm")
    etiqueta(c,R,L,Y0+112,num,tag,AMB)
    c.text((L,Y0+150),t1,"b",52,TXT)
    c.text((L,Y0+214),t2,"b",52,AMB)
    c.text((L,Y0+294),sub,"r",26,SUB)
    return c
def cierre(c,frase,size=30):
    cita(c,R,L,Y1-130,frase,AMB,size=size)
    c.text((X1-70,Y1-46),"~ Iker Pereira Lladó","m",20,MUT,"rm")
def persona(c,x,y,col=LIGHT,k=1.0):
    c.d.ellipse([R(x-9*k),R(y-34*k),R(x+9*k),R(y-16*k)],fill=col)
    c.d.rounded_rectangle([R(x-12*k),R(y-12*k),R(x+12*k),R(y+16*k)],radius=R(7*k),fill=col)
def mono(c,xy,t,size,col,anchor="lm"):
    c.d.text((R(xy[0]),R(xy[1])),t,font=ImageFont.truetype(MONO,int(size*2)),fill=col,anchor=anchor)
def puntos(c,x0,y0,x1,y1,col,gap=10,r=2.2):
    import math; d=math.hypot(x1-x0,y1-y0); n=int(d//gap)
    for k in range(n+1):
        f=k/max(n,1); x=x0+(x1-x0)*f; y=y0+(y1-y0)*f
        c.d.ellipse([R(x-r),R(y-r),R(x+r),R(y+r)],fill=col)
def flecha(c,x,y,arriba,col,s=1.0):
    if arriba: pts=[(x,y-40*s),(x-30*s,y),(x-11*s,y),(x-11*s,y+38*s),(x+11*s,y+38*s),(x+11*s,y),(x+30*s,y)]
    else: pts=[(x,y+40*s),(x-30*s,y),(x-11*s,y),(x-11*s,y-38*s),(x+11*s,y-38*s),(x+11*s,y),(x+30*s,y)]
    c.d.polygon([(R(a),R(b)) for a,b in pts],fill=col)
