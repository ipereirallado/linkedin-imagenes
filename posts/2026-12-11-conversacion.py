import sys
from pantalla import *
c=Canvas()
c.card(60,90,1140,1065)
c.d.ellipse([R(100),R(122),R(118),R(140)],fill="#ff5f57"); c.d.ellipse([R(128),R(122),R(146),R(140)],fill="#febc2e"); c.d.ellipse([R(156),R(122),R(174),R(140)],fill="#28c840")
c.text((600,131),"Calendario","sb",26,TXT,"mm")
c.line(60,165,1140,165)
c.text((100,200),"Mi semana","b",46,TXT)
c.text((100,268),"Del 14 al 18 de diciembre","m",27,SUB)
c.line(60,325,1140,325)
rows=[("Lun 10:00","Llamada con Marta · 5 min","Cancelada: lo hizo la IA","x"),
      ("Lun 10:30","Propuesta para el cliente","Lista en 20 min","ok"),
      ("Mar 12:00","Llamada con Luis · 5 min","Cancelada: lo hizo la IA","x"),
      ("Mié 09:30","Plan de enero del área","Listo en 15 min","ok"),
      ("Jue 16:00","Reunión: ¿por qué cada uno ha ido por su lado?","2 horas","z")]
y=345; rh=128
for d,t,st,k in rows:
    if k=="z":
        c.rect(84,y+4,1116,y+170,"#3a3220",r=14,outline=AMB,width=2)
    c.text((110,y+26),d,"sb",26,MUT if k=="x" else SUB)
    tc=MUT if k=="x" else ("#f3e3c3" if k=="z" else TXT)
    lines=c.wrap(t,"sb",31,700)
    for j,l in enumerate(lines):
        c.text((300,y+22+j*42),l,"sb",31,tc)
        if k=="x":
            ww=c.tw(l,"sb",31); c.line(300,y+42+j*42,300+ww,y+42+j*42,MUT,3)
    sc={"x":MUT,"ok":GRN,"z":AMB}[k]
    c.text((300,y+22+len(lines)*42+6),st,"m",25,sc)
    if k!="z": c.line(84,y+rh,1116,y+rh,LINE,1)
    y+=rh
c.save(sys.argv[1])
