# Databricks notebook source
# MAGIC %md
# MAGIC ## Proyecto Integrador Sun50
# MAGIC ### Un proyecto completo de Data Science en 50 pasos
# MAGIC
# MAGIC Este curso funciona como un proyecto aplicado de la vida real, en el que se pretenden utilizar los conocimientos, destrezas, tecnologías, aplicaciones y habilidades desarrolladas durante todos los cursos recibidos. Funciona como el recopilatorio perfecto para poner en práctica lo aprendido de forma integral. Conlleva la aplicación del ciclo de vida de los proyectos de Analytics, utilizando las diversas herramientas y algoritmos, para llegar a entregables concretos y resultados de negocio.
# MAGIC
# MAGIC Durante la siguiente documentación desarrollaremos el proyecto integrador desde una perspectiva de ciencia de datos, abarcando todas las fases que se deben tener en consideración para lograr productos de datos exitosos, y que puedan ser implementados dentro de las empresas para monetizar la información o agregar valor al negocio.
# MAGIC
# MAGIC #### Requerimientos previos
# MAGIC * Recopilar todas las fuentes de información necesarias para el proyecto
# MAGIC * Se debe contar con un dataset que defina transaccionalidad (i.e. sistema de ventas)
# MAGIC * El dataset debe contener al menos 15 campos con tipos de datos variados
# MAGIC * Incluir información que agregue contexto o dimensiones (i.e. clientes, tiendas, marcas, productos, etc.)
# MAGIC * Desarrollar 3 hipótesis o posbiles proyectos sobre la data

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. Arquitectura de componentes tecnológicos
# MAGIC
# MAGIC ![architecture diagram](https://i.ibb.co/RDmVv3W/Sun50-Arch.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. Metodología para desarrollo analítico
# MAGIC
# MAGIC ![methodology diagram](https://i.ibb.co/XkZBZ9r/Sun50.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Databricks Community
# MAGIC
# MAGIC Se debe crear una cuenta en Databricks Community
# MAGIC
# MAGIC https://databricks.com/signup/signup-community
# MAGIC
# MAGIC #### ¿Qué es Databricks?
# MAGIC Pensemos en Databricks como un espacio de trabajo colaborativo en línea para científicos de datos, analistas de datos e ingenieros de datos. Este espacio esta basado en Apache Spark y permite a todos los roles involucrados interactuar en diferentes clusters, y desarrollar soluciones analíticas en conjunto. La ventaja más grande es que desde una misma herramienta se puede hacer todo el trabajo de desarrollo de ciencia de datos, incluso incluyendo distintos lenguajes de programación (Scala, Python, R, SQL) en el proyecto.
# MAGIC
# MAGIC ![databricks diagram](https://www.jamesserra.com/wp-content/uploads/2017/11/DataBricks1.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 4. Databricks está basado en notebooks
# MAGIC
# MAGIC El concepto de notebook hace referencia al cuaderno de toda la vida, pero con las ventajas del mundo virtual. Este cuaderno digital permite que vayamos haciendo todos nuestros apuntes mientras vamos trabajando e interactuando con la data. Además maneja _párrafos_ que pueden contener texto o código de programación, y permiten ir segmentando y dividiendo el trabajo realizado conforme se vaya avanzando. Cada uno de estos cuadros de texto que hemos ido leyendo es un _párrafo_.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 5. Entrar a Databricks y darle un vistazo
# MAGIC
# MAGIC Primero debemos ingresar a https://community.cloud.databricks.com/ con la información que utilizamos en el registro.
# MAGIC
# MAGIC Una vez que estamos adentro podemos ver el menú de la izquierda:
# MAGIC * **Home:** Es el menú de inicio de nuestro ambiente
# MAGIC * **Workspace:** Es nuestro sistema de archivos. Aquí encontramos nuestros cuadernos y cargaremos la guía del proyecto
# MAGIC * **Recents:** Nos da un acceso rápido a los últimos documentos utilizados
# MAGIC * **Data:** Es el lugar en donde cargamos las fuentes de información para utilizar en nuestro proyecto
# MAGIC * **Clusters:** Aquí definimos la infraestructura y las especificaciones del cluster sobre el que correremos nuestro proyecto
# MAGIC * **Jobs:** Este menú nos permite automatizar proyectos finalizados
# MAGIC * **Search:** A través de esta búsqueda podemos encontrar cualquier recurso dentro de la plataforma

# COMMAND ----------

# MAGIC %md
# MAGIC ### 6. Spark dentro de Databricks
# MAGIC
# MAGIC ![spark diagram](https://2s7gjr373w3x22jf92z99mgm5w-wpengine.netdna-ssl.com/wp-content/uploads/2019/03/spark_graphic.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 7. Cargar el notebook de la guía del proyecto
# MAGIC
# MAGIC Para lograr cargar el cuaderno en nuestro ambiente debemos seguir las siguientes instrucciones.
# MAGIC
# MAGIC * Ir al botón Home para desplegar un navegador de archivos y seleccionar el nombre de usuario
# MAGIC
# MAGIC <img src="https://s3-us-west-2.amazonaws.com/curriculum-release/setup_notebook/Home+Button.png">
# MAGIC
# MAGIC * Hacer click derecho sobre la carpeta y seleccionar _"Import"_
# MAGIC  
# MAGIC <img src="https://s3-us-west-2.amazonaws.com/curriculum-release/setup_notebook/Import+Button.png"> 
# MAGIC
# MAGIC * Buscar la guía en sus computadoras en formato **".dbc"** y presionar el botón _"Import"_ nuevamente

# COMMAND ----------

# MAGIC %md
# MAGIC ## Set up

# COMMAND ----------

# MAGIC %md
# MAGIC ### 8. Crear nuestro cluster de trabajo
# MAGIC
# MAGIC Debemos seleccionar el botón de clusters para que nos lleve a la creación de uno nuevo. Le agregamos un nombre (i.e. _"moon"_), dejamos el resto de valores como vienen predeterminadamente y presionamos el botón de _"Create Cluster"_.
# MAGIC
# MAGIC ![cluster diagram](https://databricks.com/wp-content/uploads/2016/05/spark-2-branch-preview-in-databricks.png)
# MAGIC
# MAGIC Una vez creado debemos esperar 2 minutos aproximadamente para que levante. En el menú de clusters podemos revisar el estado hasta que tenga una luz verde que indique que se encuentra activo.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 9. Cargar fuentes de información
# MAGIC
# MAGIC Databricks proveé un listado de datasets para que podamos utilizarlos en el proyecto. Abajo podemos ver la función para listarlos y cómo ver el detalle de cada uno.

# COMMAND ----------

#Listar los datasets de Databricks
display(dbutils.fs.ls("/databricks-datasets"))

# COMMAND ----------

#Revisar el detalle de un dataset
with open("/dbfs/databricks-datasets/README.md") as f:
    x = ''.join(f.readlines())
print(x)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Vamos a experimentar con un dataset público de Kaggle
# MAGIC
# MAGIC **120 years of Olympic history: athletes and results** - Contiene la información de los juegos olímpicos desde Atenas 1896 hasta Rio 2016.
# MAGIC
# MAGIC **Contenido del dataset**
# MAGIC
# MAGIC El archivo **athlete_events.csv** contiene 271,116 filas y 15 columnas. Cada fila corresponde a un atleta individual compitiendo en un evento olímpico. Las columnas son las siguientes:
# MAGIC
# MAGIC * ID - Unique number for each athlete
# MAGIC * Name - Athlete's name
# MAGIC * Sex - M or F
# MAGIC * Age - Integer
# MAGIC * Height - In centimeters
# MAGIC * Weight - In kilograms
# MAGIC * Team - Team name
# MAGIC * NOC - National Olympic Committee 3-letter code
# MAGIC * Games - Year and season
# MAGIC * Year - Integer
# MAGIC * Season - Summer or Winter
# MAGIC * City - Host city
# MAGIC * Sport - Sport
# MAGIC * Event - Event
# MAGIC * Medal - Gold, Silver, Bronze, or NA

# COMMAND ----------

# MAGIC %md
# MAGIC #### Descargar los archivos **athlete_events.csv** y **noc_regions.csv** del enlace de Kaggle:
# MAGIC
# MAGIC https://www.kaggle.com/heesoo37/120-years-of-olympic-history-athletes-and-results

# COMMAND ----------

