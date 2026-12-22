# Cuadernos modernos del curso

Cuadernos Jupyter en español que acompañan al curso **Machine Learning de A a la Z**. No sustituyen al código del curso, que sigue en las carpetas `Part X` de esta rama sin tocar, sino que lo amplían:

- **Teoría con fórmulas**, para entender qué hace cada algoritmo por dentro.
- **Exploración de los datos** antes de modelar.
- **Código actual de scikit-learn**: DataFrames con nombres de columna, `Pipeline`, `ColumnTransformer`, métricas y validación cruzada.
- **Versiones desde cero con NumPy**, comprobadas contra scikit-learn.
- **Ejercicios** al final de cada cuaderno, con sus soluciones en `soluciones/`.
- **«Explicado para torpes»** al principio: la idea sin fórmulas, con una comparación de la vida diaria y números pequeños.
- **Confusiones típicas y autoevaluación** antes de los ejercicios: cinco preguntas con la respuesta escondida y el porqué.

La regla para seguir el curso: mira el vídeo para entender la idea y usa el cuaderno para practicar y profundizar.

## Por dónde empezar

| Si quieres... | Abre |
|---|---|
| Entender una sección | Su cuaderno, por el apartado «Explicado para torpes» |
| Saber qué modelo usar | [¿Qué modelo uso?](guia/que_modelo_uso.md) |
| Repasar un algoritmo en un minuto | [Chuletas](guia/chuletas.md) |
| Recordar qué significaba una palabra | [Glosario](guia/glosario.md) |
| Mover los mandos y ver qué pasa | [Laboratorio interactivo](guia/laboratorio_interactivo.ipynb) (en Colab o en tu ordenador) |
| Practicar regresión sin el vídeo delante | [Proyecto 1: ¿cuánto vale este piso?](proyectos/01_precio_pisos.ipynb) y su [solución](proyectos/soluciones/01_precio_pisos_solucion.ipynb) |
| Practicar clasificación | [Proyecto 2: ¿qué socio se va a dar de baja?](proyectos/02_bajas_gimnasio.ipynb) y su [solución](proyectos/soluciones/02_bajas_gimnasio_solucion.ipynb) |

## Contenido

