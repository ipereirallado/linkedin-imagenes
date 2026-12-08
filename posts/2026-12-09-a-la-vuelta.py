import sys
from pantalla import *
c=Canvas()
c.card(60,110,1140,1090)
c.d.ellipse([R(100),R(142),R(118),R(160)],fill="#ff5f57"); c.d.ellipse([R(128),R(142),R(146),R(160)],fill="#febc2e"); c.d.ellipse([R(156),R(142),R(174),R(160)],fill="#28c840")
c.text((600,151),"Tareas","sb",26,TXT,"mm")
c.line(60,185,1140,185)
c.text((100,222),"Pendientes para enero","b",46,TXT)
c.text((100,292),"Lista del equipo · Última edición: 22/12","m",27,SUB)
c.line(60,350,1140,350)
# cabecera
c.text((110,385),"Tema","sb",24,MUT,"lm")
c.text((700,385),"Quién","sb",24,MUT,"lm")
c.text((1090,385),"Cuándo","sb",24,MUT,"rm")
c.line(84,415,1116,415,LINE,1)
rows=[("Permisos del sistema nuevo","—","A la vuelta"),
      ("Lo que dijo riesgos","—","Después de Reyes"),
      ("Informe de cierre v3","¿Alguien?","En enero"),
      ("Migrar la Hoja37","—","Cuando se pueda"),
      ("Lo de proveedores","Todos","A la vuelta"),
      ("Eso que hablamos en la comida","—","Ya veremos")]
y=415; rh=84
for t,q,cu in rows:
    cy=y+rh/2
    c.text((110,cy),t,"m",28,TXT,"lm")
    c.text((700,cy),q,"m",28,SUB,"lm")
    c.text((1090,cy),cu,"sb",28,AMB,"rm")
    c.line(84,y+rh,1116,y+rh,LINE,1)
    y+=rh
y+=50
c.text((100,y),"Con responsable y fecha","m",28,SUB)
c.text((1100,y),"0 de 6","sb",28,RED,"ra")
c.save(sys.argv[1])