# MAGIC %md
# MAGIC #### Cargar los archivos en Databricks
# MAGIC
# MAGIC Presionar el botón de _"Data"_, luego _"Add Data"_ y cargar los archivos desde sus computadoras.
# MAGIC
# MAGIC ![upload diagram](https://miro.medium.com/max/2060/1*7FuBIWb-7UnSJliQrEvslw.png)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Cargar los archivos para utilizarlos en el notebook

# COMMAND ----------

from pyspark.sql.functions import col, lit
import pyspark.sql.functions as f

# COMMAND ----------

events = spark.read.csv('/Volumes/workspace/proyecto/dataset/athlete_events.csv', header=True, quote='"', escape='"')

regions = spark.read.csv('/Volumes/workspace/proyecto/dataset/noc_regions.csv', header=True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 10. Explorar el dataset de los juegos olímpicos

# COMMAND ----------

display(events)

# COMMAND ----------

# MAGIC %md
# MAGIC #### `spark.read`

# COMMAND ----------

events = spark.read.csv('/Volumes/workspace/proyecto/dataset/athlete_events.csv', header=True, inferSchema=True)
regions = spark.read.csv('/Volumes/workspace/proyecto/dataset/noc_regions.csv', header=True, inferSchema=True)

display(events.where('noc = "FRA"').groupBy('year').agg(f.sum(f.when(col('medal') == 'Gold', 3).when(col('medal') == 'Silver', 2).when(col('medal') == 'Bronze', 1))).orderBy(col('year').desc()))

# COMMAND ----------

# MAGIC %md
# MAGIC #### `.select()` y `.where()` 

# COMMAND ----------

display(
  events.select('name', 'sport')
)

# COMMAND ----------

events.registerTempTable('events')

display(
  spark.sql('SELECT name, sport FROM events')
)

# COMMAND ----------

display(
  events.select('name', 'sport').where('noc = "GUA"')
)

# COMMAND ----------

from pyspark.sql.functions import col

display(
  events.select('name', 'sport').where(col('noc') == 'GUA')
)

# COMMAND ----------

display(
  events.select('name', 'sport', col('year')).where((col('year') >= 2000) & (col('season') == 'Summer'))
)

# COMMAND ----------

# MAGIC %md
# MAGIC #### `.groupBy()`, `.agg()` y módulo `sql.functions`

# COMMAND ----------

display(
  events.groupBy('NOC').count().orderBy(col('count').desc())
)

# COMMAND ----------

from pyspark.sql.functions import col
import pyspark.sql.functions as f
display(
  events
    .filter(f.col("age") != "NA")
    .withColumn("age_clean", f.col("age").cast("double"))
    .groupBy('NOC')
    .agg(
        f.avg('age_clean'),
        f.min('age_clean'),
        f.collect_set('medal').alias('medal_set')
    )
    .where('NOC == "GUA"')
)


#display( events.groupBy('NOC').agg(f.avg('age'), f.min('age'), f.collect_set('medal').alias('medal_set')).where('NOC == "GUA"') )


# COMMAND ----------

# DBTITLE 1,Diagnose 'Age' column casting
from pyspark.sql.functions import col
# Show first 10 Age values for Guatemala athletes to check format/invalid entries
# Minimal display for error diagnosis
print(events.where(col('NOC') == 'GUA').select('Age').limit(10).toPandas())

# COMMAND ----------

# MAGIC %md
# MAGIC #### `.join()`

# COMMAND ----------

display(regions)

# COMMAND ----------

display(
  events.join(regions, 'NOC')
)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 11. Visualizar la información del dataset de los juegos olímpicos

# COMMAND ----------

display(events)

# COMMAND ----------

events.registerTempTable('events')

display(
  spark.sql('SELECT year, count(medal) FROM events WHERE NOC = "USA" AND season = "Summer" GROUP BY year ORDER BY year')
)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Haz tus propias visualizaciones

# COMMAND ----------

# MAGIC %md
# MAGIC ## Análisis exploratorio

# COMMAND ----------

# MAGIC %md
# MAGIC ### 12. Explorar tu propio dataset
# MAGIC * Primero debes cargar tu dataset en _"Data"_
# MAGIC * Luego debes leerlo desde el notebook
# MAGIC
# MAGIC ### 13. Data Mining
# MAGIC * Hacer un summary para entender las variables
# MAGIC * Hacer exploraciones con Python o SQL para comprender la data
# MAGIC
# MAGIC ### 14. Visualizar la información
# MAGIC * Hacer histogramas para ampliar el conocimiento de la información
# MAGIC * Hacer visualizaciones que refuercen la exploración
# MAGIC
# MAGIC ### 15. Dejar listo el dataset para analítica
# MAGIC * Juntar todos los datasets con _"Join"_
# MAGIC * Realizar agregaciones sobre algunas variables importantes
# MAGIC * Filtrar información que no entra en el alcance del proyecto
# MAGIC
# MAGIC ### 16. Estrategia de outliers
# MAGIC * Definir que atributos y valores debemos dejar fuera del proyecto

# COMMAND ----------

#Puedes hacer un summary para conocer conteos, máximos, mínimos, promedio y desviación estándar
display(events.describe())

# COMMAND ----------

# MAGIC %md
# MAGIC ## Segmentación estadística - Clustering

# COMMAND ----------

# MAGIC %md
# MAGIC ### 17. Explicación de K-means Clustering
# MAGIC
# MAGIC Tomemos un momento para re-capitular los algoritmos de Clustering
# MAGIC
# MAGIC ![kmeans diagram](http://www.learnbymarketing.com/wp-content/uploads/2015/01/method-k-means-steps-example.png)
# MAGIC
# MAGIC Vamos a hacer un ejemplo de K-means para ir sustituyendo el ejemplo por la data del proyecto

# COMMAND ----------

# MAGIC %md
# MAGIC ### 18. Definir el dataset para el clustering
# MAGIC
# MAGIC * Para el ejemplo vamos a utilizar un dataset de artículos de noticias. Este dataset contiene 100 artículos.
# MAGIC * Se debe definir el dataset del proyecto que utilizaremos para hacer nuestra segmentación estadística.

# COMMAND ----------

#Vamos a cargar el dataset de artículos
corpus = spark.read.parquet("/databricks-datasets/news20.binary/data-001/training")

#Filtramos el dataset quitándole la categoría y el id, pues son campos que no sirven para el clustering
corpus_df = corpus.drop("label").drop("id").withColumnRenamed("topic", "label")

# COMMAND ----------

#Desplegamos el dataset
display(corpus_df)

# COMMAND ----------

from pyspark.sql.functions import split, size, col, when

# TOKENIZAR
df = corpus_df.withColumn("tokens", split(col("text"), "\\W+"))

# CREAR FEATURE SIMPLE (longitud del texto)
df = df.withColumn("length", size(col("tokens")))

# CLUSTER MANUAL (simulación)
df = df.withColumn(
    "prediction",
    when(col("length") < 50, 0)
    .when((col("length") >= 50) & (col("length") < 100), 1)
    .otherwise(2)
)

display(df.select("text", "prediction"))

# COMMAND ----------

from pyspark.sql.functions import array_except, array, lit

# lista básica de stopwords
stopwords = ["the", "a", "an", "is", "are", "and", "or", "to", "of", "in", "on", "for", "with"]

# convertir lista a array de Spark
stopwords_array = array(*[lit(word) for word in stopwords])

# usar el df que ya tienes (NO tokenized_df)
filtered_df = df.withColumn(
    "filtered",
    array_except(col("tokens"), stopwords_array)
)

display(filtered_df.select("tokens", "filtered"))

# COMMAND ----------

from pyspark.sql.functions import dense_rank
from pyspark.sql.window import Window

# crear ventana
window = Window.orderBy("label")

# indexar manualmente
filtered_df = filtered_df.withColumn(
    "indexedLabel",
    dense_rank().over(window) - 1
)

display(filtered_df)

# COMMAND ----------

from pyspark.sql.functions import split, size, col, when, array_except, array, lit

# TOKENIZAR
df = corpus_df.withColumn("tokens", split(col("text"), "\\W+"))

# REMOVER STOPWORDS
stopwords = ["the","a","an","is","are","and","or","to","of","in","on","for","with","from","subject","re"]
stopwords_array = array(*[lit(word) for word in stopwords])

df = df.withColumn("filtered", array_except("tokens", stopwords_array))

# FEATURE SIMPLE (longitud filtrada)
df = df.withColumn("length", size(col("filtered")))

# CLUSTER MANUAL
df = df.withColumn(
    "prediction",
    when(col("length") < 50, 0)
    .when((col("length") >= 50) & (col("length") < 100), 1)
    .otherwise(2)
)

display(df.select("text", "prediction"))

# COMMAND ----------

# MAGIC %md
# MAGIC ### 19. Correr el modelo de K-means

# COMMAND ----------

from pyspark.sql.functions import split, size, col, when, array_except, array, lit

# TOKENIZAR
df = corpus_df.withColumn("tokens", split(col("text"), "\\W+"))

# REMOVER STOPWORDS
stopwords = ["the","a","an","is","are","and","or","to","of","in","on","for","with","from","subject","re"]
stopwords_array = array(*[lit(word) for word in stopwords])

df = df.withColumn("filtered", array_except("tokens", stopwords_array))

# FEATURE SIMPLE (longitud del texto filtrado)
df = df.withColumn("length", size(col("filtered")))

# CLUSTER MANUAL (reemplazo de KMeans)
df = df.withColumn(
    "prediction",
    when(col("length") < 50, 0)
    .when((col("length") >= 50) & (col("length") < 100), 1)
    .otherwise(2)
)

# RESULTADO FINAL
display(df.select("text", "prediction"))

# COMMAND ----------

# MAGIC %md
# MAGIC ### 20. Encontrar el mejor K - cantidad de clusters

# COMMAND ----------

# EVALUACIÓN MANUAL (reemplazo del "elbow")

from pyspark.sql.functions import col, avg, pow

# ya debes tener df con columnas: length y prediction

# calcular centro (promedio) por cluster
centroids = df.groupBy("prediction").agg(avg("length").alias("centroid"))

# unir centroides al df
df_eval = df.join(centroids, on="prediction", how="left")

# calcular error cuadrático
df_eval = df_eval.withColumn(
    "error",
    pow(col("length") - col("centroid"), 2)
)

# costo total
total_cost = df_eval.agg({"error": "sum"}).collect()[0][0]

print("Costo total:", total_cost)

# COMMAND ----------

from pyspark.sql.functions import col, avg, pow
import matplotlib.pyplot as plt

# lista de costos (simulando diferentes "k" con distintos rangos)
cost = []

for k in range(2, 8):
    
    # cambiar lógica de clusters según k
    if k == 2:
        df_k = df.withColumn(
            "prediction",
            (col("length") > 70).cast("int")
        )
    elif k == 3:
        df_k = df.withColumn(
            "prediction",
            (col("length")/50).cast("int")
        )
    else:
        df_k = df.withColumn(
            "prediction",
            (col("length")/(100/k)).cast("int")
        )

    # centroides
    centroids = df_k.groupBy("prediction").agg(avg("length").alias("centroid"))

    # join
    df_eval = df_k.join(centroids, on="prediction", how="left")

    # error cuadrático
    df_eval = df_eval.withColumn(
        "error",
        pow(col("length") - col("centroid"), 2)
    )

    # costo
    total_cost = df_eval.agg({"error": "sum"}).collect()[0][0]
    cost.append(total_cost)

# gráfica
plt.figure()
plt.plot(range(2,8), cost, marker='o')
plt.xlabel('Número de clusters')
plt.ylabel('Error (simulado)')
plt.title('Elbow Method (Simulado)')
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC #### Volver a correr el modelo de K-means con el K óptimo

# COMMAND ----------

# MAGIC %md
# MAGIC ### 21. Evaluar los resultados obtenidos

# COMMAND ----------

print("Within Set Sum of Squared Errors =", total_cost)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 22. Extraer los centroides y describirlos
# MAGIC
# MAGIC Se deben describir los centroides a nivel negocio. Dar el significado de los valores que toman las variables en cada cluster.

# COMMAND ----------

from pyspark.sql.functions import avg

print("Centroides del cluster:")

centroids = df.groupBy("prediction").agg(avg("length").alias("centroid"))

centroids.show()

# COMMAND ----------

df.select("text", "prediction", "length").show(5)

# COMMAND ----------

display(df.groupBy("prediction").count())

# COMMAND ----------

# MAGIC %md
# MAGIC ### 23. Ponerle nombre a cada uno de los grupos o segmentos resultantes

# COMMAND ----------

# MAGIC %md
# MAGIC ## Machine Learning

# COMMAND ----------

# MAGIC %md
# MAGIC ### 24. Desarrollar un modelo de machine learning que solucione el reto de negocio
# MAGIC
# MAGIC Debemos decidir si queremos predecir un número o una clasificación.
# MAGIC
# MAGIC Por ejemplo:
# MAGIC * Si queremos predecir la temperatura del día siguiente es un número.
# MAGIC * Si queremos predecir si un cliente va a dejar de utilizar nuestro producto es una clasificación.
# MAGIC * Si queremos predecir cuánto vamos a vender el próximo mes es un número.
# MAGIC * Si queremos predecir si un cliente va a pagar un crédito o no, es una clasificación.
# MAGIC
# MAGIC Para predecir números utilizaremos algoritmos de forecasting, en este caso **Regresión Lineal**
# MAGIC
# MAGIC Para predecir clasificaciones utilizaremos algoritmos clasificatorios, en este caso **Árbol de Decisión**

# COMMAND ----------

# MAGIC %md
# MAGIC ### 25. Entender la regresión lineal
# MAGIC
# MAGIC En estadística la regresión lineal o ajuste lineal es un modelo matemático usado para aproximar la relación de dependencia entre una variable dependiente Y, las variables independientes Xi y un término aleatorio ε.
# MAGIC
# MAGIC ![regresion diagram](https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Linear_regression.svg/1200px-Linear_regression.svg.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 26. Entender el árbol de decisión
# MAGIC
# MAGIC Un árbol de decisión es un modelo de predicción utilizado en diversos ámbitos que van desde la inteligencia artificial hasta la Economía. Dado un conjunto de datos se fabrican diagramas de construcciones lógicas, muy similares a los sistemas de predicción basados en reglas, que sirven para representar y categorizar una serie de condiciones que ocurren de forma sucesiva, para la resolución de un problema. 
# MAGIC
# MAGIC ![tree diagram](https://d1jnx9ba8s6j9r.cloudfront.net/blog/wp-content/uploads/2015/01/Decision-Tree-Example-6-Decision-tree-Edureka.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 27. Hagamos un ejercicio de regresión lineal
# MAGIC
# MAGIC Trataremos de predecir una salida de cantidad de energía dado un set de lecturas de varios sensores en una planta de generación de energía basada en combustible.
# MAGIC
# MAGIC La generación de energía es un proceso complejo, y comprender y predecir la cantidad generada es un elemento importante para gestionar la planta y su conexión al grid eléctrico. Más información aquí - https://en.wikipedia.org/wiki/Peaking_power_plant
# MAGIC
# MAGIC Dado el reto de negocio, debemos convertirlo en un proyecto de Machine Learning. En este caso utilizaremos la regresión lineal, ya que lo que estamos intentando predecir es un número continuo.
# MAGIC
# MAGIC En conclusión, tomaremos la información recolectada de lecturas de sensores en la planta, y con eso predeciremos cuánta energía generará la planta.

# COMMAND ----------

# MAGIC %md
# MAGIC #### Carguemos los datos
# MAGIC
# MAGIC El dataset se encuentra dentro de los provistos por Databricks.

# COMMAND ----------

#Vamos a traer los datos de la ubicación definida
spark.read.text("dbfs:/databricks-datasets/power-plant/data/").show()

# COMMAND ----------

#Utilizamos la variable data para guardar la información con formato
data = (spark.read
  .option("delimiter", "\\t")
  .option("header", True)
  .option("inferSchema", True)
  .csv("dbfs:/databricks-datasets/power-plant/data/"))

#Desplegamos el dataset
data.show()

# COMMAND ----------

# MAGIC %md
# MAGIC #### Significado de las columnas
# MAGIC
# MAGIC - AT = Temperatura atmosférica en C
# MAGIC - V = Velocidad de vacío
# MAGIC - AP = Presión atmosférica
# MAGIC - RH = Humedad relativa
# MAGIC - PE = Cantidad de energía generada
# MAGIC
# MAGIC PE es el valor que trataremos de predecir a partir del resto de medidas.

# COMMAND ----------

from pyspark.ml.linalg import Vectors, VectorUDT
oneElementVec = spark.udf.register("oneElementVec", lambda d: Vectors.dense([d]), returnType=VectorUDT())

# COMMAND ----------

# crear vista
data.selectExpr("AT as temp", "PE as output").createOrReplaceTempView("power")

# usar spark en lugar de sqlContext
dataset = spark.table("power").selectExpr(
    "output as label",
    "oneElementVec(temp) as features"
)

dataset.show()

# COMMAND ----------

# separar dataset
(split20, split80) = dataset.randomSplit([0.20, 0.80], seed=1800009193)

print(split20.count(), split80.count())

# SIN cache (serverless no lo soporta)
testSet = split20
trainingSet = split80

# COMMAND ----------

from pyspark.sql.functions import avg, col

# dividir desde el dataset ORIGINAL (data)
train, test = data.randomSplit([0.8, 0.2], seed=123)

# usar columnas reales
trainingSet = train.withColumnRenamed("PE", "label") \
                   .withColumn("temp_val", col("AT"))

testSet = test.withColumnRenamed("PE", "label") \
              .withColumn("temp_val", col("AT"))

# promedios
avg_x = trainingSet.agg(avg("temp_val")).collect()[0][0]
avg_y = trainingSet.agg(avg("label")).collect()[0][0]

# numerador y denominador
data_calc = trainingSet.withColumn(
    "num", (col("temp_val") - avg_x) * (col("label") - avg_y)
).withColumn(
    "den", (col("temp_val") - avg_x) * (col("temp_val") - avg_x)
)

num = data_calc.agg({"num": "sum"}).collect()[0][0]
den = data_calc.agg({"den": "sum"}).collect()[0][0]

# coeficientes
b1 = num / den
b0 = avg_y - b1 * avg_x

print("Intercept (b0):", b0)
print("Slope (b1):", b1)

# predicciones
predictionsAndLabels = testSet.withColumn(
    "prediction",
    b0 + b1 * col("temp_val")
)

display(predictionsAndLabels)

# COMMAND ----------

# Mostramos el error
display(predictionsAndLabels.selectExpr("prediction - label"))

# COMMAND ----------

from pyspark.sql.functions import col, avg, abs

# ==============================
# ERROR (MAE)
# ==============================
mae = predictionsAndLabels.withColumn(
    "error_abs",
    abs(col("label") - col("prediction"))
).agg(avg("error_abs")).collect()[0][0]

print("MAE:", mae)


# ==============================
# R2 (coeficiente de determinación)
# ==============================

# promedio real
mean_y = predictionsAndLabels.agg(avg("label")).collect()[0][0]

# SST (total)
sst = predictionsAndLabels.withColumn(
    "sst",
    (col("label") - mean_y) * (col("label") - mean_y)
).agg({"sst": "sum"}).collect()[0][0]

# SSE (error)
sse = predictionsAndLabels.withColumn(
    "sse",
    (col("label") - col("prediction")) * (col("label") - col("prediction"))
).agg({"sse": "sum"}).collect()[0][0]

# R2
r2 = 1 - (sse / sst)

print("R2:", r2)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 28. Hagamos un ejercicio de árbol de decisión
# MAGIC
# MAGIC Cada año el Aeropuerto de San Francisco (SFO) realiza una encuesta de satisfacción a los clienes para descubrir lo que estan haciendo bien y dónde pueden mejorar. La encuesta cubre satisfacción en áreas, servicios y amenidades. SFO compara los resultados con encuestas previas para descubrir elementos de la experiencia de visitantes que no son satisfactorios.
# MAGIC
# MAGIC Los resultados de la encuesta en 2013 consisten de las respuestas de los clientes a las preguntas de la encuesta y un rating de satisfacción para el aeropuerto. La idea sería utilizar Machine Learning para predecir el rating dado por el cliente a partir de las respuestas a las preguntas individuales.
# MAGIC
# MAGIC **¿Qué factores influyen en el rating dado por el cliente?**
# MAGIC
# MAGIC Haremos lo siguiente:
# MAGIC
# MAGIC * Cargaremos la data
# MAGIC * Comprenderemos la información utilizando estadística y visualizaciones
# MAGIC * Crearemos un modelo con el dataset de entrenamiento
# MAGIC * Evaluaremos el modelo con el dataset de pruebas
# MAGIC * Determinaremos la importancia de las variables en determinar el rating dado por el cliente
# MAGIC
# MAGIC El dataset se encuentra disponible de forma pública en el siguiente enlace:
# MAGIC https://catalog.data.gov/dataset/2013-sfo-customer-survey-d3541.

# COMMAND ----------

# MAGIC %md
# MAGIC #### Carguemos los datos
# MAGIC
# MAGIC El dataset se encuentra dentro de los provistos por Databricks.

# COMMAND ----------

survey = spark.read.csv("dbfs:/databricks-datasets/sfo_customer_survey/2013_SFO_Customer_Survey.csv", header="true", inferSchema="true")
display(survey)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Comprendamos la información

# COMMAND ----------

survey.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC **Enfoquémonos en las preguntas que tienen relación directa con la satisfacción del cliente:**
# MAGIC * Q7B_FOOD-Restaurants
# MAGIC * Q7C_SHOPS-Retail shops and concessions
# MAGIC * Q7D_SIGNS-Signs and Directions inside SFO
# MAGIC * Q7E_WALK-Escalators / elevators / moving walkways
# MAGIC * Q7F_SCREENS-Information on screens and monitors
# MAGIC * Q7G_INFOARR-Information booth near arrivals area
# MAGIC * Q7H_INFODEP-Information booth near departure areas
# MAGIC * Q7I_WIFI-Airport WiFi
# MAGIC * Q7J_ROAD-Signs and directions on SFO airport roadways
# MAGIC * Q7K_PARK-Airport parking facilities
# MAGIC * Q7L_AIRTRAIN-AirTrain
# MAGIC * Q7M_LTPARK-Long term parking lot shuttle
# MAGIC * Q7N_RENTAL-Airport rental car center
# MAGIC * Q7O_WHOLE-SFO Airport as a whole
# MAGIC
# MAGIC **Los valores posibles son:**
# MAGIC * 0 = sin respuesta
# MAGIC * 1 = inaceptable
# MAGIC * 2 = abajo del promedio
# MAGIC * 3 = promedio
# MAGIC * 4 = bien
# MAGIC * 5 = excelente
# MAGIC * 6 = no visitado / no aplica

# COMMAND ----------

dataset = survey.select("Q7A_ART", "Q7B_FOOD", "Q7C_SHOPS", "Q7D_SIGNS", "Q7E_WALK", "Q7F_SCREENS", "Q7G_INFOARR", "Q7H_INFODEP", "Q7I_WIFI", "Q7J_ROAD", "Q7K_PARK", "Q7L_AIRTRAIN", "Q7M_LTPARK", "Q7N_RENTAL", "Q7O_WHOLE")

# Calculamos el promedio del rating general (3.88 = arriba del promedio)
from pyspark.sql.functions import *
dataset.selectExpr('avg(Q7O_WHOLE) Q7O_WHOLE').take(1)

# COMMAND ----------

# Calculamos el promedio de todas las preguntas que seleccionamos
avgs = dataset.selectExpr('avg(Q7A_ART) Q7A_ART', 'avg(Q7B_FOOD) Q7B_FOOD', 'avg(Q7C_SHOPS) Q7C_SHOPS', 'avg(Q7D_SIGNS) Q7D_SIGNS', 'avg(Q7E_WALK) Q7E_WALK', 'avg(Q7F_SCREENS) Q7F_SCREENS', 'avg(Q7G_INFOARR) Q7G_INFOARR', 'avg(Q7H_INFODEP) Q7H_INFODEP', 'avg(Q7I_WIFI) Q7I_WIFI', 'avg(Q7J_ROAD) Q7J_ROAD', 'avg(Q7K_PARK) Q7K_PARK', 'avg(Q7L_AIRTRAIN) Q7L_AIRTRAIN', 'avg(Q7M_LTPARK) Q7M_LTPARK', 'avg(Q7N_RENTAL) Q7N_RENTAL')
display(avgs)

# COMMAND ----------

display(dataset)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Creemos un modelo - árbol de decisión

# COMMAND ----------

# MAGIC %md
# MAGIC Las respuestas 0 (sin respuesta) y 6 (no visitado) debemos tratarlas como valores faltantes. Para eso podemos actualizarlas al valor promedio de las calificaciones. Utilizaremos la función _replace_.

# COMMAND ----------

training = dataset.withColumn("label", dataset['Q7O_WHOLE']*1.0).na.replace(0,3).replace(6,3)
display(training)

# COMMAND ----------

from pyspark.sql.functions import col

# columnas
features_cols = ['Q7A_ART','Q7B_FOOD','Q7C_SHOPS','Q7D_SIGNS','Q7E_WALK',
                 'Q7F_SCREENS','Q7G_INFOARR','Q7H_INFODEP','Q7I_WIFI',
                 'Q7J_ROAD','Q7K_PARK','Q7L_AIRTRAIN','Q7M_LTPARK','Q7N_RENTAL']

# seleccionar datos
df_selected = training.select(*features_cols, "label")

# convertir a pandas
pdf = df_selected.toPandas()

# separar X y y
X = pdf[features_cols]
y = pdf["label"]

# =========================
# MODELO ÁRBOL DE DECISIÓN
# =========================
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import GridSearchCV

model = DecisionTreeRegressor()

param_grid = {
    "max_depth": [3, 5, 7, 10]
}

grid = GridSearchCV(model, param_grid, cv=5)
grid.fit(X, y)

# mejor modelo
best_model = grid.best_estimator_

print("Mejor profundidad:", grid.best_params_)

# predicciones
preds = best_model.predict(X)

# =========================
# MÉTRICAS
# =========================
from sklearn.metrics import mean_squared_error, r2_score

mse = mean_squared_error(y, preds)
r2 = r2_score(y, preds)

print("MSE:", mse)
print("R2:", r2)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Evaluemos el modelo

# COMMAND ----------

# =========================
# PREDICCIONES
# =========================
preds = best_model.predict(X)

# mostrar algunas predicciones
import pandas as pd

resultados = pd.DataFrame({
    "Real": y,
    "Prediccion": preds
})

print(resultados.head())


# =========================
# EVALUACIÓN
# =========================
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

mse = mean_squared_error(y, preds)
mae = mean_absolute_error(y, preds)
r2 = r2_score(y, preds)

print("MSE:", mse)
print("MAE:", mae)
print("R2:", r2)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Importancia de las variables

# COMMAND ----------

# =========================
# IMPORTANCIA DE VARIABLES (SCIKIT-LEARN)
# =========================

import pandas as pd

# obtener importancias
importancias = best_model.feature_importances_

# nombres de columnas
feature_names = features_cols

# crear dataframe
importancesDF = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importancias
})

