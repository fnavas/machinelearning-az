# Guía para trabajar en este repositorio

Fork de `joanby/machinelearning-az`, el repositorio del curso de Udemy **Machine Learning de A a la Z: R y Python para Data Science**. El objetivo es crear, sección por sección, **cuadernos Jupyter modernos en español** que acompañen al curso. De momento solo **Python** (nada de R).

## Ramas

| Rama | Qué es | ¿Se toca? |
|---|---|---|
| `master` | Código tal como se grabó el curso (2019) | No |
| `update-2026` | Código del curso actualizado por los autores para 2026, copiado del repo original | No |
| `cuadernos-modernos` | `update-2026` + la carpeta `cuadernos/` | **Aquí se trabaja** |

- No modificar nunca los ficheros del curso (carpetas `Part X - ...`, `CAMBIOS-2026.md`, etc.). Todo lo nuevo va dentro de `cuadernos/`.
- El código del curso de cada sección está en `Part X - .../Section N - .../Python/`. Leerlo antes de hacer el cuaderno de esa sección, igual que `CAMBIOS-2026.md`, que explica lo que difiere del vídeo.
- Para traer cambios del original: remoto `upstream` = `https://github.com/joanby/machinelearning-az`, rama `update-2026`.

## Organización de `cuadernos/`

```
cuadernos/
├── README.md               índice de cuadernos (actualizar la tabla con cada cuaderno nuevo)
├── requirements.txt
├── guia/                   qué modelo usar, chuletas, glosario y laboratorio interactivo
├── proyectos/              problemas de principio a fin con pistas; datos inventados y su generador
└── parte-XX-nombre/        una carpeta por parte del curso: parte-02-regresion, parte-03-clasificacion…
    ├── datos/              copia de los CSV que usa la parte
    ├── NN_tema.ipynb       NN = número de sección del curso: 04_regresion_lineal_simple.ipynb
    └── soluciones/
        └── NN_tema_soluciones.ipynb
```

Nombres de fichero y carpeta en minúsculas, sin tildes ni espacios, con guiones bajos en los cuadernos.

## Estructura de cada cuaderno

1. **Cabecera:** título, botón de Colab, línea `**Curso:** Machine Learning de A a la Z · Parte X — Nombre · Sección N`, lista de lo que se va a aprender y la nota *"Mira el vídeo para entender la idea y usa este cuaderno para practicar y profundizar"* con la ruta del código del curso.
   Justo después va **«Explicado para torpes»** (sin numerar): la idea sin fórmulas, con una comparación cotidiana, un ejemplo con números pequeños que se pueda seguir a mano y una frase «Para recordarlo».
2. **Configuración:** imports, `sns.set_theme(style="whitegrid")`, `pd.set_option("display.float_format", "{:,.2f}".format)`, versiones de numpy/pandas/scikit-learn, y la función `cargar_csv` (ver abajo).
3. **Los datos y exploración:** `head`, `info`, `describe` y gráficas antes de modelar.
4. **Teoría** con fórmulas en LaTeX: el modelo, la función de coste, cómo se obtienen los parámetros.
5. **Desde cero con NumPy** cuando sea razonable, comprobando con `np.allclose` que coincide con scikit-learn.
6. **Con scikit-learn, a la manera actual:** DataFrames con nombres de columna (no `iloc[...].values`), `Pipeline` y `ColumnTransformer`, `set_config(transform_output="pandas")` cuando ayude. Usar el mismo reparto train/test que el vídeo (`test_size` y `random_state`) para poder comparar.
7. **Evaluación:** métricas en entrenamiento y test, y validación cruzada (`KFold` con `shuffle=True, random_state=0`).
8. **Tabla "Qué cambia respecto al vídeo"** con columnas *En el vídeo · En este cuaderno · Por qué*.
   Entre la tabla y los ejercicios van, sin numerar, **«Confusiones típicas»** (4 o 5) y **«Autoevaluación»**: 5 preguntas de tres opciones, con la respuesta en un `<details>` que explica también por qué fallan las otras.
9. **Ejercicios:** unos 5, de dificultad creciente, con al menos uno "desde cero". Soluciones en `soluciones/`, con explicación en markdown además del código.

Carga de datos (cambiar `parte-02-regresion` por la carpeta de la parte; en las soluciones la ruta local es `Path("..") / "datos"`):

```python
from pathlib import Path

URL_DATOS = ("https://raw.githubusercontent.com/fnavas/machinelearning-az/"
             "cuadernos-modernos/cuadernos/parte-02-regresion/datos/")

def cargar_csv(nombre):
    ruta = Path("datos") / nombre
    return pd.read_csv(ruta if ruta.exists() else URL_DATOS + nombre)
```

Botón de Colab:
`[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/fnavas/machinelearning-az/blob/cuadernos-modernos/cuadernos/<ruta del cuaderno>)`

## Estilo

