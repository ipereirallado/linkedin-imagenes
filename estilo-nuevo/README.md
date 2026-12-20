# Estilo de imágenes (desde el 20/12/2026)

Lo eligió Iker entre el 19 y el 20/12/2026. Sustituye al estilo de pantallas recreadas del 14/11.

## Cómo es

- **Fondo:** árboles con niebla (`fondo/fondo-arboles.png`).
- **Ventana tipo Mac** que flota encima: botones rojo, amarillo y verde arriba a la izquierda, translúcida, con sombra y borde fino. El tamaño depende del post (0.82 si el dibujo es sencillo, 0.92 si necesita sitio).
- **Etiqueta del tema** en dos sitios: centrada en la barra y encima del título, en letra de código (Geist Mono) y espaciada, sin número (por ejemplo "IA Y EQUIPOS").
- **Título** en dos líneas: la primera en blanco y la segunda en azul. Debajo, un subtítulo gris.
- **Dentro de la ventana, nada de apps recreadas:** se dibuja la metáfora o la lección del post, limpia y seria, con formas planas.
- **Cierre "IDEA CLAVE"** (opcional): comillas de cuadraditos translúcidos detrás, "IDEA CLAVE" en letra de código y la frase en cursiva. Se quita cuando el dibujo necesita el espacio.
- **Firma:** "~ Iker Pereira Lladó", abajo a la derecha.
- **Paleta** (oscura, de los tonos de los árboles): ventana #0f151d, barra #161d27, bordes #242d39, cuadros #141c26 / #1a2431 / #2a3544, azul de acento #4f6f99, azul de bloque #203552, gris texto #9ea8b6, gris suave #728090, piezas claras #e9ebef. Para separar áreas, verde #3f8f7a, ocre #a08a4a y lila #7a6aa8, apagados.

## Piezas reutilizables (en `estilo.py`, sacadas de dlever.es)

| Pieza | Función | Cuándo |
|---|---|---|
| Ventana base | `ventana(tag, t1, t2, sub)` | Siempre |
| Cierre IDEA CLAVE | `cierre(c, frase)` | Casi siempre; fuera si el dibujo necesita sitio |
| Pasos numerados "01 \| Título" | `paso(c, R, x, y, n, título, AMB)` | Cuando hay pasos o un orden (el césped) |
| Persona | `persona(c, x, y, color, escala)` | Gente: roles, equipos |
| Flecha | `flecha(c, x, y, arriba, color, escala)` | Sube o baja |
| Línea de puntos | `puntos(...)` | Flujos y ramas, como en la web |
| Texto en letra de código | `mono(c, xy, texto, tamaño, color)` | Rótulos pequeños dentro de los cuadros ("PARA MÍ") |
| Letra a mano (boli) | `MANO` (fuente Caveat) | Cartas, notas, algo tachado |

Otras piezas de la web que se pueden dibujar cuando el post las pida: píldoras con icono unidas por una línea de puntos, lista con checks y pasos tachados ("sobra"), fichas de dato (etiqueta pequeña + valor) y pasos en vertical unidos por una línea.

## Referencias aprobadas

| Archivo | Qué es | Ventana |
|---|---|---|
| ref-01-hamburguesa | La smash burger de Borja Planells, en este estilo | 0.82 |
| ref-02-cesped | El camino por el césped de Lucio Díaz, con pasos numerados | 0.92 |
| ref-03-cliente-activo | Tres personas que responden con cifras distintas (post del 21/12) | 0.92 |
| ref-04-bolsillo | "Para mí" y "Para los demás" con flechas (en reserva) | 0.92 |
| ref-05-carta-papa-noel | Carta a boli con un deseo tachado y árbol de cuadraditos, sin idea clave (post del 23/12) | 0.92 |

## Cómo se hace

Desde la raíz del repositorio:

```
python3 posts/AAAA-MM-DD-tema.py /tmp/plano.png
python3 estilo-nuevo/componer-ventana.py /tmp/plano.png fondo/fondo-arboles.png posts/AAAA-MM-DD-tema.png 0.92
```

El script de cada post empieza con:

```
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilo-nuevo"))
from estilo import *
```

Fuentes en `fuentes/` (Geist Mono y Caveat, licencia OFL); Inter viene del sistema.
