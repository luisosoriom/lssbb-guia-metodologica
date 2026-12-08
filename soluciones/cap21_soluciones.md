# Capítulo 21. Soluciones razonadas

**21.1 — C.** Una correlación alta en datos observacionales no prueba causa; la ocupación del piso puede aumentar a la vez el personal asignado y las caídas. A y D suponen causalidad en uno u otro sentido; B es falso, 0.82 es una correlación fuerte. Ver 21.1.

**21.2 — A.** Spearman usa los rangos, así que capta relaciones monótonas aunque sean curvas y es poco sensible a los atípicos. B es sensible a ambos problemas; C supone una recta; D mide multicolinealidad. Ver 21.2.

**21.3 — D.** R² = r² = (−0.90)² = 0.81: la velocidad explica el 81 % de la variación. A confunde r con R²; B usa el signo, que no aplica a un porcentaje explicado; C no tiene base. Ver 21.3.

**21.4 — B.** b₁ = Sxy / Sxx = 120 / 400 = 0.3; b₀ = ȳ − b₁x̄ = 50 − 0.3 × 10 = 47. A usa ȳ como intercepto; C invierte la división (Sxx / Sxy); D usa x̄ como intercepto. Ver 21.3.

**21.5 — A.** La pendiente es el cambio promedio de Y por cada unidad de X: 0.8 horas por kilómetro. B confunde la pendiente con el R²; C describe el intercepto (2.5); D confunde la pendiente con r. Ver 21.3.

**21.6 — C.** s = √[SC error / (n − 2)] = √(50 / 20) = √2.5 = 1.58. A es el R² (450 / 500); B es el CM error sin raíz; D divide entre n en lugar de n − 2. Ver 21.3.

**21.7 — D.** Con p = 0.32 no se rechaza la hipótesis nula de pendiente igual a 0: los datos no muestran una relación lineal clara. A interpreta una pendiente no significativa como real; B afirma una fuerza que la prueba no respalda; C confunde el valor p con el R². Ver 21.3.

**21.8 — B.** Para un dato individual, como el próximo pedido, se usa el intervalo de predicción. A acota el promedio de todos los pedidos de 40 líneas; C es la incertidumbre de la pendiente; D no considera el modelo. Ver 21.5.

**21.9 — C.** Predecir con una X fuera del rango observado es extrapolar: nada garantiza que la relación siga recta. A es falso, los intervalos se abren lejos del centro; B no es el problema; D no resuelve la extrapolación. Ver 21.5.

**21.10 — A.** El embudo indica varianza no constante, que suele corregirse transformando la Y (Box-Cox, logaritmo). B corrige curvatura, no embudo; C es eliminar datos sin causa; D prueba independencia, no varianza. Ver 21.4 y 21.7.

**21.11 — D.** Una U en los residuos indica curvatura que el modelo no capta: falta un término como X². A se ve en el gráfico de residuos en orden; B se ve como embudo; C se detecta con el VIF. Ver 21.4.

**21.12 — B.** Un Durbin-Watson muy por debajo de 2 indica autocorrelación positiva: los residuos de días seguidos se parecen. A se revisa con otra prueba; C confunde el estadístico con el R²; D se revisa con el gráfico de residuos. Ver 21.4.

**21.13 — C.** Dos VIF mayores que 10 indican que lluvia y humedad del suelo están muy correlacionadas; el modelo no puede separar sus efectos. A confunde VIF con importancia; B y D no se deducen del VIF. Ver 21.6.

**21.14 — A.** VIF = 1 / (1 − R²ⱼ) = 1 / (1 − 0.90) = 10. B es 1 − R²ⱼ; C es 1 / R²ⱼ; D resta 1 al resultado. Ver 21.6.

**21.15 — D.** Si el R² ajustado baja, la variable no compensa el grado de libertad que consume: no se incluye. A usa el R², que siempre sube; B agrava el problema; C es una reacción desproporcionada. Ver 21.6.

**21.16 — B.** En un modelo con ln(Y), cada unidad de X multiplica la Y por e^0.05 = 1.051, un 5.1 % más. A interpreta el coeficiente en la escala original; C toma el coeficiente como factor; D lee 0.05 como 50 %. Ver 21.7.

**21.17 — C.** La razón de momios es e^0.693 = 2.0: los momios de impago de un cliente nuevo son el doble. A confunde el coeficiente con una probabilidad; B confunde momios con probabilidad; D lo lee como un R². Ver 21.8.

**21.18 — D.** logit = −2 + 0.5 × 6 = 1; p = 1 / (1 + e^(−1)) = 0.73. A corresponde a logit = 0; B toma el logit como probabilidad; C usa e^(+1) en el denominador. Ver 21.8.

**21.19 — A.** La Y tiene tres categorías con orden: logística ordinal. B sirve para dos categorías; C supone una Y continua; D no modela varias X. Ver 21.1 y 21.8.

**21.20 — B.** Los datos históricos muestran asociación; la causa se confirma moviendo la X a propósito en un experimento o un piloto. A no aporta sobre la causa; C sigue siendo observacional; D confunde R² alto con causalidad. Ver 21.1 y 21.10.
