# ¿Qué modelo uso?

Un mapa para no quedarse en blanco delante de unos datos nuevos. No hay una respuesta única: esto te da **por dónde empezar**, y la validación cruzada decide después.

## Paso 1. ¿Qué me están preguntando?

```mermaid
flowchart TD
    A{"¿Tengo la respuesta correcta<br>de casos anteriores?"}
    A -->|Sí| B{"¿Qué quiero predecir?"}
    A -->|No| C{"¿Qué busco?"}
    A -->|"No, pero puedo probar<br>y ver qué pasa"| D["<b>Bandidos</b><br>Thompson o UCB<br>(Parte 6)"]
    B -->|"Una cantidad<br>(precio, salario)"| E["<b>Regresión</b><br>(Parte 2)"]
    B -->|"Una categoría<br>(compra o no compra)"| F["<b>Clasificación</b><br>(Parte 3)"]
    C -->|"Grupos de casos parecidos"| G["<b>Clustering</b><br>K-Means o jerárquico<br>(Parte 4)"]
    C -->|"Cosas que aparecen juntas"| H["<b>Reglas de asociación</b><br>Apriori o Eclat<br>(Parte 5)"]
    C -->|"Resumir muchas columnas<br>o poder dibujarlas"| I["<b>Reducción de dimensión</b><br>PCA o Kernel PCA<br>(Parte 9)"]
```

Si los datos son **textos**, primero se convierten en números (Parte 7). Si son **imágenes**, ve directamente a una red convolucional ya entrenada (Parte 8).

## Paso 2. ¿Con qué modelo empiezo?

```mermaid
flowchart TD
    A["Una referencia tonta:<br>decir siempre la media<br>o la clase más común"] --> B["Un modelo sencillo:<br>regresión lineal o logística"]
    B --> C{"¿Me basta con<br>ese acierto?"}
    C -->|Sí| D["Me lo quedo:<br>es fácil de explicar"]
    C -->|No| E{"¿Necesito poder<br>explicar cada decisión?"}
    E -->|Sí| F["Árbol poco profundo"]
    E -->|No| G["Bosque aleatorio<br>y después XGBoost"]
    G --> H{"¿Mejora claramente<br>al sencillo en<br>validación cruzada?"}
    H -->|Sí| I["Me quedo con él"]
    H -->|No| D
```

Casi nadie hace el primer paso, y es el más importante. En los clientes del banco (sección 39), decir siempre «se queda» ya acierta en torno al 80 %. Sin saberlo, un 81 % parece un buen resultado.

## Paso 3. Según lo que te importe

| Me importa sobre todo... | Regresión | Clasificación |
|---|---|---|
| Que se entienda | Lineal | Logística o árbol de profundidad 2-3 |
| Acertar con tablas de datos | Bosque aleatorio, XGBoost | Bosque aleatorio, XGBoost |
| Tener pocos datos | Lineal | Logística, Naive Bayes, SVM |
| Que entrene muy rápido | Lineal | Naive Bayes, logística |
| Una frontera o curva suave | Polinómica, SVR | SVM con núcleo |
| No tener que escalar | Árbol, bosque, XGBoost | Árbol, bosque, XGBoost, Naive Bayes |
| Textos | — | Naive Bayes multinomial, logística con TF-IDF |
| Imágenes | — | Red convolucional preentrenada |

## Paso 4. ¿Cómo mido si es bueno?

| Situación | Mira | No te fíes de |
|---|---|---|
| Regresión | MAE (se lee en las unidades del problema) y RMSE si los errores grandes duelen mucho | El R² de entrenamiento |
| Clasificación equilibrada | Exactitud | — |
| Clasificación desequilibrada | Sensibilidad, precisión, AUC | La exactitud a secas |
| Se escapa un caso y es grave (una enfermedad) | Sensibilidad | La precisión a secas |
| Una falsa alarma sale cara (bloquear una tarjeta) | Precisión | La sensibilidad a secas |
| Clustering | Silueta y, sobre todo, si los grupos tienen sentido | Que la inercia baje |

## Las cinco comprobaciones antes de creerte un resultado

1. ¿Es mejor que la referencia tonta?
2. ¿Todo lo que aprende de los datos está dentro del `Pipeline`?
3. ¿Hay alguna columna que solo se conoce **después** de saber la respuesta?
4. ¿La diferencia con el segundo mejor modelo es mayor que lo que varía entre pliegues?
5. ¿He mirado el test **una sola vez**?

---

[Chuletas de cada algoritmo](chuletas.md) · [Glosario](glosario.md) · [Laboratorio interactivo](laboratorio_interactivo.ipynb) · [Índice de cuadernos](../README.md)
