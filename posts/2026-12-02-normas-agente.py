from pantalla import *
import sys
c=Canvas()
c.card(60,90,1140,1110)
# barra de título
c.d.ellipse([R(100),R(122),R(118),R(140)],fill="#ff5f57"); c.d.ellipse([R(128),R(122),R(146),R(140)],fill="#febc2e"); c.d.ellipse([R(156),R(122),R(174),R(140)],fill="#28c840")
c.text((620,131),"Asistente de IA · Tarea: informe mensual","sb",26,TXT,"mm")
c.line(60,165,1140,165)
# estado de la tarea
c.d.ellipse([R(104),R(197),R(124),R(217)],fill=GRN)
c.text((140,207),"Trabajando sin parar desde hace 3 h 12 min","m",24,SUB,"lm")
# cabecera de la lista
c.text((100,275),"Mis normas para esta tarea","b",38,TXT,"lm")
c.rect(915,252,1100,298,"#3a3220",r=23,outline=AMB,width=2)
c.text((1007,275),"14 activas","sb",23,AMB,"mm")
rows=[("09:02","No tocar la columna B, por si acaso"),
      ("09:47","Confirmar antes de guardar nada"),
      ("10:15","No usar la palabra \"urgente\""),
      ("10:58","Revisar dos veces lo ya revisado"),
      ("11:31","Ningún archivo nuevo sin visto bueno"),
      ("12:04","Pedir visto bueno al visto bueno")]
y=325; rh=80
for t,r in rows:
    c.rect(100,y,1100,y+rh-14,"#20242b",r=14,outline=LINE,width=1)
    c.text((130,y+(rh-14)/2),t,"m",24,MUT,"lm")
    c.text((240,y+(rh-14)/2),r,"sb",28,TXT,"lm")
    y+=rh
c.text((130,y+14),"+ 8 normas más","m",24,SUB,"lm")
# aviso ámbar
ay=y+48
c.rect(100,ay,1100,ay+110,"#3a3220",r=14,outline=AMB,width=2)
c.text((130,ay+36),"Añadidas por: el propio asistente","sb",26,AMB,"lm")
c.text((130,ay+76),"Revisadas por alguien: 0","r",25,"#f3e3c3","lm")
# caja de mensaje
c.rect(100,1010,1100,1075,"#14171c",r=32,outline=LINE,width=2)
c.text((140,1042),"Escribe un mensaje…","r",24,MUT,"lm")
c.d.ellipse([R(1040),R(1020),R(1086),R(1066)],fill=BLU)
c.text((1063,1043),"↑","b",26,TXT,"mm")
c.save(sys.argv[1])
