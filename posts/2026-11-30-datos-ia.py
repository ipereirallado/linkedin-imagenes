from pantalla import *
import sys
c=Canvas()
c.card(60,90,1140,1110)
# barra de título
c.d.ellipse([R(100),R(122),R(118),R(140)],fill="#ff5f57"); c.d.ellipse([R(128),R(122),R(146),R(140)],fill="#febc2e"); c.d.ellipse([R(156),R(122),R(174),R(140)],fill="#28c840")
c.text((620,131),"datos_para_la_IA_v4_REVISAR.xlsx","sb",26,TXT,"mm")
c.line(60,165,1140,165)
# aviso verde: la caja fuerte ya está
c.rect(100,190,1100,262,"#16291f",r=12,outline=GRN,width=2)
c.d.ellipse([R(128),R(214),R(152),R(238)],fill=GRN)
c.text((176,226),"Modo privado activado. Ya puedes usar tus datos.","sb",25,"#c9f2dc","lm")
# tabla
xs=[100,160,520,800,1100]
cols=["","A","B","C"]
gy0=290; hh=44; rh=68
rows=[["1","Dato","¿Puede entrar?","¿Quién decide?"],
      ["2","Nóminas","Pendiente","Por asignar"],
      ["3","Contratos de clientes","Depende","Por asignar"],
      ["4","Correo de soporte","De todo un poco","Nadie lo sabe"],
      ["5","Fichas de clientes","Pendiente","Por asignar"],
      ["6","Informe de ventas","Sí (creo)","Por asignar"],
      ["7","Actas del comité","Mejor no","Por asignar"]]
for i in range(4):
    c.rect(xs[i],gy0,xs[i+1],gy0+hh,"#22262e")
    c.text(((xs[i]+xs[i+1])/2,gy0+hh/2),cols[i],"sb",20,MUT,"mm")
y=gy0+hh
for r,row in enumerate(rows):
    for i in range(4):
        fill="#22262e" if i==0 else ("#1f2329" if r==0 else CARD)
        c.rect(xs[i],y,xs[i+1],y+rh,fill)
        t=row[i]; col=TXT; w="sb" if r==0 else "r"
        if r>0 and i==2:
            col=AMB; w="sb"
        if r>0 and i==3: col=SUB
        if i==0: col=MUT
        if i==0:
            c.text(((xs[i]+xs[i+1])/2,y+rh/2),t,w,22,col,"mm")
        else:
            c.text((xs[i]+18,y+rh/2),t,w,24,col,"lm")
    y+=rh
for x in xs: c.line(x,gy0,x,y,LINE,1)
c.line(xs[0],gy0,xs[-1],gy0,LINE,1)
yy=gy0+hh
for k in range(len(rows)+1):
    c.line(xs[0],yy,xs[-1],yy,LINE,1); yy+=rh
# comentario
c.rect(520,y+30,1100,y+165,"#3a3220",r=10,outline=AMB,width=2)
c.text((544,y+52),"Comentario","sb",20,AMB)
for i,l in enumerate(["Lo vemos en la próxima reunión.","(Desde marzo)"]):
    c.text((544,y+88+i*34),l,"r",23,"#f3e3c3")
# pestañas
ty=1030
c.line(60,ty-20,1140,ty-20)
tabs=["Datos","Datos (2)","Pendiente","Hoja37"]
x=100
for i,t in enumerate(tabs):
    w=c.tw(t,"m",21)+36
    active=(i==0)
    c.rect(x,ty,x+w,ty+46,"#262a32" if active else "#14171c",r=8,outline=LINE,width=1)
    c.text((x+w/2,ty+23),t,"m",21,TXT if active else SUB,"mm")
    x+=w+10
c.text((x+14,ty+23),"+","b",28,MUT,"lm")
c.save(sys.argv[1])
