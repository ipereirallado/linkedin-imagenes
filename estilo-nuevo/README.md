# Estilo nuevo de imágenes (en pruebas desde el 19/12/2026)

Referencias aprobadas por Iker para rehacer la skill imagenes-linkedin.

- Fondo de árboles con niebla (`fondo/fondo-arboles.png`).
- Una ventana tipo Mac que flota encima: botones rojo, amarillo y verde arriba a la izquierda; ligeramente translúcida (90 %), borde fino.
- En la barra, centrado y en gris: la etiqueta del tema (p. ej. "IA Y EQUIPOS"). La misma etiqueta se repite encima del título.
- Dentro, nada de apps recreadas: la metáfora o la lección del post dibujada con formas planas, limpia y seria.
- Título grande en blanco con la palabra clave en azul; subtítulo gris; abajo la conclusión con una raya azul; firma "~ Iker Pereira Lladó" abajo a la derecha.
- Paleta (tonos de los árboles, oscuros): ventana #0f151d, barra #161d27, bordes #242d39, azul de acento #4f6f99, azul de bloque destacado #203552, gris texto #9ea8b6, gris suave #728090, piezas claras #e9ebef.

| Referencia | Qué es |
|---|---|
| ref-01-hamburguesa | La smash burger de Borja Planells rehecha en este estilo (19/12) |

Dibujar: `python3 estilo-nuevo/ref-01-hamburguesa.py plano.png` (desde la raíz) y componer con `python3 estilo-nuevo/componer-ventana.py plano.png fondo/fondo-arboles.png salida.png 0.9`.