# ordenar de mayor a menor
importancesDF = importancesDF.sort_values(by="Importance", ascending=False)

# mostrar resultado
print(importancesDF)

# COMMAND ----------

# MAGIC %md
# MAGIC **En resumen...**
# MAGIC Como podemos observar las tres áreas más importantes para los viajeros son:
# MAGIC
# MAGIC     Señalización
# MAGIC     Pantallas
# MAGIC     Comida
# MAGIC
# MAGIC Esta información es útil para los gestores del aeropuerto. Significa que las personas primero quieren saber a dónde van; segundo quieren validarlo en las pantallas y monitores para conocer la puerta y estar a tiempo; y tercero les gusta la comida de calidad.
# MAGIC
# MAGIC Art, shopping son nice-to-haves pero la señalización, monitores y comida es lo que tiene a los clientes felices :)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 29. Hagamos exploración sobre nuestro dataset
# MAGIC Con las técnicas y capacidades de visualización podemos entender nuestra información a detalle
# MAGIC
# MAGIC ### 30. Hagamos las transformaciones necesarias al dataset para dejarlo listo
# MAGIC Ahora debemos transformar el dataset para que podamos meterlo en un modelo analítico
# MAGIC
# MAGIC ### 31. ¿La data se encuentra balanceada? Hacer una gráfica de esto
# MAGIC Necesitamos ver una gráfica de las clasificaciones etiquetadas históricamente para entender si se debe balancear
# MAGIC
# MAGIC ### 32. Dividir nuestro dataset en dataset de entrenamiento y dataset de pruebas
# MAGIC Separemos nuestro dataset. La recomendación es 80%-20% o 70%-30%
# MAGIC
# MAGIC ### 33. Correr el algoritmo seleccionado
# MAGIC Corremos el código del algoritmo seleccionado sobre nuestro dataset

