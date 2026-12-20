# Cierre "IDEA CLAVE" al estilo de la web de dlever: comillas hechas de cuadraditos translúcidos
# detrás, etiqueta en mono espaciada y la frase en cursiva.
from PIL import ImageFont
MONO="/home/claude/fonts-geist/GeistMono-1.4.01/otf/GeistMono-Regular.otf"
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
    """Etiqueta de sección al estilo de la web: '01 | TEXTO' en mono, número azul y texto espaciado."""
    S=2
    fm=ImageFont.truetype(MONO.replace("Regular","Medium"),int(size*S))
    n=f"{num:02d}"
    c.d.text((R(x),R(y)),n,font=fm,fill=acc,anchor="lm")
    bx=x+fm.getlength(n)/S+11
    c.d.line([R(bx),R(y-size*0.6),R(bx),R(y+size*0.6)],fill=bar,width=R(1.5))
    lx=bx+12; step=size*0.6+4.5
    for ch in texto:
        c.d.text((R(lx),R(y)),ch,font=fm,fill=sub,anchor="lm"); lx+=step
