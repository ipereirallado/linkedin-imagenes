import sys
from pantalla import *
c=Canvas()
c.card(60,110,1140,1090)
c.d.ellipse([R(100),R(142),R(118),R(160)],fill="#ff5f57"); c.d.ellipse([R(128),R(142),R(146),R(160)],fill="#febc2e"); c.d.ellipse([R(156),R(142),R(174),R(160)],fill="#28c840")
c.text((600,151),"Clientes","sb",26,TXT,"mm")
c.line(60,185,1140,185)
c.text((100,222),"Ficha de cliente","b",46,TXT)
c.text((100,292),"Cliente 1047","m",27,SUB)
c.line(60,350,1140,350)
rows=[("Condiciones de pago","Estándar"),
      ("Dirección de facturación","La principal"),
      ("Tipo de cliente","Normal")]
y=360; rh=84
for k,v in rows:
    cy=y+rh/2
    c.text((110,cy),k,"m",28,SUB,"lm")
    c.text((1090,cy),v,"sb",29,TXT,"rm")
    c.line(84,y+rh,1116,y+rh,LINE,1)
    y+=rh
y+=30
# campo Observaciones, desbordado
bx0,bx1=84,1116; by0=y; by1=y+300
c.rect(bx0,by0,bx1,by1,"#3a3220",r=14,outline=AMB,width=2)
c.text((110,by0+40),"Observaciones","sb",29,"#f3e3c3","lm")
txt=("Paga a 90 días, no a 30. La factura va a otra dirección (pedírsela a Luis). "
     "Es cliente especial desde 2022. No llamar los lunes. Descuento acordado por correo. "
     "Ojo con los pedidos de más de 50 unidades. Ver también la ficha antigua.")
ly=by0+92
for ln in c.wrap(txt,"m",29,bx1-bx0-52):
    c.text((110,ly),ln,"m",29,"#eadcbe","lm"); ly+=44
y=by1+48
c.text((100,y),"Se puede filtrar o contar","m",27,SUB)
c.text((1100,y),"No","sb",27,RED,"ra")
c.save(sys.argv[1])