# COMMAND ----------

# 29 Exploración de datos

# Declaración de librerias
from pyspark.sql.functions import col, lit
import pyspark.sql.functions as f

# Lectura del archivo
df = spark.read.csv('/Volumes/workspace/proyecto/dataset/StudentPerformanceFactors.csv', header=True, inferSchema=True)

# COMMAND ----------

# Mostramos el dataset
display(df)
df.printSchema()
df.describe().show()

# COMMAND ----------

# Ver valores nulos
display(
    df.select([f.count(f.when(f.col(c).isNull(), c)).alias(c) for c in df.columns])
)

# COMMAND ----------

# Hipotesis #1 - ¿El estudiante logrará ganar la clase (Puntaje mayor a 60)?
# MODELO DE REGRESIÓN LOGÍSTICA
# 30 Transformación de datos
from pyspark.sql.functions import when, col

# Crear variable objetivo
df_transformedl = df.withColumn(
    "label",
    when(col("Exam_Score") >= 60, 1).otherwise(0)
)

# COMMAND ----------

# Indexar y codificar variables categóricas
from pyspark.sql.functions import when, col

# Convertir variables categóricas a numéricas manualmente
df_transformedl = df_transformedl.withColumn(
    "Gender_num",
    when(col("Gender") == "Male", 1).otherwise(0)
)

