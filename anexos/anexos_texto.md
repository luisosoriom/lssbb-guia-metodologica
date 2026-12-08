# Anexo A. Tablas estadísticas

Las tablas de este anexo se calcularon con SciPy mediante el script `anexo_a_tablas.py` del repositorio del libro (anexo H). Están aquí para el cálculo a mano y para los exámenes sin computadora; en el trabajo diario, Python, R o la hoja de cálculo dan los mismos valores con más decimales.

**Tabla A.1.** Distribución normal estándar acumulada: P(Z ≤ z)

La fila da el entero y el primer decimal de z; la columna, el segundo decimal. Para z negativo, P(Z ≤ −z) = 1 − P(Z ≤ z). Por ejemplo, P(Z ≤ 1.96) está en la fila 1.9 y la columna 0.06: 0.9750.

TABLA_A1a

**Tabla A.1 (continuación).** Segundo decimal de z de 0.05 a 0.09

TABLA_A1b

**Tabla A.2.** Conversión del nivel sigma a DPMO y rendimiento

Convención del libro (capítulos 1 y 5): nivel sigma de corto plazo con un desplazamiento de 1.5 y una sola cola, DPMO = 1 000 000 × P(Z > nivel sigma − 1.5).

TABLA_A2

**Tabla A.3.** Valores críticos de la distribución t de Student, t(α; gl)

α es la probabilidad en la cola derecha. Para una prueba de dos colas con nivel de significancia α, se usa la columna α/2. La última fila (∞) coincide con la normal estándar.

TABLA_A3

**Tabla A.4.** Valores críticos de la distribución chi-cuadrado, χ²(α; gl)

El encabezado de cada columna es la probabilidad en la cola derecha. Por ejemplo, con 10 grados de libertad, P(χ² > 18.307) = 0.05.

TABLA_A4

**Tabla A.5.** Valores críticos de la distribución F con α = 0.05, F(0.05; ν1, ν2)

ν1 son los grados de libertad del numerador (columnas) y ν2 los del denominador (filas). Para otros niveles de α, se usa `stats.f.isf(alfa, v1, v2)` en Python o `qf(1 - alfa, v1, v2)` en R.

TABLA_A5a

**Tabla A.5 (continuación).** ν1 de 7 a 20

TABLA_A5b

**Tabla A.6.** Constantes de las cartas X̄-R y de individuos

n es el tamaño del subgrupo. Carta X̄-R: límites de X̄ = X̿ ± A2 R̄; límites de R: D3 R̄ y D4 R̄; σ estimada = R̄ / d2. Carta de individuos: límites = X̄ ± E2 MR̄, con rangos móviles de dos puntos (n = 2, E2 = 2.659). Ver el capítulo 32.

TABLA_A6a

**Tabla A.7.** Constantes de la carta X̄-S

Límites de X̄ = X̿ ± A3 S̄; límites de S: B3 S̄ y B4 S̄; σ estimada = S̄ / c4.

TABLA_A6b

# Anexo B. Glosario español-inglés

El glosario reúne los términos técnicos del libro con su equivalente en inglés, que es el que el lector encontrará en la literatura y en el software. La última columna indica el capítulo donde el término aparece por primera vez; ahí está su definición. Los términos se ordenan alfabéticamente sin considerar las tildes.

GLOSARIO_B

# Anexo C. Mapa de herramientas

Este anexo ayuda a encontrar rápido una herramienta: primero por la fase del proyecto en que suele usarse y luego en orden alfabético.

**Tabla C.1.** Herramientas por fase del proyecto

