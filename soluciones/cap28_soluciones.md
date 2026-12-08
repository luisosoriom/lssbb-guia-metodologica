# Capítulo 28. Soluciones razonadas

**28.1 — Respuesta: D**
Al mover un factor con los demás fijos, nunca se prueban las combinaciones donde actúa la interacción, y la mejor zona puede quedar sin visitar (figura 28.1).
A) Incorrecta: se puede hacer a mano.
B) Incorrecta: funciona (mal) con cualquier tipo de factor.
C) Incorrecta: el problema no es el número de réplicas, sino la información que se pierde.
Ver sección 28.1.

**28.2 — Respuesta: B**
La columna 3 del algoritmo de Yates da el contraste. Efecto = contraste / (n · 2^(k − 1)) = 33.6 / (2 × 4) = 4.2.
A) Incorrecta: es el contraste, no el efecto.
C) Incorrecta: es el coeficiente del modelo (efecto / 2).
D) Incorrecta: divide entre 4, como si hubiera una sola réplica.
Ver secciones 28.6 y 28.7.

**28.3 — Respuesta: A**
Efecto de A = (90 + 86) / 2 − (80 + 84) / 2 = 88 − 82 = 6.
B) Incorrecta: es el coeficiente (efecto / 2).
C) Incorrecta: resta sumas en lugar de medias.
D) Incorrecta: usa solo un par de corridas (90 − 86).
Ver sección 28.5.

**28.4 — Respuesta: C**
El coeficiente es la mitad del efecto, porque el factor codificado recorre dos unidades: 6 / 2 = 3.
A) Incorrecta: confunde efecto y coeficiente.
B) Incorrecta: duplica en lugar de dividir.
D) Incorrecta: divide entre 4.
Ver sección 28.5.

**28.5 — Respuesta: C**
SC = N × Efecto² / 4 = 16 × 9 / 4 = 36.
A) Incorrecta: 16 × 3 / 4, sin elevar al cuadrado.
B) Incorrecta: 16 × 3.
D) Incorrecta: 16 × 9, sin dividir entre 4.
Ver sección 28.5.

**28.6 — Respuesta: A**
La aleatorización protege contra variables no controladas que cambian con el tiempo.
B) Incorrecta: no cambia el número de corridas.
C) Incorrecta: el error de medición se estima con repeticiones y un estudio del sistema de medición.
D) Incorrecta: no influye en qué efectos resultan significativos.
Ver sección 28.2.

**28.7 — Respuesta: D**
La réplica repite todo el tratamiento desde cero y estima el error experimental; la repetición vuelve a medir la misma corrida.
A) Incorrecta: confundirlas subestima el error.
B) Incorrecta: el día no define la diferencia.
C) Incorrecta: describe la repetición.
Ver sección 28.2.

**28.8 — Respuesta: B**
El bloque agrupa corridas homogéneas y quita del error la variación entre bloques.
A) Incorrecta: el bloque no es un factor de estudio.
C) Incorrecta: dentro del bloque se sigue aleatorizando.
D) Incorrecta: no elimina interacciones.
Ver secciones 28.2 y 28.4.

**28.9 — Respuesta: B**
AB = (8 − 2) / 2 = 3.
A) Incorrecta: suma los efectos.
C) Incorrecta: no divide entre 2.
D) Incorrecta: es el efecto promedio de A, (2 + 8) / 2.
Ver sección 28.5.

**28.10 — Respuesta: D**
16 corridas dan 15 grados de libertad en total; el modelo completo usa 7; quedan 8 para el error.
A) Incorrecta: es el número de corridas.
B) Incorrecta: son los grados de libertad totales.
C) Incorrecta: son los del modelo.
Ver secciones 28.6 y 28.11.

**28.11 — Respuesta: A**
3 × 4 = 12 combinaciones, por 2 réplicas, son 24 corridas.
B) Incorrecta: olvida las réplicas.
C) Incorrecta: suma niveles y réplicas.
D) Incorrecta: duplica dos veces.
Ver sección 28.8.

**28.12 — Respuesta: C**
Con una interacción significativa, el mejor nivel de un factor depende del otro; se analizan las combinaciones.
A) Incorrecta: elegir los niveles por separado puede dar una combinación peor.
B) Incorrecta: el término es significativo.
D) Incorrecta: B es parte de la respuesta.
Ver sección 28.5.

**28.13 — Respuesta: A**
(3 − 1)(2 − 1) = 2.
B) Incorrecta: son las combinaciones.
C) Incorrecta: son los grados de libertad entre las 6 combinaciones.
D) Incorrecta: suma los grados de libertad de los factores más uno.
Ver sección 28.8.

**28.14 — Respuesta: C**
(a − 1)(b − 1) = 3 × 4 = 12.
A) Incorrecta: son los grados de libertad totales.
B) Incorrecta: sería el error sin bloques (20 − 4 − 1).
D) Incorrecta: es el número de unidades.
Ver sección 28.4.

**28.15 — Respuesta: D**
Los niveles deben separarse lo suficiente para ver el efecto, sin salir de la zona segura de operación.
A) Incorrecta: niveles muy cercanos esconden el efecto en el ruido.
B) Incorrecta: la seguridad es una restricción, no una opción.
C) Incorrecta: los niveles se eligen con criterio técnico.
Ver sección 28.3.

**28.16 — Respuesta: B**
En la notación de Yates, las letras presentes son los factores en nivel alto: *ac* tiene A y C altos y B bajo.
A) Incorrecta: invierte la notación.
C) Incorrecta: es una corrida, no una columna de la tabla de signos.
D) Incorrecta: sería *abc*.
Ver sección 28.5.

**28.17 — Respuesta: C**
La ortogonalidad hace que cada efecto se estime sin mezclarse con los demás.
A) Incorrecta: la primera fila de AB, AC y BC es +.
B) Incorrecta: tiene tantas filas como combinaciones.
D) Incorrecta: las columnas son todas distintas.
Ver sección 28.5.

**28.18 — Respuesta: A**
|t| = 0.96 < 2.31: no es significativo.
B) Incorrecta: es de los menores.
C) Incorrecta: no supera el valor crítico.
D) Incorrecta: B y C se evalúan por sí mismos; la jerarquía obliga a conservar efectos principales, no a quitarlos.
Ver secciones 28.6 y 28.11.

**28.19 — Respuesta: B**
Las corridas de confirmación comprueban que el modelo predice bien antes de cambiar el proceso.
A) Incorrecta: un R² alto no garantiza que la predicción se cumpla.
C) Incorrecta: no hace falta repetir todo.
D) Incorrecta: no responde la duda sobre la predicción.
Ver sección 28.5.

**28.20 — Respuesta: D**
Un factor difícil de cambiar se maneja con un diseño que reconozca la restricción, como bloques o parcelas divididas.
A) Incorrecta: ocultar la falta de aleatorización invalida la prueba.
B) Incorrecta: se pierde un factor que importa.
C) Incorrecta: no permite estimar su efecto.
Ver sección 28.3.