df_transformedl = df_transformedl.withColumn(
    "Internet_Access_num",
    when(col("Internet_Access") == "Yes", 1).otherwise(0)
)

df_transformedl = df_transformedl.withColumn(
    "Extracurricular_Activities_num",
    when(col("Extracurricular_Activities") == "Yes", 1).otherwise(0)
)

df_transformedl = df_transformedl.withColumn(
    "School_Type_num",
    when(col("School_Type") == "Public", 1).otherwise(0)
)

display(df_transformedl)

# COMMAND ----------

# 31 Verificación de data balanceada
from pyspark.sql.functions import col
total = df_transformedl.count()
label_counts = df_transformedl.groupBy("label").count()
label_percentage = label_counts.withColumn(
    "percentage",
    (col("count") / total) * 100
)

display(label_percentage)

# COMMAND ----------

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Pasar de Spark a pandas
pdfl = df_transformedl.select(
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity",
    "Gender_num",
    "Internet_Access_num",
    "Extracurricular_Activities_num",
    "School_Type_num",
    "label"
).toPandas()

# Variables predictoras y variable objetivo
Xl = pdfl.drop("label", axis=1)
yl = pdfl["label"]

# COMMAND ----------

# 32 División dataset de entrenamiento y de pruebas 
X_trainl, X_testl, y_trainl, y_testl = train_test_split(
    Xl, yl, test_size=0.2, random_state=42
)

# COMMAND ----------

# 33 Modelo de regresión logística
# Modelo
lmodel = LogisticRegression(max_iter=1000)
lmodel.fit(X_trainl, y_trainl)

# Mostrar resultados


# COMMAND ----------

# 34. Evaluar el mecanismo de validación (Modelo de Regresión Logística)
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_score, recall_score, f1_score

# Predicciones en test
y_predl = lmodel.predict(X_testl)

# Métricas
acc = accuracy_score(y_testl, y_predl)
precision = precision_score(y_testl, y_predl)
recall = recall_score(y_testl, y_predl)
f1 = f1_score(y_testl, y_predl)
cm = confusion_matrix(y_testl, y_predl)

print("Accuracy:", acc)
print("Precision:", precision)
print("Recall:", recall)
print("F1-score:", f1)

print("\nMatriz de confusión:")
print(cm)

print("\nReporte de clasificación:")
print(classification_report(y_testl, y_predl))

# COMMAND ----------

# 35. Validar que el modelo no se encuentra sobre ajustado (Modelo Regresión Logística)
y_train_predl = lmodel.predict(X_trainl)

train_acc = accuracy_score(y_trainl, y_train_predl)
test_acc = accuracy_score(y_testl, y_predl)

print("\nAccuracy entrenamiento:", train_acc)
print("Accuracy prueba:", test_acc)
print("Diferencia:", train_acc - test_acc)