| Fase o tema | Herramientas | Capítulos |
|------------------------------|------------------------------------------------------------|------------------|
| Estrategia y portafolio | Despliegue de directrices (Hoshin Kanri), matriz X, índice de prioridad de Pareto, mapa de flujo de valor, selección de proyectos | 2, 12 |
| Liderazgo y cambio | Roles, ADKAR, ocho pasos de Kotter, estrategias ante la resistencia | 3 |
| Contexto de la organización | Partes interesadas, matriz de poder e interés, benchmarking, cuadro de mando integral, OKR, riesgos, FODA, PESTEL, cinco fuerzas | 4 |
| Métricas y finanzas | DPU, DPMO, nivel sigma, FTY, RTY, costo de la calidad, VPN, TIR, ROI, recuperación | 5 |
| Equipos | Etapas de Tuckman, roles, liderazgo situacional, técnica de grupo nominal, multivotación, brainwriting, campo de fuerzas, RACI, capacitación y reconocimiento | 6 a 8 |
| Lean | Valor agregado, ocho desperdicios, 5S, trabajo estándar, gestión visual, kaizen, A3, JIT, kanban, SMED, heijunka, TPM, OEE, teoría de restricciones | 9 a 11 |
| Definir | Voz del cliente, Kano, CTQ, QFD, charter, Y = f(X), SIPOC, mapeo y minería de procesos, CPM, PERT, riesgos del proyecto | 13 a 15 |
| Medir | Mapeo basado en métricas, takt, matriz X-Y, plan de datos, estadística descriptiva, distribuciones, análisis del sistema de medición, capacidad | 16 a 20 |
| Analizar | Correlación y regresión, multi-vari, análisis multivariado, inferencia y tamaño de muestra, pruebas paramétricas, ANOVA, pruebas no paramétricas, causa raíz, AMEF, árbol de fallas | 21 a 26 |
| Mejorar | Generación y selección de soluciones, Pugh, AHP, diseño de experimentos, fraccionales, superficie de respuesta, piloto, costo-beneficio, Monte Carlo | 27 a 31 |
| Controlar | Cartas de control por variables y por atributos, CUSUM, EWMA, poka-yoke, jidoka, auditorías por capas, plan de control, plan de reacción, cierre | 32 a 35 |
| Diseño | DMADV, DMADOV, IDOV, DFX, diseño robusto de Taguchi, función de pérdida, tolerancias, tarjeta de puntuación | 36 |
| Comunicación e integración | Pirámide, gráficos para la dirección, tableros, plan de comunicación, proyecto completo | 37, 38 |

**Tabla C.2.** Índice alfabético de herramientas y métodos

| Herramienta o método | Capítulos |
|----------------------------------------------------------|----------------|
| 5S | 10 |
| 5W2H | 31 |
| A3 | 10 |
| ADKAR | 3 |
| AHP (proceso analítico jerárquico) | 27 |
| AMEF de diseño y de proceso | 4, 26, 36 |
| Análisis de brechas y es / no es | 26 |
| Análisis de clúster | 22 |
| Análisis de componentes principales | 22 |
| Análisis de valor agregado | 9 |
| Análisis del sistema de medición (Gage R&R, kappa) | 19 |
| Análisis discriminante y MANOVA | 22 |
| Análisis factorial | 22 |
| ANOVA de uno y dos factores | 24 |
| Árbol CTQ | 13 |
| Árbol de fallas | 26 |
| Arreglos ortogonales y arreglo cruzado | 36 |
| Auditorías de proceso por capas | 34 |
| Benchmarking | 4 |
| Bloques al azar | 28 |
| Box-Cox | 20, 21 |
| Capacidad de procesos (Cp, Cpk, Pp, Ppk, Cpm) | 20 |
| Carta de control CUSUM y EWMA | 33 |
| Cartas de control P, NP, C y U | 33 |
| Cartas de control X̄-R, X̄-S e I-MR | 32 |
| Casa de la calidad (QFD) | 13 |
| Charter del proyecto | 14 |
| Chi-cuadrado | 25 |
| Cinco porqués | 26 |
| Costo de la calidad | 5 |
| Costo-beneficio, VPN, TIR y ROI | 5, 31 |
| CPM y PERT | 15 |
| Cuadro de mando integral y OKR | 4 |
| Diagrama de Ishikawa | 26 |
| Diagrama P | 36 |
| Diferencia en diferencias | 31 |
| Diseño central compuesto y Box-Behnken | 30 |
| Diseño para X (DFX y DFMA) | 36 |
| DMADV, DMADOV e IDOV | 36 |
| Estadística descriptiva | 17 |
| Factorial 2^k^ y multinivel | 28 |
| Factorial fraccionado y Plackett-Burman | 29 |
| FODA, PESTEL y cinco fuerzas | 4 |
| Función de deseabilidad | 30 |
| Función de pérdida de Taguchi | 36 |
| Gráfico seminormal y método de Lenth | 29 |
| Hoshin Kanri y matriz X | 2 |
| Intervalos de confianza, de predicción y de tolerancia | 21, 23 |
| Jidoka y andon | 34 |
| JIT, kanban y heijunka | 11 |
| Kano | 13 |
| Kaizen | 10 |
| Mapa de flujo de valor (VSM) | 12 |
| Mapeo de procesos basado en métricas (MBPM) | 16 |
| Matriz causa-solución, Pugh y matriz ponderada | 27 |
| Matriz de poder e interés | 4 |
| Matriz X-Y | 16 |
| Minería de procesos | 14 |
| Monte Carlo | 31, 36 |
| Multi-vari | 22 |
| OEE y TPM | 11 |
| Pareto | 17 |
| Piloto | 31 |
| Plan de control y plan de reacción | 35 |
| Plan de comunicación | 37 |
| Poka-yoke | 34 |
| Potencia y tamaño de muestra | 23 |
| Pruebas de proporciones | 25 |
| Pruebas no paramétricas (Mann-Whitney, Wilcoxon, Kruskal-Wallis, Friedman) | 25 |
| Pruebas t y de varianzas | 24 |
| RACI | 7 |
| Razón señal-ruido | 36 |
| Regresión simple, múltiple, no lineal y logística | 21 |
| SIPOC | 14 |
| SMED | 11 |
| Superficie de respuesta y ruta de ascenso | 30 |
| Tablero ejecutivo | 37 |
| Takt time | 11, 16 |
| Técnica de grupo nominal y multivotación | 7 |
| Teoría de restricciones | 11 |
| Tolerancias por peor caso, RSS y Monte Carlo | 36 |
| Trabajo estándar y gestión visual | 10 |
| Tuckman | 6 |
| Tukey | 24 |

