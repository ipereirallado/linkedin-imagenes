import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilo-nuevo"))
from estilo import *
c=ventana("DATOS","¿Cuántos clientes activos?","Depende de a quién preguntes.","Tres áreas, tres definiciones y tres cifras distintas.",num=3)
py0,py1=Y0+375,Y0+745
c.rect(L,py0,X1-70,py1,PANEL,r=18,outline=BORDE,width=2)
mono(c,(L+26,py0+34),"UNA PALABRA",16,SUB)
mono(c,(L+450,py0+34),"TRES SIGNIFICADOS",16,SUB)
# píldora origen
cy=(py0+py1)/2+12
px0,px1=L+30,L+262
c.rect(px0,cy-30,px1,cy+30,PANEL2,r=30,outline=BORDE,width=2)
c.text(((px0+px1)/2,cy),"\u201cCliente activo\u201d","sb",23,TXT,"mm")
# nodo
nx=L+340
c.d.ellipse([R(nx-22),R(cy-22),R(nx+22),R(cy+22)],fill="#18243a",outline=AMB,width=R(2))
c.d.ellipse([R(nx-7),R(cy-7),R(nx+7),R(cy+7)],fill=AMB)
puntos(c,px1+6,cy,nx-26,cy,"#4a5566",gap=9,r=1.8)
filas=[("Comercial","Ha comprado este año",165,"#3f8f7a"),("Finanzas","Ha pagado este trimestre",105,"#8a7a4a"),("Atención al cliente","Ha llamado este mes",50,"#6f5f9a")]
bx0=L+450; bw=X1-70-30-bx0
for i,(area,defi,bl,col) in enumerate(filas):
    by=py0+82+i*92
    c.rect(bx0,by,bx0+bw,by+76,PANEL2,r=12,outline=BORDE,width=2)
    c.text((bx0+22,by+24),area,"sb",21,TXT,"lm")
    c.text((bx0+22,by+52),defi,"r",18,SUB,"lm")
    c.rect(bx0+bw-22-bl,by+30,bx0+bw-22,by+46,col,r=8)
    # rama de puntos desde el nodo
    import math
    ex,ey=bx0-4,by+38
    pts=[(nx+24+(ex-nx-24)*t, cy+(ey-cy)*(3*t*t-2*t*t*t)) for t in [k/40 for k in range(41)]]
    for k,(x,y) in enumerate(pts):
        if k%2==0: c.d.ellipse([R(x-1.8),R(y-1.8),R(x+1.8),R(y+1.8)],fill=col)
cierre(c,"Antes de pintar el gráfico, hay que acordar la palabra.",28)
c.save(sys.argv[1])