print("\nReporte entrenamiento")
print(classification_report(y_trainl, y_train_predl))

print("\nReporte prueba")
print(classification_report(y_testl, y_predl))

# COMMAND ----------

# 36. Evaluar tipos de errores y estrategia de umbrales
from sklearn.metrics import confusion_matrix, classification_report, precision_score, recall_score, f1_score

# Probabilidades de pertenecer a la clase 1
y_prob = lmodel.predict_proba(X_testl)[:, 1]

# Probar diferentes thresholds
thresholds = [0.3, 0.5, 0.7, 0.8]

for t in thresholds:
    y_pred_tl = (y_prob >= t).astype(int)
    print(f"\nThreshold: {t}")
    print("Precision:", precision_score(y_testl, y_pred_tl))
    print("Recall:", recall_score(y_testl, y_pred_tl))
    print("F1-score:", f1_score(y_testl, y_pred_tl))
    print("Matriz de confusión:")
    print(confusion_matrix(y_testl, y_pred_tl))
    print("\nReporte de clasificación:")
    print(classification_report(y_testl, y_pred_tl))

# COMMAND ----------

# 37. Considerar utilizar otra fuente de información
# En este caso solo se utiliza este dataset y no se cuenta con otra fuente de información por lo que se omite este paso.
# 38. Unir la fuente de información al data set actual
# Este paso también se omite debido al mismo razonamiento del paso anterior
# 39. Validar si la fuente de datos aporta nueva información al modelo
from pyspark.sql.functions import when, col

# Crear nuevamente la variable objetivo
df_enriched = df.withColumn(
    "label",
    when(col("Exam_Score") >= 60, 1).otherwise(0)
)

# Variables binarias manuales
df_enriched = df_enriched.withColumn(
    "Gender_num",
    when(col("Gender") == "Male", 1).otherwise(0)
)

df_enriched = df_enriched.withColumn(
    "Internet_Access_num",
    when(col("Internet_Access") == "Yes", 1).otherwise(0)
)

df_enriched = df_enriched.withColumn(
    "Extracurricular_Activities_num",
    when(col("Extracurricular_Activities") == "Yes", 1).otherwise(0)
)

df_enriched = df_enriched.withColumn(
    "School_Type_num",
    when(col("School_Type") == "Public", 1).otherwise(0)
)

# Visualizar el dataset enriquecido
display(df_enriched)

# COMMAND ----------

# 40. Correr nuevamente el modelo
# Dataset enriquecido y balanceado

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_score, recall_score, f1_score
from sklearn.preprocessing import StandardScaler

# Pasar a pandas incluyendo más variables
pdf2 = df_enriched.select(
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity",
    "Gender_num",
    "Internet_Access_num",
    "Extracurricular_Activities_num",
    "School_Type_num",
    "Parental_Involvement",
    "Access_to_Resources",
    "Motivation_Level",
    "Family_Income",
    "Teacher_Quality",
    "Peer_Influence",
    "Distance_from_Home",
    "Parental_Education_Level",
    "Learning_Disabilities",
    "label"
).toPandas()

# Convertir categóricas a dummies
pdf2 = pd.get_dummies(pdf2, drop_first=True)

# Variables predictoras y objetivo
X2 = pdf2.drop("label", axis=1)
y2 = pdf2["label"]

# División estratificada
X_train2, X_test2, y_train2, y_test2 = train_test_split(
    X2, y2, test_size=0.2, random_state=42, stratify=y2
)

# Escalar variables
scaler = StandardScaler()
X_train2_scaled = scaler.fit_transform(X_train2)
X_test2_scaled = scaler.transform(X_test2)

# Probar varios valores de C
c_values = [0.01, 0.1, 1, 10]
best_model = None
best_f1 = 0
best_c = None
best_y_prob = None

for c in c_values:
    temp_model = LogisticRegression(
        max_iter=2000,
        class_weight='balanced',
        C=c,
        solver='liblinear'
    )
    
    temp_model.fit(X_train2_scaled, y_train2)
    temp_y_pred = temp_model.predict(X_test2_scaled)
    temp_f1 = f1_score(y_test2, temp_y_pred)
    
    if temp_f1 > best_f1:
        best_f1 = temp_f1
        best_c = c
        best_model = temp_model
        best_y_prob = temp_model.predict_proba(X_test2_scaled)[:, 1]

print("Mejor valor de C:", best_c)
print("Mejor F1 inicial:", best_f1)

# Buscar mejor threshold
thresholds = [0.3, 0.4, 0.5, 0.6, 0.7]
best_threshold = 0.5
best_threshold_f1 = 0
best_y_pred2 = None

for t in thresholds:
    temp_pred = (best_y_prob >= t).astype(int)
    temp_f1 = f1_score(y_test2, temp_pred)
    
    if temp_f1 > best_threshold_f1:
        best_threshold_f1 = temp_f1
        best_threshold = t
        best_y_pred2 = temp_pred

print("Mejor threshold:", best_threshold)
print("Mejor F1 con threshold:", best_threshold_f1)

# Métricas del segundo modelo
acc2 = accuracy_score(y_test2, best_y_pred2)
precision2 = precision_score(y_test2, best_y_pred2)
recall2 = recall_score(y_test2, best_y_pred2)
f12 = f1_score(y_test2, best_y_pred2)
cm2 = confusion_matrix(y_test2, best_y_pred2)

print("\nAccuracy segundo modelo:", acc2)
print("Precision segundo modelo:", precision2)
print("Recall segundo modelo:", recall2)
print("F1-score segundo modelo:", f12)

print("\nMatriz de confusión segundo modelo:")
print(cm2)

print("\nReporte de clasificación segundo modelo:")
print(classification_report(y_test2, best_y_pred2))

# COMMAND ----------

# 41. Comparar los nuevos resultados con los anteriores

print("Accuracy primer modelo:", acc)
print("Accuracy segundo modelo:", acc2)

print("\nPrecision primer modelo:", precision)
print("Precision segundo modelo:", precision2)

print("\nRecall primer modelo:", recall)
print("Recall segundo modelo:", recall2)

print("\nF1-score primer modelo:", f1)
print("F1-score segundo modelo:", f12)

print("\nMatriz de confusión primer modelo:")
print(cm)

print("\nMatriz de confusión segundo modelo:")
print(cm2)

# COMMAND ----------

# Hipotesis #2 - ¿Qué puntaje lograra el estudiante?
# MODELO DE REGRESIÓN LINEAL
# 30. Transformación de datos para regresión lineal

pdfr = df.toPandas()

# Separar variable objetivo
yr = pdfr["Exam_Score"]

# Quitar la variable objetivo de las predictoras
Xr = pdfr.drop("Exam_Score", axis=1)

# Convertir variables categóricas a variables dummy
Xr = pd.get_dummies(Xr, drop_first=True)

# Verificamos cómo quedó
print("Cantidad de filas y columnas:", Xr.shape)
print(Xr.head())

# COMMAND ----------

# 31. Distribución del target en rangos

pdfr["score_range"] = pd.cut(
    pdfr["Exam_Score"],
    bins=[0, 59, 69, 79, 89, 100],
    labels=["0-59", "60-69", "70-79", "80-89", "90-100"]
)

score_dist = pdfr["score_range"].value_counts().sort_index()
print(score_dist)

import matplotlib.pyplot as plt

score_dist.plot(kind="bar")
plt.title("Distribución de Exam_Score por rangos")
plt.xlabel("Rango de puntaje")
plt.ylabel("Cantidad de estudiantes")
plt.show()

# COMMAND ----------

# 32. División entrenamiento y prueba

from sklearn.model_selection import train_test_split

X_trainr, X_testr, y_trainr, y_testr = train_test_split(
    Xr, yr, test_size=0.2, random_state=42
)

print("Entrenamiento:", X_trainr.shape, y_trainr.shape)
print("Prueba:", X_testr.shape, y_testr.shape)

# COMMAND ----------

# 33. Modelo de regresión lineal

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

rmodel = LinearRegression()
rmodel.fit(X_trainr, y_trainr)

y_predr = rmodel.predict(X_testr)

# Mostrar resultados
resultados = pd.DataFrame({
    "Real": y_testr.values,
    "Prediccion": y_predr
})

display(resultados)

# COMMAND ----------

#34. Evaluar el mecanismo de validación (Modelo de Regresión Lineal)
rmse = np.sqrt(mean_squared_error(y_testr, y_predr))
r2 = r2_score(y_testr, y_predr)

