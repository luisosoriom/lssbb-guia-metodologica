# Capítulo 36. Soluciones razonadas

**36.1 — Respuesta: B**
El servicio no existe y debe diseñarse: corresponde DFSS.
A), C) y D) Incorrectas: son procesos existentes con una brecha de desempeño; corresponde DMAIC.
Ver sección 36.1.

**36.2 — Respuesta: D**
DMADOV agrega una fase de optimizar (robustez, tolerancias, ajuste fino) entre diseñar y verificar.
A) Incorrecta: DMADOV sí tiene fase de medir.
B) Incorrecta: la verificación se mantiene.
C) Incorrecta: se usa en productos, servicios y procesos.
Ver sección 36.2.

**36.3 — Respuesta: A**
Identificar reúne el proyecto, el cliente y los CTQ.
B) Incorrecta: el diagrama P se usa al diseñar y optimizar.
C) Incorrecta: las tolerancias se fijan al optimizar.
D) Incorrecta: las causas raíz son propias del DMAIC.
Ver sección 36.2.

**36.4 — Respuesta: C**
La validación prueba el diseño en el uso real del cliente, donde aparece el agua con arena.
A) Incorrecta: la verificación contra la especificación ya se cumplía.
B) Incorrecta: las tolerancias no consideran el agua del cliente.
D) Incorrecta: la S/N mide sensibilidad a los ruidos incluidos en el experimento.
Ver sección 36.2.

**36.5 — Respuesta: D**
El DFA pregunta si cada pieza necesita existir por separado; si no, se integra a otra.
A), B) y C) Incorrectas: son preguntas de costo, compras o tolerancias, no la pregunta central del DFA.
Ver sección 36.4.

**36.6 — Respuesta: B**
El diseño de parámetros elige valores nominales insensibles al ruido sin cambiar materiales.
A) Incorrecta: el diseño del sistema elige el concepto.
C) Incorrecta: el diseño de tolerancias sí cuesta, porque estrecha especificaciones.
D) Incorrecta: el control en línea ocurre en producción.
Ver sección 36.5.

**36.7 — Respuesta: C**
El desgaste es un ruido interno.
A) Incorrecta: el diseñador no lo fija.
B) Incorrecta: la señal es lo que el usuario ajusta.
D) Incorrecta: la variación unidad a unidad viene de la fabricación.
Ver sección 36.6.

**36.8 — Respuesta: A**
S/N = 10 log₁₀(ȳ²/s²). Con la misma media, 6 dB más significa s² 10^0.6 ≈ 4 veces menor, es decir, s la mitad.
B) Incorrecta: confunde decibeles con un factor directo.
C) Incorrecta: con la misma media, la S/N no habla del centrado.
D) Incorrecta: los decibeles no son porcentajes de defectuosos.
Ver sección 36.8.

**36.9 — Respuesta: B**
S/N = 10 log₁₀(10² / 0.5²) = 10 log₁₀(400) = 26.0 dB.
A) Incorrecta: usa 10 log₁₀(ȳ/s) sin elevar al cuadrado.
C) Incorrecta: usa 10 log₁₀(100).
D) Incorrecta: usa 10 log₁₀(4).
Ver sección 36.8.

**36.10 — Respuesta: D**
Un factor que mueve la media sin afectar la S/N es el factor de ajuste del segundo paso.
A) Incorrecta: es un factor de control.
B) Incorrecta: no afecta la S/N, así que no se elige por ella.
C) Incorrecta: es el factor más útil para llegar a la meta.
Ver sección 36.8.

**36.11 — Respuesta: C**
Menor es mejor: −10 log₁₀[(1/n) Σ y²].
A) Incorrecta: es la de nominal es mejor.
B) Incorrecta: es la de mayor es mejor.
D) Incorrecta: no es una de las razones de Taguchi.
Ver tabla 36.6.

**36.12 — Respuesta: A**
k = 20 / 0.5² = 80; E[L] = 80 × (0.1² + 0) = 0.80 USD.
B) Incorrecta: usa σ/2 = 0.05 en lugar de σ² = 0.01 (80 × 0.05).
C) Incorrecta: usa k = 20 / 0.5 = 40 y σ/2 (40 × 0.05).
D) Incorrecta: divide la pérdida entre dos.
Ver sección 36.9.

**36.13 — Respuesta: D**
24.0 + (29.0 − 24.0) + (26.5 − 24.0) = 31.5 dB.
A) Incorrecta: suma los dos promedios sin restar el global.
B) Incorrecta: promedia los dos niveles.
C) Incorrecta: ignora la ganancia de C.
Ver secciones 36.8 y 36.11.

**36.14 — Respuesta: B**
Δ = 1.0 × √(2 / 50) = 1.0 × 0.2 = ±0.20.
A) Incorrecta: usa A/A₀ sin raíz.
C) y D) Incorrectas: no aplican la fórmula.
Ver sección 36.9.

**36.15 — Respuesta: A**
Peor caso: 0.05 + 0.02 + 0.02 = ±0.090. RSS: √(0.0025 + 0.0004 + 0.0004) = √0.0033 = ±0.057.
B) Incorrecta: invierte los métodos.
C) Incorrecta: suma las varianzas sin raíz.
D) Incorrecta: promedia las tolerancias.
Ver sección 36.10.

**36.16 — Respuesta: C**
El L8 tiene 7 columnas (7 grados de libertad); con 7 factores, cada efecto principal queda confundido con interacciones de dos factores (resolución III).
A) Incorrecta: 3 factores es el caso del factorial completo, no el máximo.
B) Incorrecta: el L8 admite más de 4 factores.
D) Incorrecta: con 8 corridas solo hay 7 grados de libertad para efectos.
Ver sección 36.7.

**36.17 — Respuesta: D**
1.5 × 0.06 = ±0.09.
A) Incorrecta: divide entre 1.5.
B) Incorrecta: no aplica el factor.
C) Incorrecta: multiplica por 2.
Ver sección 36.10.

**36.18 — Respuesta: A**
Varianzas 0.0009 y 0.0016; la pieza 2 aporta 0.0016 / 0.0025 = 64 %.
B) Incorrecta: la pieza con menos variación es la que menos aporta.
C) Incorrecta: el aporte depende del cuadrado de σ.
D) Incorrecta: la pieza 1 aporta 36 %.
Ver sección 36.10.

**36.19 — Respuesta: C**
La tarjeta de puntuación sirve para declarar el riesgo, con su incertidumbre, y decidir cómo reducirlo.
A) Incorrecta: el diseño cumple la meta; rechazarlo es desproporcionado.
B) Incorrecta: oculta el riesgo.
D) Incorrecta: el promedio esconde el CTQ débil.
Ver secciones 36.3 y 36.15.

**36.20 — Respuesta: B**
Las tolerancias estadísticas con la capacidad real y la contribución a la varianza bajan el costo sin perder calidad.
A) Incorrecta: el peor caso sobrediseña.
C) Incorrecta: la especificación viene del cliente.
D) Incorrecta: quita un control.
Ver secciones 36.10 y 36.12.