- Todo en **español** (texto, títulos de gráficas, ejes, comentarios, nombres de variables cuando sea natural). Los nombres de columna de los CSV se dejan como están.
- Explicaciones claras y directas, pensadas para alguien que estudia matemáticas en la universidad: se puede usar álgebra lineal y cálculo, explicando cada paso.
- Gráficas con matplotlib/seaborn, títulos y ejes con unidades. Si los ejes tienen números grandes, formatearlos en miles (`FuncFormatter(lambda v, _: f"{v / 1000:,.0f} k")`). Juntar en una figura con varios paneles lo que se quiera comparar.
- Interpretar los resultados en markdown (qué significa un coeficiente, una métrica…), no solo mostrarlos.

## Antes de subir nada

1. Ejecutar cada cuaderno nuevo o modificado de principio a fin, guardando las salidas:
   `jupyter nbconvert --to notebook --execute --inplace <cuaderno>.ipynb`
2. Comprobar que no hay errores ni avisos y mirar las gráficas.
3. Comprobar que **cada cifra citada en el markdown coincide con la salida** del código.
4. Actualizar la tabla de `cuadernos/README.md` y, si hace falta, `requirements.txt`.
5. Commit en español explicando qué se añade, y push a `cuadernos-modernos`.

Versiones de referencia: Python 3.13 · numpy 2.5 · pandas 3.0 · scikit-learn 1.9 · matplotlib 3.11 · seaborn 0.13 · statsmodels 0.15 · mlxtend 0.25 · nltk 3.10 · tensorflow 2.22 · keras 3.16 · xgboost 3.5.

Ojo: en scikit-learn 1.10 `LogisticRegression` cambió `C` por `alpha` (= 1/C) y `penalty=None` por `alpha=0`. Si un cuaderno necesita cambiar la regularización, que funcione con las dos versiones (ver las soluciones de la sección 14). También `SVC(probability=True)` está obsoleto desde la 1.9: usar `CalibratedClassifierCV(SVC(), ensemble=False)` o `decision_function`.

## Hecho hasta ahora

- Parte 1 · Sección 2 — Preprocesado de datos (imputación, one-hot, escalado, ColumnTransformer)
- Parte 2 · Sección 4 — Regresión lineal simple
- Parte 2 · Sección 5 — Regresión lineal múltiple
- Parte 2 · Secciones 4 y 5 — Cuadernos `*_mas_ejemplos` con ejemplos resueltos adicionales (sin ejercicios)
- Parte 2 · Sección 6 — Regresión polinómica
- Parte 2 · Sección 7 — SVR
- Parte 2 · Sección 8 — Árbol de decisión
- Parte 2 · Sección 9 — Bosque aleatorio (incluye la comparación final de los modelos de la Parte 2)
- Parte 3 · Sección 14 — Regresión logística
- Parte 3 · Sección 15 — K-NN
- Parte 3 · Sección 16 — SVM
- Parte 3 · Sección 17 — SVM con núcleo
- Parte 3 · Sección 18 — Naive Bayes
- Parte 3 · Sección 19 — Árbol de clasificación
- Parte 3 · Sección 20 — Bosque aleatorio de clasificación (incluye la comparación final de los modelos de la Parte 3)
- Parte 4 · Sección 24 — K-Means
- Parte 4 · Sección 25 — Clustering jerárquico
- Parte 5 · Sección 28 — Apriori (usa `mlxtend`)
- Parte 5 · Sección 29 — Eclat
- Parte 6 · Sección 32 — UCB
- Parte 6 · Sección 33 — Muestreo de Thompson
- Parte 7 · Sección 36 — Procesamiento del lenguaje natural (usa `nltk`)
- Parte 8 · Sección 39 — Redes neuronales artificiales (usa `tensorflow`/`keras`)
- Parte 8 · Sección 40 — Redes neuronales convolucionales (las imágenes no se copian: se leen de la carpeta del curso o, en Colab, con `git sparse-checkout`)
- Parte 9 · Sección 43 — PCA
- Parte 9 · Sección 44 — LDA
- Parte 9 · Sección 45 — Kernel PCA
- Parte 10 · Sección 48 — Selección de modelos (validación cruzada, búsqueda en rejilla, validación anidada)
- Parte 10 · Sección 49 — XGBoost (usa `xgboost`; incluye el XGBoost desde cero comprobado con la librería)
- «Explicado para torpes», confusiones típicas y autoevaluación en los 28 cuadernos principales
- Guía (`guia/`): qué modelo uso, chuletas, glosario y laboratorio interactivo. Los controles de `ipywidgets` se guardan sin salida, porque GitHub no los muestra; las figuras fijas sí
- Proyecto 1 (`proyectos/`) — Precio de pisos, con datos inventados y sucios
- Proyecto 2 (`proyectos/`) — Bajas de un gimnasio: clasificación desequilibrada y umbral según costes, con datos inventados y sucios