# Anexo D. Comparación de herramientas de software

El libro usa Python como herramienta principal y presenta en cada capítulo un recuadro con R, el software estadístico comercial y la hoja de cálculo. La tabla D.1 resume qué cubre cada uno en los análisis del libro; la tabla D.2, sus características generales. El software comercial se describe en forma genérica: los paquetes del mercado difieren en detalles, pero comparten el enfoque de menús.

**Tabla D.1.** Cobertura de los análisis del libro por herramienta

| Análisis | Python | R | Software estadístico comercial | Hoja de cálculo |
|----------------------------------|------------------------|------------------------|------------------------|------------------------|
| Estadística descriptiva y gráficos básicos | Completa | Completa | Completa | Completa |
| Distribuciones y probabilidades | Completa | Completa | Completa | Completa |
| Análisis del sistema de medición | Con código propio | Con paquetes | Completa, con menús | Con plantilla (anexo G) |
| Capacidad de procesos | Con código propio | Con paquetes | Completa, con menús | Parcial |
| Pruebas de hipótesis y ANOVA | Completa | Completa | Completa | Parcial, con plantilla |
| Regresión múltiple y logística | Completa | Completa | Completa | Solo regresión lineal |
| Análisis multivariado | Completa | Completa | Completa en la mayoría | No práctica |
| Diseño de experimentos y superficie de respuesta | Completa | Completa | Completa, con menús | Con plantillas (anexo G) |
| Diseño robusto de Taguchi | Con código propio | Con código propio | Completa en la mayoría | Con plantilla (anexo G) |
| Cartas de control | Con código propio | Con paquetes | Completa, con menús | Parcial |
| Simulación de Monte Carlo | Completa | Completa | Con complementos | Parcial |
| Reproducibilidad del análisis | Alta (código) | Alta (código) | Media (archivos de sesión) | Baja |

**Tabla D.2.** Características generales

| Característica | Python | R | Software estadístico comercial | Hoja de cálculo |
|----------------------------------|------------------------|------------------------|------------------------|------------------------|
| Costo | Gratuito | Gratuito | Licencia anual | Incluida en las suites de oficina |
| Forma de uso | Código | Código | Menús y cuadros de diálogo | Fórmulas y celdas |
| Curva de aprendizaje | Media | Media | Baja | Baja |
| Volumen de datos | Muy alto | Alto | Medio a alto | Limitado |
| Automatización e integración | Muy alta | Alta | Media | Media |
| Uso fuera de la estadística | Muy amplio: datos, automatización, aplicaciones | Centrado en estadística | Centrado en calidad y estadística | Amplio en oficina |

El criterio práctico del libro: aprender a hacer cada análisis en Python o R garantiza entender lo que el software comercial hace detrás de sus menús; la hoja de cálculo sirve para comunicar y para cálculos pequeños; y el software comercial es una buena opción cuando la organización ya lo tiene y el equipo prefiere menús.

# Anexo E. Instalación de Python y R

## E.1 Python

1. **Descargar** el instalador oficial de Python 3.12 o posterior desde python.org e instalarlo. En Windows, marcar la opción que agrega Python a la ruta del sistema.
2. **Crear un entorno virtual** para el libro, en una terminal:

```text
python -m venv lssbb
lssbb\Scripts\activate        (Windows)
source lssbb/bin/activate     (macOS y Linux)
```

3. **Instalar las bibliotecas** del libro con el archivo `requirements.txt` del repositorio:

```text
pip install -r requirements.txt
```

o, una por una:

```text
pip install numpy pandas scipy statsmodels matplotlib scikit-learn openpyxl jupyter
```

