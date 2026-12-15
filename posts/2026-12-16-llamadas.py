import sys
from pantalla import *
c=Canvas()
c.card(60,110,1140,1090)
c.d.ellipse([R(100),R(142),R(118),R(160)],fill="#ff5f57"); c.d.ellipse([R(128),R(142),R(146),R(160)],fill="#febc2e"); c.d.ellipse([R(156),R(142),R(174),R(160)],fill="#28c840")
c.text((600,151),"Centralita","sb",26,TXT,"mm")
c.line(60,185,1140,185)
c.text((100,222),"Llamadas en cola","b",46,TXT)
c.text((100,292),"Tiempo máximo de espera: 3:00","m",27,SUB)
c.line(60,350,1140,350)
rows=[("¿Dónde está lo mío?","1:12",TXT,SUB),
      ("¿Dónde está lo mío?","2:05",TXT,SUB),
      ("¿Por qué me han cobrado esto?","3:20",AMB,AMB),
      ("¿Dónde está lo mío?","3:48",AMB,AMB),
      ("¿Me confirmáis que ha llegado?","4:31",RED,RED),
      ("¿Dónde está lo mío?","5:07",RED,RED)]
y=368; rh=104
for k,t,cm,ct in rows:
    cy=y+rh/2
    if ct!=SUB:
        c.rect(84,y+8,1116,y+rh-8,"#2a2418" if ct==AMB else "#2d1a1c",r=14)
    c.text((116,cy),k,"m",31,cm,"lm")
    c.text((1084,cy),t,"b",34,ct,"rm")
    y+=rh
c.line(60,y+8,1140,y+8)
c.text((100,y+52),"Llamadas fuera de plazo","m",27,SUB)
c.text((1100,y+52),"4 de 6","b",30,RED,"ra")
c.save(sys.argv[1])
