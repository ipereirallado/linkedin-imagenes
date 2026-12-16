import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__file__),'..','plantilla'))
from pantalla import *
c=Canvas()
c.card(60,110,1140,1090)
c.text((100,150),"Factura","b",44)
c.text((1100,158),"Nº 2026-0312","m",22,SUB,"ra")
c.text((100,212),"Soluciones IA Avanzadas · Cuota mensual","r",24,SUB)
y=275
c.text((100,y),"CONCEPTO","sb",19,MUT); c.text((1100,y),"IMPORTE","sb",19,MUT,"ra")
y=310
c.line(100,y,1100,y)
c.text((100,y+34),"Herramienta de IA a medida","sb",30,TXT)
c.text((100,y+78),"Solución inteligente de última generación","r",22,SUB)
c.text((1100,y+52),"1.500,00 €","sb",30,TXT,"rm")
y+=125
c.line(100,y,1100,y)
# detalle en ámbar
c.rect(100,y+30,1100,y+190,"#1f1a10",r=16,outline=AMB,width=2)
c.text((130,y+58),"INCLUYE","sb",19,AMB)
c.text((130,y+95),"1 prompt","b",34,TXT)
c.text((130,y+145),"\"Actúa como experto en...\"","m",26,SUB)
y+=225
rows=[("Entender cómo trabaja tu equipo","No incluido"),
      ("Conexión con tus datos reales","No incluido"),
      ("Mantenimiento cuando algo cambie","No incluido")]
for name,st in rows:
    c.line(100,y,1100,y)
    c.text((100,y+42),name,"m",25,TXT,"lm")
    c.d.ellipse([R(870),R(y+35),R(884),R(y+49)],fill=RED)
    c.text((1100,y+42),st,"sb",24,RED,"rm")
    y+=84
c.line(100,y,1100,y)
c.rect(100,y+28,1100,y+100,"#14171c",r=14,outline=LINE,width=2)
c.text((130,y+64),"Total al mes","sb",28,TXT,"lm")
c.text((1070,y+64),"1.500,00 €","b",32,TXT,"rm")
c.save(sys.argv[1])
