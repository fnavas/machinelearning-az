# Chuletas

Lo imprescindible de cada algoritmo en un vistazo. Si no recuerdas cómo funciona, abre el cuaderno: todos tienen un apartado **Explicado para torpes**.

Los valores de los parámetros son un punto de partida, no los mejores para tus datos.

## Regresión

### Regresión lineal simple y múltiple

Suma un tanto por cada variable y busca los tantos con menos error al cuadrado.

| | |
|---|---|
| **Va bien si** | relaciones más o menos rectas y necesidad de explicar cada efecto |
| **Va mal si** | hay curvas fuertes, valores muy extremos o variables casi repetidas |
| **¿Escalar?** | No (sí para comparar coeficientes) |
| **Mandos** | ninguno |
| **Cuaderno** | [Sección 4](../parte-02-regresion/04_regresion_lineal_simple.ipynb) y [sección 5](../parte-02-regresion/05_regresion_lineal_multiple.ipynb) |

```python
from sklearn.linear_model import LinearRegression

modelo = LinearRegression()
```

### Regresión polinómica

La lineal de siempre con columnas añadidas: x², x³...

| | |
|---|---|
| **Va bien si** | hay una curva suave y pocas variables |
| **Va mal si** | hay que predecir fuera del rango de los datos: se dispara |
| **¿Escalar?** | Sí, antes de las potencias |
| **Mandos** | `degree`: alto memoriza |
| **Cuaderno** | [Sección 6](../parte-02-regresion/06_regresion_polinomica.ipynb) |

```python
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

modelo = make_pipeline(StandardScaler(), PolynomialFeatures(degree=3), LinearRegression())
```

### SVR

Una curva con manga: lo que cae dentro no cuenta como error.

| | |
|---|---|
| **Va bien si** | hay pocos datos y una curva suave, con algún valor extremo |
| **Va mal si** | hay cientos de miles de filas: se hace muy lenta |
| **¿Escalar?** | **Sí, también la y** |
| **Mandos** | `C` y `gamma`: altas memorizan. `epsilon`: ancho de la manga |
| **Cuaderno** | [Sección 7](../parte-02-regresion/07_svr.ipynb) |

```python
from sklearn.compose import TransformedTargetRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

modelo = TransformedTargetRegressor(make_pipeline(StandardScaler(), SVR(C=10)), transformer=StandardScaler())
```

### Árbol de regresión

Preguntas de sí o no y, al final, la media del montón.

| | |
|---|---|
| **Va bien si** | hay que explicarlo con reglas |
| **Va mal si** | la relación es suave o hay que extrapolar |
| **¿Escalar?** | No |
| **Mandos** | `max_depth`, `min_samples_leaf` |
| **Cuaderno** | [Sección 8](../parte-02-regresion/08_arbol_de_decision.ipynb) |

```python
from sklearn.tree import DecisionTreeRegressor

modelo = DecisionTreeRegressor(max_depth=4)
```

### Bosque aleatorio (regresión)

La media de muchos árboles distintos.

| | |
|---|---|
| **Va bien si** | tienes una tabla con muchas variables y poco tiempo para ajustar |
| **Va mal si** | hay que extrapolar o explicar cada predicción |
| **¿Escalar?** | No |
| **Mandos** | `min_samples_leaf`, `max_features`. `n_estimators`: cuantos más, más estable |
| **Cuaderno** | [Sección 9](../parte-02-regresion/09_bosque_aleatorio.ipynb) |

```python
from sklearn.ensemble import RandomForestRegressor

modelo = RandomForestRegressor(n_estimators=300, n_jobs=-1)
```

## Clasificación

### Regresión logística

Suma puntos y los convierte en una probabilidad con una S.

| | |
|---|---|
| **Va bien si** | quieres un primer modelo, probabilidades y explicaciones |
| **Va mal si** | la frontera es claramente curva |
| **¿Escalar?** | Sí |
| **Mandos** | `C` (en scikit-learn 1.10, `alpha` = 1/C): cuánto se frenan los coeficientes |
| **Cuaderno** | [Sección 14](../parte-03-clasificacion/14_regresion_logistica.ipynb) |

```python
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(StandardScaler(), LogisticRegression())
```

### K-NN

Votan los K casos más parecidos.

| | |
|---|---|
| **Va bien si** | hay pocas variables y fronteras irregulares |
| **Va mal si** | hay muchas columnas o millones de filas |
| **¿Escalar?** | **Sí, imprescindible** |
| **Mandos** | `n_neighbors`: **pequeño** memoriza |
| **Cuaderno** | [Sección 15](../parte-03-clasificacion/15_k_vecinos.ipynb) |