4. **Verificar** la instalación con este código, que debe imprimir las versiones sin errores:

```python
import numpy, pandas, scipy, statsmodels, matplotlib, sklearn
for m in (numpy, pandas, scipy, statsmodels, matplotlib, sklearn):
    print(m.__name__, m.__version__)
```

5. **Ejecutar un ejemplo** del libro: desde la carpeta de un capítulo del repositorio, `python cap24_ej01_pruebas_t.py` imprime la salida en texto y guarda la figura en la misma carpeta.

Los ejemplos se probaron con Python 3.13, NumPy 2.5, pandas 3.0, SciPy 1.18, statsmodels 0.15, Matplotlib 3.11, scikit-learn 1.9 y openpyxl 3.1. Versiones algo anteriores funcionan en casi todos los casos; si una función cambió de nombre, el mensaje de error lo indica.

Quien prefiera trabajar con cuadernos interactivos puede abrir Jupyter con `jupyter lab` y copiar el código de cada ejemplo en una celda.

## E.2 R

1. **Descargar** R desde CRAN (cran.r-project.org) e instalarlo. Un entorno de desarrollo integrado facilita el trabajo, aunque no es obligatorio.
2. **Instalar los paquetes** que mencionan los recuadros comparativos:

```text
install.packages(c("qcc", "ggplot2", "dplyr", "FrF2", "rsm",
                   "desirability", "SixSigma", "irr", "lme4",
                   "MASS", "cluster", "fitdistrplus", "spc",
                   "tolerance", "triangle", "unrepx", "lpSolve",
                   "ahpsurvey"))
```

3. **Verificar** con `library(qcc)` y `library(ggplot2)`: si no aparece un mensaje de error, la instalación está lista.

# Anexo F. Guía rápida de bibliotecas de Python

La tabla F.1 reúne las funciones que más se usan en los ejemplos del libro, con su propósito y los capítulos donde aparecen. La documentación oficial de cada biblioteca tiene el detalle de los argumentos.

**Tabla F.1.** Funciones de Python usadas en el libro

| Función | Para qué sirve | Capítulos |
|----------------------------------------|----------------------------------------------|------------------|
| `np.random.default_rng(semilla)` | Generador de números aleatorios reproducible | 3, 13 a 38 |
| `np.percentile`, `np.mean`, `np.std(ddof=1)` | Percentiles, media y desviación estándar muestral | 17 y siguientes |
| `pd.DataFrame`, `groupby`, `pd.crosstab` | Tablas de datos, resúmenes por grupo y tablas cruzadas | 3 a 38 |
| `stats.norm`, `stats.t`, `stats.chi2`, `stats.f` | Probabilidades (`cdf`, `sf`) y valores críticos (`ppf`, `isf`) | 1, 18 a 36 |
| `stats.binom`, `stats.poisson`, `stats.hypergeom` | Distribuciones discretas | 18 |
| `stats.lognorm`, `stats.weibull_min`, `stats.expon` | Distribuciones continuas asimétricas | 18, 20 |
| `stats.shapiro`, `stats.probplot` | Normalidad: prueba y gráfico de probabilidad | 17, 20, 21, 24 |
| `stats.boxcox` | Transformación de Box-Cox | 20, 21 |
| `stats.pearsonr`, `stats.spearmanr`, `stats.linregress` | Correlación y regresión simple | 19, 21, 38 |
| `smf.ols(...).fit()` | Regresión, ANOVA y modelos de experimentos con fórmulas | 19, 21, 24, 28, 30, 31, 38 |
| `anova_lm` | Tabla de ANOVA de un modelo ajustado | 19, 24, 28, 38 |
| `smf.logit` | Regresión logística | 21 |
| `variance_inflation_factor`, `durbin_watson` | Multicolinealidad y autocorrelación de residuos | 21 |
| `stats.ttest_1samp`, `stats.ttest_ind`, `stats.ttest_rel` | Pruebas t de una muestra, dos muestras (Welch) y pareada | 24, 25, 31, 37, 38 |
| `stats.levene`, `stats.f_oneway`, `pairwise_tukeyhsd` | Igualdad de varianzas, ANOVA de un factor y comparaciones de Tukey | 24, 38 |
| `stats.binomtest`, `proportions_ztest`, `proportion_confint` | Pruebas e intervalos para proporciones | 23, 25, 34 |
| `stats.chi2_contingency`, `stats.chisquare`, `stats.fisher_exact` | Tablas de contingencia y bondad de ajuste | 25 |
| `stats.mannwhitneyu`, `stats.wilcoxon`, `stats.kruskal`, `stats.median_test` | Pruebas no paramétricas | 25, 35 |
| `TTestIndPower` | Potencia y tamaño de muestra | 23 |
| `PCA`, `FactorAnalysis`, `KMeans`, `LinearDiscriminantAnalysis`, `MANOVA` | Análisis multivariado | 22 |
| `brentq` | Raíz de una ecuación (TIR) | 5, 31 |
| `plt.subplots`, `plot`, `bar`, `hist`, `boxplot`, `savefig(dpi=300)` | Gráficos del libro en escala de grises | Todos |