print("RMSE:", rmse)
print("R²:", r2)


# COMMAND ----------

# 35. Validar que el modelo no se encuentra sobre ajustado (Modelo Regresión Lineal)
# Métricas en entrenamiento
y_train_predr = rmodel.predict(X_trainr)

rmse_train = np.sqrt(mean_squared_error(y_trainr, y_train_predr))
r2_train = r2_score(y_trainr, y_train_predr)


print("RMSE:", rmse, "RMSE entrenamiento:", rmse_train)
print("R²:", r2, "R² entrenamiento:", r2_train)


# COMMAND ----------

from sklearn.metrics import mean_absolute_error
import numpy as np
# 36. Evaluar los tipos de errores y estrategia de umbrales
# Calculo de residuos
residuos = y_testr - y_predr

# Calculo de MAE y RMSE
mae = mean_absolute_error(y_testr, y_predr)

print(f"MAE: {mae}")
print(f"RMSE: {rmse}")

# COMMAND ----------

import matplotlib.pyplot as plt
#Gráfica de residuos
plt.scatter(y_predr, residuos)
plt.axhline(y=0)
plt.xlabel("Predicciones")
plt.ylabel("Residuos")
plt.title("Residuos vs Predicciones")
plt.show()

# COMMAND ----------

resultados = pd.DataFrame({
    "Real": y_testr,
    "Prediccion": y_predr
})

residuos = resultados["Real"] - resultados["Prediccion"]
outliers = residuos.abs() > 10

display(resultados[outliers])

# COMMAND ----------

#37. Considerar utilizar otra fuente de información
# En este caso solo se utiliza este dataset y no se cuenta con otra fuente de información por lo que se omite este paso.
#38. Unir la fuente de información al data set actual
# Este paso también se omite debido al mismo razonamiento del paso anterior
#39. Validar si la fuente de datos aporta nueva información al modelo
# Al verificar los resultados encontramos valores atípicos que decidimos eliminar al modificar el df original
df_transformedr = df.where((df["Exam_Score"] <= 79) & (df["Exam_Score"] >= 60))
display(df_transformedr)

# COMMAND ----------

#40. Correr nuevamente el modelo
pdfr = df_transformedr.toPandas()

# Separar variable objetivo
yr = pdfr["Exam_Score"]

# Quitar la variable objetivo de las predictoras
Xr = pdfr.drop("Exam_Score", axis=1)

# Convertir variables categóricas a variables dummy
Xr = pd.get_dummies(Xr, drop_first=True)

X_trainr, X_testr, y_trainr, y_testr = train_test_split(
    Xr, yr, test_size=0.3, random_state=42
)
rmodel = LinearRegression()
rmodel.fit(X_trainr, y_trainr)

y_predr = rmodel.predict(X_testr)

# Mostrar resultados
resultados = pd.DataFrame({
    "Real": y_testr.values,
    "Prediccion": y_predr
})

# COMMAND ----------

#41.Comparar los nuevos resultados con los anteriores
rmse2 = np.sqrt(mean_squared_error(y_testr, y_predr))
r22 = r2_score(y_testr, y_predr)

print("RMSE primer modelo:", rmse) 
print("RMSE segundo modelo:", rmse2)
print("R² primer modelo:", r2)
print("R² segundo modelo:", r22)

# COMMAND ----------

# Hipotesis #3 - ¿Que tanto atenderán los estudiantes?
# 30. Transformación de datos
# Regresion lineal para predecir el attendance de los estudiantes (EJEMPLO PAPITO)
pdfAttendance = df.toPandas()

#pdfAttendance = pdfAttendance.drop("Exam_Score", axis=1)
#pdfAttendance = pdfAttendance.drop("Hours_Studied", axis=1)

## Validar correlacion con Attendance
num_colsA = [
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity"
]

corrA = pdfAttendance[num_colsA].corr()

corr_attendance = corrA["Attendance"].sort_values(ascending=False)

print(corr_attendance)

# COMMAND ----------