```python
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=7))
```

### SVM lineal

La carretera más ancha entre las dos clases.

| | |
|---|---|
| **Va bien si** | las clases se separan con una recta, incluso con muchas variables |
| **Va mal si** | necesitas probabilidades directas |
| **¿Escalar?** | **Sí** |
| **Mandos** | `C`: alta, menos tolerancia a los errores |
| **Cuaderno** | [Sección 16](../parte-03-clasificacion/16_svm.ipynb) |

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

modelo = make_pipeline(StandardScaler(), SVC(kernel="linear"))
```

### SVM con núcleo

Lo mismo, pero deformando el espacio para poder curvar la frontera.

| | |
|---|---|
| **Va bien si** | hay pocos miles de datos y una frontera curva |
| **Va mal si** | hay cientos de miles de filas o hay que explicarlo |
| **¿Escalar?** | **Sí** |
| **Mandos** | `C` y `gamma`, buscadas juntas. Altas memorizan |
| **Cuaderno** | [Sección 17](../parte-03-clasificacion/17_kernel_svm.ipynb) |

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

modelo = make_pipeline(StandardScaler(), SVC(C=1, gamma="scale"))
```

### Naive Bayes

Un detective que multiplica pistas como si no tuvieran relación.

| | |
|---|---|
| **Va bien si** | hay textos, pocos datos o prisa |
| **Va mal si** | te importan las probabilidades exactas: salen demasiado seguras |
| **¿Escalar?** | No |
| **Mandos** | casi ninguno (`alpha` en el multinomial) |
| **Cuaderno** | [Sección 18](../parte-03-clasificacion/18_naive_bayes.ipynb) |

```python
from sklearn.naive_bayes import GaussianNB

modelo = GaussianNB()  # MultinomialNB() para textos
```

### Árbol de clasificación

Preguntas de sí o no y, al final, votación.

| | |
|---|---|
| **Va bien si** | hay que explicar cada decisión |
| **Va mal si** | quieres el máximo acierto: es inestable |
| **¿Escalar?** | No |
| **Mandos** | `max_depth`, `ccp_alpha` (poda) |
| **Cuaderno** | [Sección 19](../parte-03-clasificacion/19_arbol_de_clasificacion.ipynb) |

```python
from sklearn.tree import DecisionTreeClassifier

modelo = DecisionTreeClassifier(max_depth=3)
```

### Bosque aleatorio (clasificación)

Muchos árboles distintos votan.

| | |
|---|---|
| **Va bien si** | tienes una tabla de datos y quieres un buen resultado sin ajustar casi nada |
| **Va mal si** | hay que explicar cada decisión |
| **¿Escalar?** | No |
| **Mandos** | `min_samples_leaf`, `max_features` |
| **Cuaderno** | [Sección 20](../parte-03-clasificacion/20_bosque_aleatorio_clasificacion.ipynb) |

```python
from sklearn.ensemble import RandomForestClassifier

modelo = RandomForestClassifier(n_estimators=300, min_samples_leaf=10, n_jobs=-1)
```

### XGBoost

Árboles en fila: cada uno corrige lo que dejó mal el anterior.

| | |
|---|---|
| **Va bien si** | tienes una tabla mediana o grande y tiempo para ajustar |
| **Va mal si** | hay muy pocos datos o no vas a vigilar el sobreajuste |
| **¿Escalar?** | No |
| **Mandos** | `learning_rate` y `n_estimators` (van juntos), `max_depth` |
| **Cuaderno** | [Sección 49](../parte-10-seleccion-modelos/49_xgboost.ipynb) |

```python
from xgboost import XGBClassifier

modelo = XGBClassifier(learning_rate=0.05, n_estimators=300, max_depth=3)
```

### Red neuronal

Capas de neuronas que suman con pesos y deciden.

| | |
|---|---|
| **Va bien si** | hay muchísimos datos, o imágenes, texto o sonido |
| **Va mal si** | es una tabla normal: los árboles suelen igualarla con menos trabajo |
| **¿Escalar?** | **Sí** |
| **Mandos** | capas, neuronas, tasa de aprendizaje, épocas (con parada temprana) |
| **Cuaderno** | [Sección 39](../parte-08-deep-learning/39_redes_neuronales_artificiales.ipynb) |

```python
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(StandardScaler(), MLPClassifier((6, 6), early_stopping=True))
```