# Anexo G. Plantillas en hoja de cálculo

El repositorio del libro incluye siete libros de cálculo listos para usar. Todos siguen las mismas convenciones: una hoja Léame que explica el propósito y el uso; celdas amarillas con texto azul para los datos que escribe el usuario; celdas verdes para los resultados clave; y fórmulas en todo lo demás, sin macros. Cada plantilla viene llena con los datos del caso de su capítulo, de modo que el lector puede comprobar que obtiene los mismos resultados del libro antes de usarla con sus datos.

**Tabla G.1.** Plantillas del libro

| Archivo | Contenido | Capítulo |
|----------------------------------------------|------------------------------------------------------|------------|
| LSSBB_AnexoG_Plantillas_VSM_MBPM.xlsx | Charter del mapa de flujo de valor, métricas del estado actual y futuro, tabla de indicadores, plan de transformación y mapeo basado en métricas | 12, 16 |
| LSSBB_AnexoG_Plantilla_GageRR_Kappa.xlsx | Recolección de datos, Gage R&R por promedios y rangos con decisión automática y análisis de acuerdo por atributos con kappa | 19 |
| LSSBB_AnexoG_ANOVA_Dos_Factores.xlsx | ANOVA de dos factores con interacción, supuestos y comparaciones de Tukey | 24 |
| LSSBB_AnexoG_Factorial_2k.xlsx | Factorial 2³ con dos réplicas: tabla de signos, algoritmo de Yates, ANOVA, gráficos y modelo | 28 |
| LSSBB_AnexoG_Fraccional_Cribado.xlsx | Fraccional 2^(6−2)^ con puntos centrales: alias, efectos, método de Lenth, curvatura y plegado | 29 |
| LSSBB_AnexoG_Superficie_Respuesta.xlsx | Ruta de ascenso, diseño central compuesto, ANOVA con falta de ajuste, punto estacionario, mapa de la superficie y deseabilidad | 30 |
| LSSBB_AnexoG_Taguchi_Diseno_Robusto.xlsx | Arreglo L8 cruzado con el ruido, razón señal-ruido, tablas de respuesta, ANOVA con agrupamiento, predicción y confirmación, función de pérdida y diseño de tolerancias | 36 |

Las plantillas se generan con scripts de Python que también están en el repositorio (`mk_anova.py`, `mk_factorial.py` y otros). Quien quiera adaptarlas a otro número de factores o de réplicas puede modificar el script en lugar de rehacer las fórmulas a mano.

# Anexo H. Acceso al repositorio del libro

El repositorio del libro en GitHub está en **[dirección por confirmar]**. Contiene:

- **Código de cada capítulo** (carpetas `cap01` a `cap38`): un archivo por ejemplo (`capNN_ejMM_nombre.py`) y un archivo por cada grupo de figuras conceptuales (`capNN_figMM_nombre.py`). El código es idéntico al impreso en el libro.
- **Datos**: los archivos CSV que generan o usan algunos ejemplos. Los datos de los casos son simulados con semillas fijas, de modo que cada ejecución reproduce exactamente las cifras del libro.
- **Soluciones razonadas** de las 760 preguntas de práctica (carpeta `soluciones`), con el porqué de la respuesta correcta y el error que representa cada distractor.
- **Plantillas** en hoja de cálculo del anexo G y sus generadores (carpeta `plantillas`).
- **Tablas del anexo A** y su script (carpeta `anexos`).
- **`requirements.txt`** con las bibliotecas de Python (anexo E).

Para usarlo, se descarga el repositorio completo como archivo comprimido desde el botón de descarga de GitHub, o se clona con `git clone`, y se siguen los pasos del anexo E.

# Anexo I. Clave de respuestas

Cada capítulo ocupa dos filas: la primera da las respuestas de las preguntas 1 a 10 y la segunda las de las preguntas 11 a 20. Por ejemplo, la respuesta de la pregunta 1.12 está en la segunda fila del capítulo 1, columna "2 / 12". Las soluciones razonadas están en el repositorio del libro (anexo H).

CLAVE_I
