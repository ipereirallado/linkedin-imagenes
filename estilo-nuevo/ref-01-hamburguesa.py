import sys; import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','plantilla'))
from pantalla import *
import os
AMB="#4f6f99"; CARDBG="#0f151d"; BAR="#161d27"; LINE2="#242d39"; PATTY="#203552"; SUB="#9ea8b6"; MUT="#728090"
c=Canvas()
X0,Y0,X1,Y1=60,90,1140,1110
c.card(X0,Y0,X1,Y1,fill=CARDBG,outline=LINE2)
# barra de ventana tipo mac
c.d.rounded_rectangle([R(X0),R(Y0),R(X1),R(Y0+56)],radius=R(28),fill=BAR,corners=(True,True,False,False))
c.line(X0,Y0+56,X1,Y0+56,fill=LINE2)
for i,col in enumerate(["#ff5f57","#febc2e","#28c840"]):
    cx=X0+34+i*28; c.d.ellipse([R(cx-8),R(Y0+20),R(cx+8),R(Y0+36)],fill=col)
L=X0+70
c.text(((X0+X1)/2,Y0+28),"IA Y EQUIPOS","sb",18,MUT,"mm")
c.text((L,Y0+110),"IA Y EQUIPOS","sb",20,MUT)
c.text((L,Y0+150),"La IA aplasta la","b",56,TXT)
c.text((L,Y0+218),"ejecución.","b",56,AMB)
c.text((L,Y0+300),"De ejecutores a orquestadores.","r",28,SUB)
def bun(x0,y0,x1,y1,label,size,top=True):
    c.d.rounded_rectangle([R(x0),R(y0),R(x1),R(y1)],radius=R(min(70,(y1-y0))),fill="#e9ebef",
        corners=(True,True,False,False) if top else (False,False,True,True))
    c.text(((x0+x1)/2,(y0+y1)/2+4),label,"sb",size,"#14161b","mm")
def patty(x0,y0,x1,y1,label,fill,size,col=TXT):
    c.rect(x0,y0,x1,y1,fill,r=min(22,(y1-y0)/2))
    if label: c.text(((x0+x1)/2,(y0+y1)/2),label,"sb",size,col,"mm")
# antes
ax0,ax1=170,480; y=520
c.text(((ax0+ax1)/2,y),"ANTES","sb",22,SUB,"mm")
bun(ax0+20,y+40,ax1-20,y+95,"Planificar",22)
patty(ax0,y+108,ax1,y+228,"Ejecutar",PATTY,30)
bun(ax0+20,y+241,ax1-20,y+286,"Entregar",22,top=False)
c.text(((ax0+ax1)/2,y+325),"El grueso era ejecutar","r",22,SUB,"mm")
# con IA
bx0,bx1=640,1030
c.text(((bx0+bx1)/2,y),"CON IA","sb",22,AMB,"mm")
bun(bx0+10,y+30,bx1-10,y+150,"Planificar",30)
patty(bx0,y+166,bx1,y+184,None,AMB,0)
bun(bx0+10,y+200,bx1-10,y+286,"Entregar",30,top=False)
c.text(((bx0+bx1)/2,y+325),"Ejecutar, aplastado","sb",22,AMB,"mm")
# conclusión
yb=Y1-150
c.rect(L,yb-3,L+50,yb+3,AMB)
c.text((L+72,yb),"El valor se va a planificar y a entregar.","sb",30,TXT,"lm")

c.text((X1-70,Y1-46),"~ Iker Pereira Lladó","m",20,MUT,"rm")
c.save(sys.argv[1])