| Parte | Sección | Cuaderno | Soluciones |
|---|---|---|---|
| 1 · Preprocesado de datos | 2 · Preprocesado de datos | [02_preprocesado_de_datos](parte-01-preprocesado/02_preprocesado_de_datos.ipynb) | [soluciones](parte-01-preprocesado/soluciones/02_preprocesado_de_datos_soluciones.ipynb) |
| 2 · Regresión | 4 · Regresión lineal simple | [04_regresion_lineal_simple](parte-02-regresion/04_regresion_lineal_simple.ipynb) | [soluciones](parte-02-regresion/soluciones/04_regresion_lineal_simple_soluciones.ipynb) |
| 2 · Regresión | 4 · Más ejemplos | [04_regresion_lineal_simple_mas_ejemplos](parte-02-regresion/04_regresion_lineal_simple_mas_ejemplos.ipynb) | — |
| 2 · Regresión | 5 · Regresión lineal múltiple | [05_regresion_lineal_multiple](parte-02-regresion/05_regresion_lineal_multiple.ipynb) | [soluciones](parte-02-regresion/soluciones/05_regresion_lineal_multiple_soluciones.ipynb) |
| 2 · Regresión | 5 · Más ejemplos | [05_regresion_lineal_multiple_mas_ejemplos](parte-02-regresion/05_regresion_lineal_multiple_mas_ejemplos.ipynb) | — |
| 2 · Regresión | 6 · Regresión polinómica | [06_regresion_polinomica](parte-02-regresion/06_regresion_polinomica.ipynb) | [soluciones](parte-02-regresion/soluciones/06_regresion_polinomica_soluciones.ipynb) |
| 2 · Regresión | 7 · SVR | [07_svr](parte-02-regresion/07_svr.ipynb) | [soluciones](parte-02-regresion/soluciones/07_svr_soluciones.ipynb) |
| 2 · Regresión | 8 · Árbol de decisión | [08_arbol_de_decision](parte-02-regresion/08_arbol_de_decision.ipynb) | [soluciones](parte-02-regresion/soluciones/08_arbol_de_decision_soluciones.ipynb) |
| 2 · Regresión | 9 · Bosque aleatorio | [09_bosque_aleatorio](parte-02-regresion/09_bosque_aleatorio.ipynb) | [soluciones](parte-02-regresion/soluciones/09_bosque_aleatorio_soluciones.ipynb) |
| 3 · Clasificación | 14 · Regresión logística | [14_regresion_logistica](parte-03-clasificacion/14_regresion_logistica.ipynb) | [soluciones](parte-03-clasificacion/soluciones/14_regresion_logistica_soluciones.ipynb) |
| 3 · Clasificación | 15 · K-NN | [15_k_vecinos](parte-03-clasificacion/15_k_vecinos.ipynb) | [soluciones](parte-03-clasificacion/soluciones/15_k_vecinos_soluciones.ipynb) |
| 3 · Clasificación | 16 · SVM | [16_svm](parte-03-clasificacion/16_svm.ipynb) | [soluciones](parte-03-clasificacion/soluciones/16_svm_soluciones.ipynb) |
| 3 · Clasificación | 17 · SVM con núcleo | [17_kernel_svm](parte-03-clasificacion/17_kernel_svm.ipynb) | [soluciones](parte-03-clasificacion/soluciones/17_kernel_svm_soluciones.ipynb) |
| 3 · Clasificación | 18 · Naive Bayes | [18_naive_bayes](parte-03-clasificacion/18_naive_bayes.ipynb) | [soluciones](parte-03-clasificacion/soluciones/18_naive_bayes_soluciones.ipynb) |
| 3 · Clasificación | 19 · Árbol de clasificación | [19_arbol_de_clasificacion](parte-03-clasificacion/19_arbol_de_clasificacion.ipynb) | [soluciones](parte-03-clasificacion/soluciones/19_arbol_de_clasificacion_soluciones.ipynb) |
| 3 · Clasificación | 20 · Bosque aleatorio (y comparación final de la Parte 3) | [20_bosque_aleatorio_clasificacion](parte-03-clasificacion/20_bosque_aleatorio_clasificacion.ipynb) | [soluciones](parte-03-clasificacion/soluciones/20_bosque_aleatorio_clasificacion_soluciones.ipynb) |
| 4 · Clustering | 24 · K-Means | [24_k_means](parte-04-clustering/24_k_means.ipynb) | [soluciones](parte-04-clustering/soluciones/24_k_means_soluciones.ipynb) |
| 4 · Clustering | 25 · Clustering jerárquico | [25_clustering_jerarquico](parte-04-clustering/25_clustering_jerarquico.ipynb) | [soluciones](parte-04-clustering/soluciones/25_clustering_jerarquico_soluciones.ipynb) |
| 5 · Reglas de asociación | 28 · Apriori | [28_apriori](parte-05-reglas-asociacion/28_apriori.ipynb) | [soluciones](parte-05-reglas-asociacion/soluciones/28_apriori_soluciones.ipynb) |
| 5 · Reglas de asociación | 29 · Eclat | [29_eclat](parte-05-reglas-asociacion/29_eclat.ipynb) | [soluciones](parte-05-reglas-asociacion/soluciones/29_eclat_soluciones.ipynb) |
| 6 · Aprendizaje por refuerzo | 32 · UCB | [32_ucb](parte-06-aprendizaje-refuerzo/32_ucb.ipynb) | [soluciones](parte-06-aprendizaje-refuerzo/soluciones/32_ucb_soluciones.ipynb) |
| 6 · Aprendizaje por refuerzo | 33 · Muestreo de Thompson | [33_muestreo_thompson](parte-06-aprendizaje-refuerzo/33_muestreo_thompson.ipynb) | [soluciones](parte-06-aprendizaje-refuerzo/soluciones/33_muestreo_thompson_soluciones.ipynb) |
| 7 · Procesamiento del lenguaje natural | 36 · Clasificación de reseñas | [36_procesamiento_lenguaje_natural](parte-07-nlp/36_procesamiento_lenguaje_natural.ipynb) | [soluciones](parte-07-nlp/soluciones/36_procesamiento_lenguaje_natural_soluciones.ipynb) |
| 8 · Deep learning | 39 · Redes neuronales artificiales | [39_redes_neuronales_artificiales](parte-08-deep-learning/39_redes_neuronales_artificiales.ipynb) | [soluciones](parte-08-deep-learning/soluciones/39_redes_neuronales_artificiales_soluciones.ipynb) |
| 8 · Deep learning | 40 · Redes neuronales convolucionales | [40_redes_neuronales_convolucionales](parte-08-deep-learning/40_redes_neuronales_convolucionales.ipynb) | [soluciones](parte-08-deep-learning/soluciones/40_redes_neuronales_convolucionales_soluciones.ipynb) |
| 9 · Reducción de la dimensión | 43 · Análisis de componentes principales (PCA) | [43_pca](parte-09-reduccion-dimension/43_pca.ipynb) | [soluciones](parte-09-reduccion-dimension/soluciones/43_pca_soluciones.ipynb) |
| 9 · Reducción de la dimensión | 44 · Análisis discriminante lineal (LDA) | [44_lda](parte-09-reduccion-dimension/44_lda.ipynb) | [soluciones](parte-09-reduccion-dimension/soluciones/44_lda_soluciones.ipynb) |
| 9 · Reducción de la dimensión | 45 · Kernel PCA | [45_kernel_pca](parte-09-reduccion-dimension/45_kernel_pca.ipynb) | [soluciones](parte-09-reduccion-dimension/soluciones/45_kernel_pca_soluciones.ipynb) |
| 10 · Selección de modelos y boosting | 48 · Selección de modelos (validación cruzada y búsqueda en rejilla) | [48_seleccion_de_modelos](parte-10-seleccion-modelos/48_seleccion_de_modelos.ipynb) | [soluciones](parte-10-seleccion-modelos/soluciones/48_seleccion_de_modelos_soluciones.ipynb) |
| 10 · Selección de modelos y boosting | 49 · XGBoost | [49_xgboost](parte-10-seleccion-modelos/49_xgboost.ipynb) | [soluciones](parte-10-seleccion-modelos/soluciones/49_xgboost_soluciones.ipynb) |

