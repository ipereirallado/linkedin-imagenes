import sys
from pantalla import *
c=Canvas()
c.card(60,110,1140,1090)
c.d.ellipse([R(100),R(142),R(118),R(160)],fill="#ff5f57"); c.d.ellipse([R(128),R(142),R(146),R(160)],fill="#febc2e"); c.d.ellipse([R(156),R(142),R(174),R(160)],fill="#28c840")
c.text((600,151),"Procesos · Finanzas","sb",26,TXT,"mm")
c.line(60,185,1140,185)
c.text((100,222),"Cierre de mes","b",46,TXT)
c.text((100,292),"Cómo se hace, según quién lo hace","m",27,SUB)
c.line(60,350,1140,350)
c.text((110,382),"Quién","sb",22,MUT)
c.text((330,382),"Pasos","sb",22,MUT)
c.text((500,382),"Herramienta","sb",22,MUT)
c.text((1090,382),"Tarda","sb",22,MUT,"ra")
rows=[("Marta","12","cierre_v3.xlsx","2 días"),
      ("Luis","8","cierre_FINAL.xlsx","1 día"),
      ("Ana","15","Su macro","3 días")]
y=420; rh=112
for n,p,h,t in rows:
    c.text((110,y+rh/2),n,"sb",31,TXT,"lm")
    c.text((330,y+rh/2),p,"m",31,TXT,"lm")
    c.text((500,y+rh/2),h,"m",29,SUB,"lm")
    pw=c.tw(t,"sb",25)+40
    c.rect(1090-pw,y+rh/2-26,1090,y+rh/2+26,"#262a32",r=26,outline=LINE,width=2)
    c.text((1090-pw/2,y+rh/2),t,"sb",25,TXT,"mm")
    c.line(84,y+rh,1116,y+rh,LINE,1)
    y+=rh
y+=40
c.rect(84,y,1116,y+120,"#3a3220",r=14,outline=AMB,width=2)
c.text((110,y+42),"Versión oficial del proceso","sb",29,"#f3e3c3","lm")
c.text((110,y+84),"Sin acordar","m",26,AMB,"lm")
y+=170
c.text((100,y),"Resultado del cierre","m",25,SUB)
c.text((1100,y),"Sale, cada mes de una forma","sb",25,SUB,"ra")
c.save(sys.argv[1])