## Sin respuestas conocidas

### K-Means

Cada caso al centro más cercano y cada centro al medio de los suyos.

| | |
|---|---|
| **Va bien si** | los grupos son redondeados y de tamaño parecido |
| **Va mal si** | los grupos son alargados o hay muchos valores extremos |
| **¿Escalar?** | **Sí**, si las unidades son distintas |
| **Mandos** | `n_clusters`: con el codo y la silueta |
| **Cuaderno** | [Sección 24](../parte-04-clustering/24_k_means.ipynb) |

```python
from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(StandardScaler(), KMeans(n_clusters=5, n_init=10))
```

### Clustering jerárquico

Se juntan los dos más cercanos, una y otra vez.

| | |
|---|---|
| **Va bien si** | hay pocos datos y quieres ver el árbol antes de decidir cuántos grupos |
| **Va mal si** | hay decenas de miles de filas: no cabe en memoria |
| **¿Escalar?** | **Sí**, si las unidades son distintas |
| **Mandos** | `n_clusters`, `linkage` |
| **Cuaderno** | [Sección 25](../parte-04-clustering/25_clustering_jerarquico.ipynb) |

```python
from sklearn.cluster import AgglomerativeClustering

modelo = AgglomerativeClustering(n_clusters=5, linkage="ward")
```

### PCA

El mejor ángulo para una foto: donde los datos más se desparraman.

| | |
|---|---|
| **Va bien si** | hay muchas columnas relacionadas entre sí, o quieres dibujarlas |
| **Va mal si** | cada columna aporta algo distinto |
| **¿Escalar?** | **Sí, imprescindible** |
| **Mandos** | `n_components`: un número o un porcentaje de varianza |
| **Cuaderno** | [Sección 43](../parte-09-reduccion-dimension/43_pca.ipynb) |

```python
from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(StandardScaler(), PCA(n_components=0.95))
```

### LDA (necesita las clases)

El ángulo en el que mejor se separan los equipos.

| | |
|---|---|
| **Va bien si** | tienes clases y quieres resumir para distinguirlas |
| **Va mal si** | no tienes clases, o hay más variables que casos |
| **¿Escalar?** | No le afecta |
| **Mandos** | `n_components`: como mucho, clases − 1 |
| **Cuaderno** | [Sección 44](../parte-09-reduccion-dimension/44_lda.ipynb) |

```python
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

modelo = LinearDiscriminantAnalysis(n_components=2)
```

## Los que no siguen el molde

| Método | Idea | Úsalo para | Cuaderno |
|---|---|---|---|
| Apriori | Descarta lo raro y cuenta el resto | Reglas del tipo «si compra esto, compra aquello» | [Sección 28](../parte-05-reglas-asociacion/28_apriori.ipynb) |
| Eclat | Compara listas de tickets | Conjuntos frecuentes, sin reglas | [Sección 29](../parte-05-reglas-asociacion/29_eclat.ipynb) |
| UCB | Media + premio por poco conocido | Elegir entre opciones mientras pruebas, sin azar | [Sección 32](../parte-06-aprendizaje-refuerzo/32_ucb.ipynb) |
| Muestreo de Thompson | Cada opción saca un número de su abanico | Lo mismo, sin ajustar nada | [Sección 33](../parte-06-aprendizaje-refuerzo/33_muestreo_thompson.ipynb) |
| Bolsa de palabras | Contar palabras sin orden | Convertir textos en números | [Sección 36](../parte-07-nlp/36_procesamiento_lenguaje_natural.ipynb) |
| Red convolucional | Plantillas que se pasean por la foto | Imágenes, mejor con una red preentrenada | [Sección 40](../parte-08-deep-learning/40_redes_neuronales_convolucionales.ipynb) |
| Kernel PCA | Deforma y luego hace PCA | Resumir datos con forma curva | [Sección 45](../parte-09-reduccion-dimension/45_kernel_pca.ipynb) |

## El molde que sirve para casi todo

```python
from sklearn.model_selection import cross_val_score, train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

cross_val_score(modelo, X_train, y_train, cv=5).mean()   # para comparar modelos
modelo.fit(X_train, y_train)                             # el elegido, con todo el entrenamiento
modelo.score(X_test, y_test)                             # una sola vez, al final
```

---

[¿Qué modelo uso?](que_modelo_uso.md) · [Glosario](glosario.md) · [Laboratorio interactivo](laboratorio_interactivo.ipynb) · [Índice de cuadernos](../README.md)
