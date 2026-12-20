"""Base del estilo nuevo (dic 2026): ventana con botones de Mac, etiqueta '01 | TEMA', título, subtítulo, cierre IDEA CLAVE y firma."""
import sys, os
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.dirname(AQUI)
sys.path.insert(0,os.path.join(RAIZ,'plantilla'))
from pantalla import *
from PIL import ImageFont
# --- piezas de la web: cita/IDEA CLAVE, pasos "01 | Título" y etiqueta ---
# Cierre "IDEA CLAVE" al estilo de la web de dlever: comillas hechas de cuadraditos translúcidos
# detrás, etiqueta en mono espaciada y la frase en cursiva.

MONO=os.path.join(RAIZ,"fuentes","GeistMono-Regular.otf")
QUOTE=["XX.XX",
       "XX.XX",
       ".X..X",
       "X..X."]
def cita(c,R,x,y,texto,acc,col="#eceef2",size=30,label="IDEA CLAVE",cell=24,gap=6,pix="#18223a",sub="#9ea8b6",mut="#4a5566"):
    S=2
    # cuadraditos detrás, a la izquierda y por encima de la frase
    ly=y-58
    ox,oy=x-14,ly-34
    for r,row in enumerate(QUOTE):
        for k,ch in enumerate(row):
            if ch=="X":
                X=ox+k*(cell+gap); Y=oy+r*(cell+gap)
                c.d.rectangle([R(X),R(Y),R(X+cell),R(Y+cell)],fill=pix)
    fq=ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf",int(44*S))
    fm=ImageFont.truetype(MONO,int(17*S))
    fi=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf",int(size*S))
    c.d.text((R(x),R(ly+8)),"\u201d",font=fq,fill=acc,anchor="lm")
    c.d.line([R(x+30),R(ly-11),R(x+30),R(ly+11)],fill=mut,width=R(2))
    lx=x+46
    for ch in label:
        c.d.text((R(lx),R(ly)),ch,font=fm,fill=sub,anchor="lm"); lx+=13.5
    c.d.text((R(x),R(y)),texto,font=fi,fill=col,anchor="lm")

def paso(c,R,x,y,num,titulo,acc,col="#eceef2",size=23,bar="#3a4656"):
    """Etiqueta numerada al estilo de la web: '01 | Título' (número en mono azul, barrita fina, título)."""
    S=2
    fm=ImageFont.truetype(MONO.replace("Regular","Medium"),int(size*0.82*S))
    ft=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",int(size*S))
    n=f"{num:02d}"
    c.d.text((R(x),R(y)),n,font=fm,fill=acc,anchor="lm")
    w=fm.getlength(n)/S
    bx=x+w+10
    c.d.line([R(bx),R(y-size*0.55),R(bx),R(y+size*0.55)],fill=bar,width=R(1.5))
    c.d.text((R(bx+11),R(y)),titulo,font=ft,fill=col,anchor="lm")

def etiqueta(c,R,x,y,num,texto,acc,sub="#9ea8b6",bar="#3a4656",size=17):
    """Etiqueta de sección al estilo de la web: texto en mono espaciado. Desde el 20/12/2026, sin número (num=None)."""
    S=2
    fm=ImageFont.truetype(MONO.replace("Regular","Medium"),int(size*S))
    lx=x
    if num is not None:
        n=f"{num:02d}"
        c.d.text((R(x),R(y)),n,font=fm,fill=acc,anchor="lm")
        bx=x+fm.getlength(n)/S+11
        c.d.line([R(bx),R(y-size*0.6),R(bx),R(y+size*0.6)],fill=bar,width=R(1.5))
        lx=bx+12
    step=size*0.6+4.5
    for ch in texto:
        c.d.text((R(lx),R(y)),ch,font=fm,fill=sub,anchor="lm"); lx+=step

# --- base de la ventana ---
AMB="#4f6f99"; CARDBG="#0f151d"; BAR="#161d27"; LINE2="#242d39"; PATTY="#203552"; SUB="#9ea8b6"; MUT="#728090"; LIGHT="#e9ebef"
PANEL="#141c26"; PANEL2="#1a2431"; BORDE="#2a3544"
X0,Y0,X1,Y1=60,90,1140,1110; L=X0+70
def ventana(tag,t1,t2,sub,num=None):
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

MANO=os.path.join(RAIZ,"fuentes","Caveat-wght.ttf")  # letra a mano (boli), para cartas o notas
