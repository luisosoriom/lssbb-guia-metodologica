# Lean Six Sigma Black Belt: Guía Metodológica Completa

Repositorio del libro **Lean Six Sigma Black Belt: Guía Metodológica Completa**, de Luis Fernando Osorio Mendoza.

Aquí están el código Python de todos los ejemplos, los datos, las plantillas en hoja de cálculo del anexo G y las soluciones razonadas de las 760 preguntas de práctica. El código es idéntico al impreso en el libro.

## Contenido

| Carpeta | Qué contiene |
|---|---|
| `cap01` a `cap38` | Un archivo por ejemplo (`capNN_ejMM_nombre.py`) y uno por cada grupo de figuras conceptuales (`capNN_figMM_nombre.py`). Los archivos `salidaN.txt` son la salida en texto que imprime el ejemplo N, tal como aparece en el libro, y los `.png` las figuras que genera. |
| `soluciones` | Soluciones razonadas de las 20 preguntas de cada capítulo: la respuesta correcta, el razonamiento y el error que representa cada distractor. |
| `plantillas` | Las ocho plantillas en hoja de cálculo del anexo G y los scripts de Python que las generan (`mk_*.py`). |
| `anexos` | Script que calcula las tablas estadísticas del anexo A. |

## Cómo usarlo

1. Descarga el repositorio con el botón verde **Code → Download ZIP**, o clónalo:

   ```
   git clone https://github.com/luisosoriom/lssbb-guia-metodologica.git
   ```

2. Instala Python 3.12 o posterior y crea un entorno virtual (anexo E del libro):

   ```
   python -m venv lssbb
   lssbb\Scripts\activate        (Windows)
   source lssbb/bin/activate     (macOS y Linux)
   pip install -r requirements.txt
   ```

3. Ejecuta cualquier ejemplo desde la carpeta de su capítulo:

   ```
   cd cap24
   python cap24_ej01_pruebas_t.py
   ```

   La salida en texto aparece en la terminal y la figura se guarda en la misma carpeta.

Los datos de los casos son simulados con semillas fijas, así que cada ejecución reproduce exactamente las cifras del libro. Algunos ejemplos guardan un archivo CSV que usan otros ejemplos o las plantillas; conviene ejecutar los ejemplos de un capítulo en orden.

## Plantillas del anexo G

| Archivo | Capítulo |
|---|---|
| `LSSBB_AnexoG_Plantillas_VSM_MBPM.xlsx` | 12, 16 |
| `LSSBB_AnexoG_Plantilla_GageRR_Kappa.xlsx` | 19 |
| `LSSBB_AnexoG_ANOVA_Dos_Factores.xlsx` | 24 |
| `LSSBB_AnexoG_Factorial_2k.xlsx` | 28 |
| `LSSBB_AnexoG_Fraccional_Cribado.xlsx` | 29 |
| `LSSBB_AnexoG_Superficie_Respuesta.xlsx` | 30 |
| `LSSBB_AnexoG_Costo_Beneficio.xlsx` | 31 |
| `LSSBB_AnexoG_Taguchi_Diseno_Robusto.xlsx` | 36 |

Celdas amarillas con texto azul: datos que escribe el usuario. Celdas verdes: resultados clave. Todo lo demás son fórmulas, sin macros. Cada plantilla viene llena con el caso de su capítulo. Para regenerarlas, ejecuta el script `mk_*.py` correspondiente desde la carpeta `plantillas`.

## Capítulos

| Módulo | Capítulos |
|---|---|
| Estrategia y despliegue organizacional | 1 a 3 |
| Gestión y medición de procesos organizacionales | 4 y 5 |
| Gestión de equipos | 6 a 8 |
| Lean Enterprise | 9 a 12 |
| Definir | 13 a 15 |
| Medir | 16 a 20 |
| Analizar | 21 a 26 |
| Mejorar | 27 a 31 |
| Controlar | 32 a 35 |
| Diseño para Six Sigma | 36 |
| Proyecto integrador y comunicación | 37 y 38 |

## Licencia y uso

- **Código** (archivos `.py`): licencia MIT. Puedes usarlo, modificarlo y compartirlo, incluso en tu trabajo, conservando el aviso de copyright.
- **Soluciones, plantillas, datos, salidas y figuras**: © 2026 Luis Fernando Osorio Mendoza, todos los derechos reservados. Puedes usarlos para estudiar y aplicarlos en tu propio trabajo, pero no redistribuirlos, venderlos ni usarlos en cursos sin autorización escrita.

El detalle está en el archivo [LICENSE](LICENSE).

Los casos del libro son anónimos y sus datos son simulados; no corresponden a ninguna empresa real.
