import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilo-nuevo"))
from estilo import *
c=ventana("IA Y EQUIPOS","Buena para mi bolsillo.","Mala para el de los demás.","Así ven la IA casi medio millón de sus usuarios.",num=1)
py0,py1=Y0+375,Y0+745; w=455; gx=[L,L+w+30]
for i,(x) in enumerate(gx):
    c.rect(x,py0,x+w,py1,PANEL,r=18,outline=BORDE,width=2)
# panel 1: yo
x=gx[0]; cx=x+w/2
mono(c,(x+26,py0+34),"PARA MÍ",16,SUB)
c.d.ellipse([R(cx-95),R(py0+95),R(cx+95),R(py0+285)],fill="#18243a")
persona(c,cx-28,py0+205,LIGHT,1.7)
flecha(c,cx+52,py0+185,True,AMB,1.15)
c.text((cx,py1-44),"Me beneficia","sb",24,TXT,"mm")
# panel 2: los demás
x=gx[1]; cx=x+w/2
mono(c,(x+26,py0+34),"PARA LOS DEMÁS",16,SUB)
for dx in (-90,-30,30):
    persona(c,cx+dx-10,py0+205,"#4a5566",1.35)
flecha(c,cx+95,py0+190,False,"#5b6676",1.15)
c.text((cx,py1-44),"Igual les perjudica","sb",24,SUB,"mm")
cierre(c,"Se avanza hablando de tareas, no de la IA de los demás.",28)
c.save(sys.argv[1])