## Cómo ejecutarlos

**En tu ordenador**, desde la carpeta `cuadernos/`:

```bash
python -m venv .venv
source .venv/bin/activate          # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Con [uv](https://docs.astral.sh/uv/) es más rápido: `uv venv && uv pip install -r requirements.txt && uv run jupyter lab`.

También puedes abrirlos en VS Code con la extensión de Jupyter.

**En Google Colab**, con el botón *Open in Colab* que hay al principio de cada cuaderno. Si no encuentran la carpeta `datos/`, los cuadernos descargan los CSV de GitHub automáticamente.

> El enlace de Colab y la descarga de datos apuntan a la rama `cuadernos-modernos`. Si cambias el nombre de la rama o la fusionas en otra, actualiza `URL_DATOS` y los enlaces.

## Versiones con las que se han probado

Python 3.13 · numpy 2.5 · pandas 3.0 · scikit-learn 1.9 · matplotlib 3.11 · seaborn 0.13 · statsmodels 0.15 · mlxtend 0.25 (Parte 5) · nltk 3.10 (Parte 7) · tensorflow 2.22 y keras 3.16 (Parte 8) · xgboost 3.5 (Parte 10) · ipywidgets 8.1 (laboratorio)

En diciembre de 2026 se volvieron a ejecutar todos los cuadernos principales con pandas 3.1 y scikit-learn 1.10, con los mismos resultados.

## Organización

```
cuadernos/
├── requirements.txt
├── guia/
│   ├── que_modelo_uso.md
│   ├── chuletas.md
│   ├── glosario.md
│   └── laboratorio_interactivo.ipynb   (necesita ipywidgets)
├── proyectos/                  problemas de principio a fin, con pistas
│   ├── datos/                  datos inventados y el script que los genera
│   ├── 01_precio_pisos.ipynb
│   ├── 02_bajas_gimnasio.ipynb
│   └── soluciones/
├── parte-01-preprocesado/
│   ├── datos/
│   ├── 02_preprocesado_de_datos.ipynb
│   └── soluciones/
├── parte-02-regresion/
│   ├── datos/                  copia de los CSV del curso
│   ├── 04_regresion_lineal_simple.ipynb
│   ├── 04_regresion_lineal_simple_mas_ejemplos.ipynb
│   ├── 05_regresion_lineal_multiple.ipynb
│   ├── 05_regresion_lineal_multiple_mas_ejemplos.ipynb
│   ├── 06_regresion_polinomica.ipynb
│   ├── 07_svr.ipynb
│   ├── 08_arbol_de_decision.ipynb
│   ├── 09_bosque_aleatorio.ipynb
│   └── soluciones/
├── parte-03-clasificacion/
│   ├── datos/
│   ├── 14_regresion_logistica.ipynb
│   ├── 15_k_vecinos.ipynb
│   ├── 16_svm.ipynb
│   ├── 17_kernel_svm.ipynb
│   ├── 18_naive_bayes.ipynb
│   ├── 19_arbol_de_clasificacion.ipynb
│   ├── 20_bosque_aleatorio_clasificacion.ipynb
│   └── soluciones/
├── parte-04-clustering/
│   ├── datos/
│   ├── 24_k_means.ipynb
│   ├── 25_clustering_jerarquico.ipynb
│   └── soluciones/
├── parte-05-reglas-asociacion/
│   ├── datos/
│   ├── 28_apriori.ipynb
│   ├── 29_eclat.ipynb
│   └── soluciones/
├── parte-06-aprendizaje-refuerzo/
│   ├── datos/
│   ├── 32_ucb.ipynb
│   ├── 33_muestreo_thompson.ipynb
│   └── soluciones/
├── parte-07-nlp/
│   ├── datos/
│   ├── 36_procesamiento_lenguaje_natural.ipynb
│   └── soluciones/
├── parte-08-deep-learning/
│   ├── datos/
│   ├── 39_redes_neuronales_artificiales.ipynb
│   ├── 40_redes_neuronales_convolucionales.ipynb   (las imágenes se leen de la carpeta del curso)
│   └── soluciones/
├── parte-09-reduccion-dimension/
│   ├── datos/
│   ├── 43_pca.ipynb
│   ├── 44_lda.ipynb
│   ├── 45_kernel_pca.ipynb
│   └── soluciones/
└── parte-10-seleccion-modelos/
    ├── datos/
    ├── 48_seleccion_de_modelos.ipynb
    ├── 49_xgboost.ipynb
    └── soluciones/
```

Cada parte del curso tendrá su carpeta `parte-XX-nombre` con la misma estructura.