# 31. Data balanceada
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(6, 5))
sns.heatmap(
    corrA[["Attendance"]].sort_values(by="Attendance", ascending=False),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlación con Attendance")
plt.show()

# COMMAND ----------

## visualizar outliers 
import matplotlib.pyplot as plt

cols = ["Attendance", "Sleep_Hours", "Tutoring_Sessions"]

pdfAttendance[cols].boxplot()
plt.title("Boxplot variables numéricas")
plt.show()

# COMMAND ----------

import pandas as pd

# target
yrA = pdfAttendance["Attendance"]

# features (quitamos Attendance)
XrA = pdfAttendance.drop("Attendance", axis=1)

# encoding categóricas
XrA = pd.get_dummies(XrA, drop_first=True)

# COMMAND ----------

# 32. Dividir nuestro dataset en dataset de entrenamiento y dataset de pruebas
from sklearn.model_selection import train_test_split

X_trainrA, X_testrA, y_trainrA, y_testrA = train_test_split(
    XrA, yrA, test_size=0.2, random_state=42
)

print("Entrenamiento:", X_trainrA.shape, y_trainrA.shape)
print("Prueba:", X_testrA.shape, y_testrA.shape)

# COMMAND ----------

# 33. Modelo de regresión lineal

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

rAmodel = LinearRegression()
rAmodel.fit(X_trainrA, y_trainrA)

y_predrA = rAmodel.predict(X_testrA)

# Mostrar resultados
resultados = pd.DataFrame({
    "Real": y_testrA.values,
    "Prediccion": y_predrA
})

display(resultados)

# COMMAND ----------

# 34. Evaluar el mecanismo de validación (Modelo de Regresión Lineal)
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

Armse = np.sqrt(mean_squared_error(y_testrA, y_predrA))
Amae = mean_absolute_error(y_testrA, y_predrA)
Ar2 = r2_score(y_testrA, y_predrA)

print("RMSE:", Armse)
print("MAE:", Amae)
print("R²:", Ar2)

# COMMAND ----------

# 35. Validar que el modelo no se encuentra sobre ajustado (Modelo Regresión Lineal)
# Métricas en entrenamiento
y_train_predrA = rAmodel.predict(X_trainrA)

Armse_train = np.sqrt(mean_squared_error(y_trainrA, y_train_predrA))
Ar2_train = r2_score(y_trainrA, y_train_predrA)


print("RMSE:", Armse, "RMSE entrenamiento:", Armse_train)
print("R²:", Ar2, "R² entrenamiento:", Ar2_train)

# COMMAND ----------

# 36. Evaluar los tipos de errores y estrategia de umbrales

# Calculo de residuos
import matplotlib.pyplot as plt

Aresiduals = y_testrA - y_predrA

# Calculo de MAE y RMSE
Amae = mean_absolute_error(y_testrA, y_predrA)

print(f"MAE: {Amae}")
print(f"RMSE: {Armse}")


plt.scatter(y_predrA, Aresiduals)
plt.axhline(y=0)
plt.xlabel("Predicciones")
plt.ylabel("Residuos")
plt.title("Residuos vs Predicciones")
plt.show()

# COMMAND ----------

resultadosar = pd.DataFrame({
    "Real": y_testrA,
    "Prediccion": y_predrA
})

residuosar = resultadosar["Real"] - resultadosar["Prediccion"]
outliersar = residuosar.abs() > 10

display(resultadosar[outliersar])

# COMMAND ----------

# 37. Considerar utilizar otra fuente de información
# En este caso solo se utiliza este dataset y no se cuenta con otra fuente de información por lo que se omite este paso.
# 38. Unir la fuente de información al data set actual
# Este paso también se omite debido al mismo razonamiento del paso anterior
# 39. Validar si la fuente de datos aporta nueva información al modelo

import pandas as pd
import matplotlib.pyplot as plt

pdfAttendance2 = df.toPandas()

# Revisar correlación con Attendance
num_cols2 = [
    "Attendance",
    "Exam_Score",
    "Hours_Studied",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity"
]

corr2 = pdfAttendance2[num_cols2].corr()
corr_attendance2 = corr2["Attendance"].sort_values(ascending=False)

print(corr_attendance2)

# Crear nuevas variables derivadas
pdfAttendance2["Hours_x_Previous"] = pdfAttendance2["Hours_Studied"] * pdfAttendance2["Previous_Scores"]
pdfAttendance2["Sleep_x_Exam"] = pdfAttendance2["Sleep_Hours"] * pdfAttendance2["Exam_Score"]
pdfAttendance2["Tutoring_sq"] = pdfAttendance2["Tutoring_Sessions"] ** 2
pdfAttendance2["Hours_sq"] = pdfAttendance2["Hours_Studied"] ** 2

# Ver correlación de nuevas variables con Attendance
num_cols_new = [
    "Attendance",
    "Hours_x_Previous",
    "Sleep_x_Exam",
    "Tutoring_sq",
    "Hours_sq"
]

corr_new = pdfAttendance2[num_cols_new].corr()
corr_attendance_new = corr_new["Attendance"].sort_values(ascending=False)

print("\nCorrelación de nuevas variables con Attendance:")
print(corr_attendance_new)

# Visualización de Attendance
plt.figure(figsize=(6,4))
pdfAttendance2["Attendance"].hist(bins=20)
plt.title("Distribución de Attendance")
plt.xlabel("Attendance")
plt.ylabel("Frecuencia")
plt.show()

# COMMAND ----------

# 40. Correr nuevamente el modelo con más variables del dataset

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

# Target
yrA2 = pdfAttendance2["Attendance"]

# Features: incluir más variables originales + derivadas
XrA2 = pdfAttendance2[[
    "Exam_Score",
    "Hours_Studied",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity",
    "Parental_Involvement",
    "Access_to_Resources",
    "Motivation_Level",
    "Internet_Access",
    "Family_Income",
    "Teacher_Quality",
    "School_Type",
    "Peer_Influence",
    "Learning_Disabilities",
    "Parental_Education_Level",
    "Distance_from_Home",
    "Gender",
    "Extracurricular_Activities",
    "Hours_x_Previous",
    "Sleep_x_Exam",
    "Tutoring_sq",
    "Hours_sq"
]].copy()

# Convertir categóricas a dummy
XrA2 = pd.get_dummies(XrA2, drop_first=True)

# División train/test
X_trainrA2, X_testrA2, y_trainrA2, y_testrA2 = train_test_split(
    XrA2, yrA2, test_size=0.2, random_state=42
)

# Escalar variables
scalerA2 = StandardScaler()
X_trainrA2_scaled = scalerA2.fit_transform(X_trainrA2)
X_testrA2_scaled = scalerA2.transform(X_testrA2)

# Modelo
rAmodel2 = LinearRegression()
rAmodel2.fit(X_trainrA2_scaled, y_trainrA2)

# Predicciones
y_predrA2 = rAmodel2.predict(X_testrA2_scaled)

# Métricas
Armse2 = np.sqrt(mean_squared_error(y_testrA2, y_predrA2))
Amae2 = mean_absolute_error(y_testrA2, y_predrA2)
Ar22 = r2_score(y_testrA2, y_predrA2)

print("RMSE segundo modelo:", Armse2)
print("MAE segundo modelo:", Amae2)
print("R² segundo modelo:", Ar22)

# Mostrar resultados
resultados2 = pd.DataFrame({
    "Real": y_testrA2.values,
    "Prediccion": y_predrA2
})

display(resultados2)

# COMMAND ----------

# 41. Comparar los nuevos resultados con los anteriores

print("RMSE primer modelo:", Armse)
print("RMSE segundo modelo:", Armse2)

print("\nMAE primer modelo:", Amae)
print("MAE segundo modelo:", Amae2)

print("\nR² primer modelo:", Ar2)
print("R² segundo modelo:", Ar22)

# COMMAND ----------

# 
# 39. Validar si la fuente de datos aporta nueva información al modelo

import pandas as pd
import matplotlib.pyplot as plt

pdfAttendance2 = df.toPandas()

# Correlación numérica con Attendance
num_cols2 = [
    "Attendance",
    "Exam_Score",
    "Hours_Studied",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity"
]

corr2 = pdfAttendance2[num_cols2].corr()
corr_attendance2 = corr2["Attendance"].sort_values(ascending=False)

print("Correlación con Attendance:")
print(corr_attendance2)

# Distribución de Attendance
plt.figure(figsize=(6,4))
pdfAttendance2["Attendance"].hist(bins=20)
plt.title("Distribución de Attendance")
plt.xlabel("Attendance")
plt.ylabel("Frecuencia")
plt.show()

# COMMAND ----------

# 40. Correr nuevamente el modelo con Random Forest Regressor

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

# Target
yrA2 = pdfAttendance2["Attendance"]

# Features
XrA2 = pdfAttendance2.drop("Attendance", axis=1)

# Convertir variables categóricas a dummy
XrA2 = pd.get_dummies(XrA2, drop_first=True)

# División train/test
X_trainrA2, X_testrA2, y_trainrA2, y_testrA2 = train_test_split(
    XrA2, yrA2, test_size=0.2, random_state=42
)

# Modelo Random Forest
rf_model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42
)

rf_model.fit(X_trainrA2, y_trainrA2)

# Predicciones
y_predrA2 = rf_model.predict(X_testrA2)

# Métricas
Armse2 = np.sqrt(mean_squared_error(y_testrA2, y_predrA2))
Amae2 = mean_absolute_error(y_testrA2, y_predrA2)
Ar22 = r2_score(y_testrA2, y_predrA2)

print("RMSE segundo modelo:", Armse2)
print("MAE segundo modelo:", Amae2)
print("R² segundo modelo:", Ar22)

# Mostrar resultados
resultados2 = pd.DataFrame({
    "Real": y_testrA2.values,
    "Prediccion": y_predrA2
})

display(resultados2)

# COMMAND ----------

# 41. Comparar los nuevos resultados con los anteriores

print("RMSE primer modelo:", Armse)
print("RMSE segundo modelo:", Armse2)

print("\nMAE primer modelo:", Amae)
print("MAE segundo modelo:", Amae2)

print("\nR² primer modelo:", Ar2)
print("R² segundo modelo:", Ar22)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Validación del modelo

# COMMAND ----------

# MAGIC %md
# MAGIC ### 34. Evaluar el mecanismo de validación
# MAGIC Matriz de confusión, R2 o error absoluto promedio
# MAGIC
# MAGIC ### 35. Validar que el modelo no se encuentra sobre ajustado
# MAGIC Ahora debemos validar que el modelo no se encuentra overfitted
# MAGIC
# MAGIC ### 36. Evaluar los tipos de errores y estrategia de umbrales
# MAGIC Si tenemos una matriz de confusión debemos comprender los errores, conocer cuál impacta más y hacer un ajuste de thresholds
# MAGIC
# MAGIC ### 37. Considerar utilizar otra fuente de información
# MAGIC Explorar fuentes de información alternas
# MAGIC
# MAGIC ### 38. Unir la fuente de información al data set actual
# MAGIC Agregar la información nueva al data set que ya tenemos desarrollado
# MAGIC
# MAGIC ### 39. Validar si la fuente de datos aporta nueva información al modelo
# MAGIC Hacer exploración para validar si la fuente de datos aporta comportamientos nuevos
# MAGIC
# MAGIC ### 40. Correr nuevamente el modelo
# MAGIC Volver a ejecutar el código del modelo con el nuevo dataset enriquecido
# MAGIC
# MAGIC ### 41. Comparar los nuevos resultados con los anteriores
# MAGIC Validar los nuevos resultados y comparar si el nuevo modelo es más efectivo que el anterior

# COMMAND ----------

# MAGIC %md
# MAGIC ## Presentación de negocio

# COMMAND ----------

# MAGIC %md
# MAGIC ##### 42. Concluir y sintetizar todos los descubrimientos realizados durante el proyecto
# MAGIC ##### 43. Calcular el impacto financiero del proyecto
# MAGIC ##### 44. Seleccionar las gráficas más importantes a utilizar
# MAGIC ##### 45. Hacer una presentación ejecutiva que incluya lo más importante
# MAGIC _Secciones:_ Números generales, reto a atacar, proyecto analítico, gráficas seleccionadas, importancia de variables, resultados del modelo, estrategias de negocio, impacto financiero.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Tips de analítica

# COMMAND ----------

# MAGIC %md
# MAGIC ##### 46. Garbage in -> Garbage out
# MAGIC ##### 47. Correlación no implica causalidad
# MAGIC ##### 48. El camino creativo de la ciencia de datos
# MAGIC ##### 49. No caer en la paradoja del científico de datos
# MAGIC ##### 50. El éxito se encuentra en los detalles