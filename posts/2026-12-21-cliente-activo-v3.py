import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilo-nuevo"))
from estilo import *
c=ventana("DATOS","¿Cuántos clientes activos?","Depende de a quién preguntes.","Tres áreas, tres definiciones y tres cifras distintas.",num=3)
py0,py1=Y0+375,Y0+745
c.rect(L,py0,X1-70,py1,PANEL,r=18,outline=BORDE,width=2)
mid=(L+X1-70)/2
# pregunta arriba
qw=430; c.rect(mid-qw/2,py0+26,mid+qw/2,py0+76,"#1f2c3d",r=25,outline=AMB,width=2)
c.text((mid,py0+51),"¿Cuántos clientes activos tenemos?","sb",20,TXT,"mm")
gente=[("COMERCIAL","Compró este año","1.200","#3f8f7a"),("FINANZAS","Pagó este trimestre","850","#a08a4a"),("ATENCIÓN AL CLIENTE","Llamó este mes","300","#7a6aa8")]
cols=[L+150, mid, X1-70-150]
for (rol,defi,num,col),x in zip(gente,cols):
    by=py0+100
    # bocadillo con el número
    bw=150; c.rect(x-bw/2,by,x+bw/2,by+66,PANEL2,r=16,outline=col,width=2)
    c.d.polygon([(R(x-12),R(by+66)),(R(x+12),R(by+66)),(R(x),R(by+84))],fill=PANEL2)
    c.d.line([R(x-12),R(by+66),R(x),R(by+84),R(x+12),R(by+66)],fill=col,width=R(2))
    c.d.line([R(x-11),R(by+66),R(x+11),R(by+66)],fill=PANEL2,width=R(3))
    c.text((x,by+34),num,"b",34,TXT,"mm")
    persona(c,x,py0+272,LIGHT,2.0)
    c.d.rounded_rectangle([R(x-24),R(py0+288),R(x+24),R(py0+294)],radius=R(3),fill=col)
    mono(c,(x,py0+322),rol,15,SUB,"mm")
    c.text((x,py0+347),defi,"r",18,MUT,"mm")
cierre(c,"Antes de pintar el gráfico, hay que acordar la palabra.",28)
c.save(sys.argv[1])
