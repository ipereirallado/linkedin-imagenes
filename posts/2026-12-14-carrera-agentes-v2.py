import sys
from pantalla import *
c=Canvas()
c.card(60,70,1140,1130)
# hora y fecha
c.text((600,160),"10:00","b",92,TXT,"mm")
c.text((600,238),"lunes, 14 de diciembre","m",28,SUB,"mm")
VIO="#8b5cf6"
rows=[("A",BLU,"Agente 1","¿Te escribo ese correo?"),
      ("B",VIO,"Agente 2","Ya está escrito. ¿Lo envío?"),
      ("A",BLU,"Agente 1","Vuelo 12 € más barato. ¿Reservo?"),
      ("B",VIO,"Agente 2","Yo te hago la compra"),
      ("A",BLU,"Agente 1","¡No! La compra la hago yo")]
y=290; h=122
for k,col,who,msg in rows:
    c.rect(96,y,1104,y+h-16,"#23272f",r=22)
    c.rect(122,y+25,182,y+85,col,r=16)
    c.text((152,y+55),"1" if k=="A" else "2","b",30,"#ffffff","mm")
    c.text((210,y+20),who,"sb",22,SUB)
    c.text((1076,y+20),"ahora","r",22,MUT,"ra")
    c.text((210,y+54),msg,"sb",32,TXT)
    y+=h
y+=16
c.rect(96,y,1104,y+172,"#2a2316",r=22,outline=AMB,width=3)
c.text((132,y+26),"Recordatorio","sb",22,AMB)
c.text((132,y+64),"Decidir si entras en la carrera","b",36,TXT)
c.text((132,y+120),"Aplazado 3 veces","m",24,SUB)
c.save(sys.argv[1])
