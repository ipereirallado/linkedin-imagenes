import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import *
c=ventana("IA Y EQUIPOS","La IA aplasta la","ejecución.","De ejecutores a orquestadores.")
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
cierre(c,"El valor se va a planificar y a entregar.")
c.save(sys.argv[1])
