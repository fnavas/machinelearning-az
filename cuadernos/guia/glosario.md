# Glosario

Las palabras que más se repiten en el curso, dichas en cristiano. El término en inglés va entre paréntesis porque es el que verás en la documentación.

## Los datos

| Término | Qué es |
|---|---|
| **Variable** o característica (*feature*) | Una columna que se usa para predecir: la edad, los metros |
| **Objetivo** o etiqueta (*target*, *label*) | La columna que se quiere predecir |
| **Observación** (*sample*) | Una fila: una persona, un piso, un ticket |
| **Entrenamiento** (*train*) | Los datos con los que el modelo aprende |
| **Validación** (*validation*) | Los datos con los que comparas modelos y ajustas mandos |
| **Test** | El examen final. Se mira una vez |
| **Variable ficticia** (*dummy*, *one-hot*) | Un interruptor 0/1 por cada categoría |
| **Escalar**, estandarizar | Poner las columnas en una escala parecida: restar la media y dividir entre la desviación típica |
| **Imputar** | Rellenar un hueco con un valor razonable |
| **Valor atípico** (*outlier*) | Un dato muy alejado del resto. Puede ser un error o el caso más interesante |

## El aprendizaje

| Término | Qué es |
|---|---|
| **Parámetro** | Lo que aprende el modelo solo: los coeficientes, los pesos |
| **Hiperparámetro** | Lo que decides tú antes de entrenar: la K, la profundidad |
| **Función de coste** (*loss*) | El número que mide lo mal que lo hace. Entrenar es bajarlo |
| **Descenso de gradiente** | Bajar una montaña con niebla, a pasitos y siempre cuesta abajo |
| **Tasa de aprendizaje** (*learning rate*) | Lo largos que son esos pasos |
| **Época** (*epoch*) | Una pasada completa por todos los datos de entrenamiento |
| **Lote** (*batch*) | El puñado de datos que se mira antes de cada retoque |
| **Sobreajuste** (*overfitting*) | Aprenderse los datos de memoria: genial con lo visto, mal con lo nuevo |
| **Subajuste** (*underfitting*) | Quedarse corto: mal con lo visto y con lo nuevo |
| **Sesgo** (*bias*) | Error por ser demasiado simple. En una red es otra cosa: el número fijo que suma cada neurona |
| **Varianza** | Error por cambiar mucho según qué datos toquen |
| **Regularización** | Frenar al modelo para que no se complique más de la cuenta |
| **Supervisado / no supervisado** | Con respuestas conocidas / sin ellas |

## La evaluación

| Término | Qué es |
|---|---|
| **MAE** | Error medio, en las unidades del problema |
| **RMSE** | Parecido al MAE, pero castiga más los errores grandes |
| **R²** | Cuánto mejora a decir siempre la media. 1 es perfecto; 0, igual que la media; negativo, peor |
| **Exactitud** (*accuracy*) | Porcentaje de aciertos, contando todo |
| **Precisión** (*precision*) | De los que digo que sí, cuántos son sí |
| **Sensibilidad** (*recall*) | De los que son sí, a cuántos pillo |
| **F1** | Una nota que combina las dos anteriores y solo es alta si lo son ambas |
| **Matriz de confusión** | La tabla con los aciertos y los dos tipos de error |
| **Falso positivo** | Una falsa alarma |
| **Falso negativo** | Uno que se escapa |
| **Umbral** (*threshold*) | A partir de qué probabilidad digo que sí |
| **AUC** | Lo bien que ordena: 0,5 es al azar y 1, perfecto |
| **Validación cruzada** (*cross-validation*) | Varios exámenes con los mismos datos, y se hace la media |
| **Pliegue** (*fold*) | Cada uno de los montones de la validación cruzada |
| **Fuga de información** (*data leakage*) | El modelo ha visto algo que no debería: parte del test o de la respuesta |
| **Valor P** | Lo fácil que sería ver algo así, o más llamativo, si solo hubiera suerte |

## Los modelos

| Término | Qué es |
|---|---|
| **Coeficiente** | Cuánto cambia la predicción al subir una variable en 1, con las demás quietas |
| **Frontera de decisión** | La línea donde el modelo cambia de opinión |
| **Vectores de soporte** | Los puntos que sostienen la frontera de una SVM |
| **Núcleo** (*kernel*) | Una medida de parecido que permite trabajar como si hubiera más dimensiones |
| **Impureza** (Gini, entropía) | Lo mezcladas que están las clases en un montón |
| **Poda** | Quitar ramas de un árbol que casi no aportan |
| **Conjunto de modelos** (*ensemble*) | Varios modelos que deciden juntos |
| **Bagging** | Muchos modelos independientes, con datos sorteados, y se hace la media. Es la base del bosque |
| **Boosting** | Modelos en fila: cada uno corrige al anterior. Es el caso de XGBoost |
| **Fuera de la bolsa** (*out-of-bag*, OOB) | Los datos que no le tocaron a un árbol y sirven para examinarlo |
| **Centroide** | El centro de un grupo, la media de sus puntos |
| **Inercia** | Lo lejos que están los puntos de su centro, en total y al cuadrado |
| **Silueta** | Si cada punto está más a gusto en su grupo que en el de al lado: de −1 a 1 |
| **Dendrograma** | El árbol que dibuja en qué orden se juntaron los grupos |
| **Soporte, confianza, *lift*** | Si es frecuente, si se cumple, si es interesante de verdad |
| **Explorar / explotar** | Probar cosas nuevas / quedarse con lo que ya funciona |
| **Función de activación** | La que permite a una red doblar las líneas: ReLU, sigmoide |
| **Transferencia de aprendizaje** | Partir de una red ya entrenada y enseñarle solo lo último |

---

[¿Qué modelo uso?](que_modelo_uso.md) · [Chuletas](chuletas.md) · [Laboratorio interactivo](laboratorio_interactivo.ipynb) · [Índice de cuadernos](../README.md)
