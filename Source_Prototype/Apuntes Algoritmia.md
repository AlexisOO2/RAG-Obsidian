---
id: Apuntes Algoritmia
aliases: []
tags: []
---
# Introducción Algoritmia
## De que va la asignatura?
- Estudiar algoritmos y estructuras de datos, sus propiedades e eficiencia, además de desarrollar métodos para diseñarlos para resolver problemas concretos.

## Horas Semanales
- 2h de Teoria + 2h de Problemas + 6h de aprendizaje autónomo

## Temario
1. [[#Tema 1 - Definiciones y Conceptos Básicos de Algoritmos]]
2. [[#Tema 2 - Algoritmos Voraces]]
3. [[#Tema 3 - Minimum Spanning Trees]]
4. [[#Tema 4 - Programación Dinámica]]
5. [[#Tema 5 - Flujo de Redes]]
6. [[#Tema Extra - Demostraciones]]

Principales referencias del Curso: 
1. Introduction to Algorithms
2. Algorithms
3. Algorithm Design

> Los tres tratan más o menos todo el contenido de la asignatura con diferentes estilos (más ejemplos/ejercicios o más demostraciones, ...).

En este curso veremos algoritmos clásicos clave para el entendimiento de algoritmos más avanzados.
## Método de Evaluación

$$NF = 0.75\times max(0.5 M + 0.5 F, F) + 0.15 E + 0.1 A$$

Donde:
$E$ es la nota de las correcciones de problemas.
$A$ es la nota de la resolución de problemas.
$M$ es la nota del Exámen Parcial.
$F$ es la nota del Exámen Final.

---

# Tema 1 - Definiciones y Conceptos Básicos de Algoritmos
## Introducción

De forma general **definimos un algoritmo** como: La receta precisa para una tarea computacional precisa. Con cada paso está claramente definido y siempre devuelve una respuesta clara.

Nos **interesan** principalmente **2 propiedades o características** del algoritmo: 
- Su **correcteza** (el algoritmo funciona siempre como debería?).
- Su **rendimiento** (Tiempo computacional, uso de memoria, coste de comunicación, ...).

Para todo algoritmo $A$, definimos una función $t_A(x)$ que devuelve el tiempo computacional de $A$ dado una entrada $x$. Normalmente nos centraremos en el coste peor de los algoritmos (más fácil de calcular).

Definimos la complejidad temporal o coste del algoritmo $A$ como: $$T(n)=\max_{|x|=n} t_A(x)$$Para ser exactos no nos interesa el coste exacto del algoritmo sinó como crece en función de la entrada de tamaño $n$ cuando esta es muy grande ($n\to\infty$). Según la tendencia de crecimiento diferenciamos algoritmos *logaritmicos*, *lineales*, *polinómicos*, *exponenciales*, ...

> Decimos que un algoritmo es **factible** si su coste temporal es polinómico.

> En este curso no tendremos en cuenta constantes, pero en la práctica si que importan. 

**Notación Asimptotica:**
La notación Asimptotica nos ayuda a identificar el orden de crecimiento asintótico de un algoritmo (hacia el infinito), lo que permite comparar diferentes algoritmos y predecir su desempeño

Resumen:
![[Pasted image 20251007153721.png]]

> Conceptos mátematicos que deberiamos recordar -> [[1-A-GEI-Intro-h.pdf#page=15]]

## Grafos
Definimos un grafo $G$ como un par de vértices $V$ y aristas $E\subset V\times V$ ($G = (V,E)$) donde normalmente definimos los siguientes parámetrros $n=|V|$  y $m = |E|$.

Diferenciamos dos tipos de grafos, **los dirigidos** (las aristas tienen un sentido) o **no dirigidos** (las aristas no tienen sentido).

> Definimos un **multigrafo** (dirigido o no) como aquel grafo que tiene multiconjuntos de arcos o aristas y bucles (aristas/arcos del tipo $(u,u)$).

Definimos un **camino** $P = v_0, v_1, v_2, ..., v_n$ de longitud $n$ como una secuencia de vértices (o en algunos casos aristas/arcos) tal que: $\forall i : 0\leq i < n\to \{v_i, v_{i+1}\}\in E$.

Un camino es **simple** si no repite ninún vértice y se $v_0 = v_n$ decimos que es un **ciclo**.

El **grado** de un vértice $v$ ($d(v)$) es su número de aristas incidentes (hacia v).

Un **cliqué** de $n$ vértices ($K_n$) es un **grafo completo** con $m = n(n-1)/2$.

Un grafo no dirigido es **connexo** si hay un camino para todo par de vértices y en el caso de grafos dirigidos, decimos que un grafo es **fuertemente conexo** si hay un camino dirigido para cada par de vértices.

> Por otra parte, un digrafo es **débilmente connexo** si para todo par de vértices $v$ y $u$ solo existe un camino de $u$ a $v$ o de $v$ a $u$. 

Decimos que un grafo $G$ con $n$ vértices es **denso** cuando $m=\Theta(n^2)$ o que es **disperso** cuando $m = o(n^2)$.

Un **subgrafo** de un grafo $G = \left<V,E\right>$ es otro grafo $G' = \left< V',E'\right>$ tal que $V'\subseteq V\land E'\subseteq E$ y para toda arista $e' = (u',v') \in E'$ se cumple que $u', v' \in V'$

> Es decir, un sugrafo es un un subconjunto de vértices y aristas de otro grafo tal que los vértices de cada arista pertenecen al subgrafo.

Por otra parte decimos que un subgrafo es **inducido** si $E'$ contiene todas las aristas de $E$ incidentes a dos vértices de $V'$

> Un grafo puede tener múltiples componentes conexas.

Un grafo conexo y sin ciclos se denomina **árbol**. Si para un grafo connexo $G$ existe un subrafo $T = \left< V, E' \right>$ que forma un grafo, entonces $T$ es un **árbol de expansión**.

### Implementación
Los grafos principalmente se pueden implementar como:

#### Lista de Adyacencia
La componente L\[i] de la lista de adyacencia representa la lista de sucesores del vértice i. El coste en espacio es de 64bits * Θ(n+m).

> [[1-A-GEI-Intro-h.pdf#page=20|Ejemplo]]

#### Matríz de Adyacencia
El componente M\[i,j\] de la matriz de adyacencia nos dice que hay un arco de i a j y tal vez el peso de los arcos. El coste en es espacio de un grafo sin pesos es de Θ(n²) bits y de 64 * Θ$(n^2)$ en el caso con pesos.

> [[1-A-GEI-Intro-h.pdf#page=21|Ejemplo]]

> Por norma general los grafos densos sin pesos es mejor usar la matriz de adyacencia, en caso contrario la lista de adyacencia ofrece una representación más cota.

> [!NOTE] Propiedad Matrices de Adyacencia
> Si $A$ es la matriz de adyacencia del grafo $G$, entonces $A^2$ mustra si existe un camino entre cualquier vértice $i$ y $j$ en $G$ de longitud 2. De hecho de forma general $A^k$ indica si hay un camino de longitud $k$ entre dos vértices $i$ y $j$ cualesquiera. 

| Acción                            | Lista de Adyacencia          | Matriz de Adyacencia |
| --------------------------------- | ---------------------------- | -------------------- |
| Añadir arista                     | $O(1)$                       | $O(1)$               |
| Consultar arista de $u$ a $v$     | $O(n)$                       | $\Theta(1)$          |
| Explorar todos los vecinos de $v$ | $\Theta(\lvert d(v)\rvert )$ | $\Theta(n)$          |
| Eliminar una arista de $G$        | $O(n)$                       | $\Theta(1)$          |
| Eliminar un vértice de G          | $\Theta(n)$                  | $O(m)$               |
### Búsqueda en Grafos
Existen 2 algoritmos básicos [[Theme 5 - Graphs#Depth Search (DFS)|DFS]] y [[Theme 5 - Graphs#Breadth Search (BFS)|BFS]] con coste $O(|V|+|E|)$ (lista) o $O(|V|^2)$ (matriz), esto significa que ambos algoritmos pueden implementarse en tiempo lineal respecto al tamaño del grafo

### Problema de Componentes Conexas
Se denomina **Componente Conexa** (Fuertemente conexa en el caso de digrafos) al subgrafo *maximal* conexo (o fuertemente conexo en digrafos) de $G$ (Un grafo conexo no dirigido solo tiene 1 componente).

El problema de componentes conexas consiste en dado un grafo dirigido o no encontrar todas las componentes conexas/fuertemente conexas.

Para el caso de **grafos no dirigidos**, este problema se puede resolver usando DFS o BFS con coste $O(|V|+|E|)$ (comprobar que desde un vértice cualquiera puedo llegar al resto).

Por otra parte en los **grafos dirigidos**, para encontrar todas las compontes fuertementemente conexas se utilizan los algoritmos de Kosharaju-Sharir y Tarjan.
- El primero usa DFS dos veces y el de Tarjan solamente una, el coste de ambos es de $O(|V|+|E|)$

> **Propiedad**: En cada digrafo, el *grafo sobre sus componentes fuertemente* conexas es **acíclico**.
> Pues si hubiera un cíclo, entonces se podria formar una nueva componente conexa más grande.
> Ejemplo: ![[Pasted image 20251007172744.png]]

## Clases P y NP
Un problema pertenece a la **clase P** si existe un algoritmo de como mucho coste polinómico.

Un problema en forma decisional (respuesta Si o No) pertenece a la **clase NP** (*Polinómico No Deterministico*), si dado un candidato de solución podemos verificarlo si es solución en tiempo polinómico y estos candidatos tienen tamaño polinómico.

Sabemos que $P\subseteq NP$ pero no si $P = NP$  o si $P\not= NP$.

A parte existe la clase $NP-Completo$ que son los problemas más difíciles de NP, si probamos que uno de estos pertenece a $P$ entonces provamos que $P=NP$.

Si asumimos $P\not = NP$ y la versión decisional de un problema es NP-Completo, entoces su problema de optimización tendrá coste exponencial para algunas entradas.

Sin embargo existen formas alternativas para obtener soluciones aproximadas de problemas NP-completos, estos los veremos más adelante

### Reducciones
Una reducción polinómica $A\leq_mB$ es una función/algoritmo computable en tiempo polinómico que convierte cada entrada $x$ del algoritmo $A$ en una entrada $f(x)$ del algoritmo $B$ de forma que si $x$ es solución del problema de $A$, también lo es $f(x)$ del problema de $B$.

De esta forma si tenemos la reducción $A\leq B$ y un algoritmo que resuelve el problema $B$, podemos juntarlos y obtener un algoritmo que resuelve el problema $A$ en tiempo polinómico.

> [[1-A-GEI-Intro-h.pdf#page=35|Ejemplo]]

## Divide y Vencerás
La técnica de Divide y Vencerás consiste en 3 pasos:
1. Dividir el problema en pequeños subproblemas.
2. Resolver recursivamente cada subproblema.
3. Combinar apropiadamente cada solución parcial.

Para calcular el coste de algoritmos recursivos se utiliza el llamado Teorema Maestro, existen diferentes versiones de las quales utilizaremos la siguiente:
![[Pasted image 20260303091642.png|425]]
![[Pasted image 20260303091712.png|421]]

Algunos ejemplos de algoritmos que usan la estrategia de divide y vecerás son: **Búsqueda Binaria**, **Merge Sort**, **Quicksort** y el algoritmo de multiplicación de matrices de **Strassen**.

### QuickSort
Quicksort es un algoritmo de ordenación que usa el principio de divide y vencerás. 

Consiste en seleccionar un elemento $p$ del vector $A$ como pivote, dividimos el vector en 2 particiones y recorremos el vector dejando aquellos elementos inferiores al pivote en $A[0..p]$ y los elementos mayores en $A[p+1..n]$:

![[Pasted image 20260303092212.png|429]]

Luego se realiza el mismo procedimiento recursivamente en ambas particiones.

Se puede demostrar su **correcteza por inducción** y por el tema maestro podemos calcular que tiene como coste $O(n^2)$ en el caso peor y *depende del pivote* que escojamos para realizar las particiones.

Utilizando median of medians para obtener un buen pivote, podemos obtener un coste $o(nlogn)$.
### Algoritmos de Selección
Utilizamos el término *rank* para referirnos a la posición que ocuparia un elemento $x_i$ al ordenar una lista $A$ ($\forall x_i\in A$).

Definimos el **Problema de Selección** como: Dado un vector desordenado $A$ de $n$ claves distintas con $i\in\{1,...,n\}$, nos piden devolver el elemento $x$ con *rank* $i$ de $A$.

> La clave de este elemento $x$ es mayor que otras $i-1$ claves de $A$.

Un primer algoritmo seria ordenar $A$ y devolver $A[i]$, sin embargo esto tiene coste $O(n\ \log n)$

Se puede realizar la selección mucho más rápido con el siguiente algoritmo.

#### QuickSelect
El algoritmo sigue los siguientes pasos:
1. Escoger un elemento pivote $x$ del vector $A$.
2. El rango del pivote será un valor $k$, si $k = i$ hemos encontrado el iesimo elemento, si no es el caso entonces:
	- Usar $x$ para determinar una partición de $A$ de elementos más pequeños a $x$ a su izquierda y otra de elementos más grandes a su $x$.
		- Si $i < k$ calcular recursivamente el iesimo elemento en la partición izquierda.
		- Si $i>k$ calcular recursivamente el iesimo elemento en la partición derecha.

> El algoritmo es correcto independiente de la regla usada para escocoger el pivote y su coste computacional depende de la calidad del pivote.

##### Median of Medians para escoger pivotes
El siguiente algoritmo se denomina Median of Medians y nos puede ser útil para escoger pivotes pues computa una buena **aproximación de la mediana** de cualquier vector desordenado **en tiempo lineal** ($\Theta(n)$).

El algoritmo sigue los siiguientes pasos para un vector de tamaño $n$:
1. Si $n \leq 5$ calcular directamente la mediana, en caso contrario:
	1. Dividir el vector en grupos de 5 elementos (excepto el último que puede ser menor).
	2. Ordenar los elementos de cada grupo (solo $\leq 25$ comparaciones -> $\Theta(1)$) y encontrar su mediana.
	3. Devolver la mediana del grupo de medianas, este será nuestro pivote.

> Quicksort con Median of Medians: [[2-A-GEI-Select-h.pdf#page=8|Algoritmo en Pseudocódigo]] y [[2-A-GEI-Select-h.pdf#page=9|Ejemplos]]

El coste de QuickSelect con Median of Medians para la selección de pivotes es **lineal** $O(n)$ -> [[2-A-GEI-Select-h.pdf#page=13|Demostración]].

### Tries
Un **Trie** es un árbol que codifica un conjunto de secuencias de símbolos de un alfabeto.

Dada una col·lección de símbolos (llamado alfabeto) $\Sigma$ definimos el conjunto de todas las secuencias formadas por símbolos de este como $\Sigma^*$.

De forma más específica, un trie es un árbol m-ario que codifica un subconjunto $X$ de secuencias con $X\subset \Sigma^*$.

Ejemplo:
![[Pasted image 20260303140728.png|435]]

La utilidad de los tries es la de actuar como diccionarios y permitir comprobar que una secuencia es válida dado un alfabeto con un coste temporal en función del tamaño de la secuencia.

### Algoritmos de Ordenación Digital
Estos algoritmos que veremos a continuación son capaces de ordenar vectores de tamaño $n$ con números positivos y conociendo su rango $r$.

Sus complejidades dependeran de tanto $n$ como $r$.

#### Counting Sort
El procedimiento del algoritmo dado un vector desordenado $A[0..n]$ es el siguiente:
1. Crear un vector $C[r]$ con todos los posibles valores.
2. Recorrer $A$ tal que para cada valor $A[i] = j \to C[j] += 1$.
3. Actualizar los valores de $C[j]$ tal que $C[j] = C[j] + C[j-1]$ (La valor $C[j]$ indica la cantidad de valores $\leq$ a $j$ en $A$).
   > Si pensamos en índices podemos ver que $C[j-1]:C[j]$ indica el intervalo que ocupan los los valores $j$ en el vector ordenado.
4. Finalmente con un vector $B[0..n]$ recorremos en orden inverso $A$ y colocamos cada elemento $A[i] = j$ en $B[C[j]]$ y actualizamos $C[j] -=1$.
5. Devolvemos $B$.

> Requiere de 2 vectores auxiliares, un $B[n]$ de salida y un $C[r+1]$ para contar las ocurrencias.

-> [[3-A-GEI-Sort-h.pdf#page=4|Algoritmo en pseudocódigo]]

El **coste** de este algoritmo es $O(n+r)$, si $r$ tiende a $O(n)$, entonces obtenemos que $T(n) = O(n)$

> [!important] Algoritmos Estables
> Counting sort es un algoritmo estable, esto quiere decir que elementos con el mismo valor aparecen en el output con el mismo orden con el que aparecian en el input.

#### Radix Sort
Dado un **vector** $A$ con $n$ **elementos**, cada uno con $d$ **digitos** en **base** $b$ , el algoritmo **radix sort** consiste en *ordenar los números según el valor de su iesimo digito* haciendo uso de un algoritmo de ordenación estable (Counting Sort).

> Los valores a ordenar están dentro del rango $[0,b^d)$

Existen dos variantes:
- **LSD Radix Sort:** Los dígitos se ordenan desde el dígito de menor significancia (der a izq).
- **MSD Radix Sort:** Los dígitos se ordenan desde el dígito de mayor significancia (izq a der).

-> [[3-A-GEI-Sort-h.pdf#page=11|Ejemplo LSD]]
-> [[3-A-GEI-Sort-h.pdf#page=15|Demostración de Correcteza]]

El **coste** de este algoritmo es $T(n,d,b) = \Theta(d(n+b))$, si seleccionamos una base adecuada, el número de dígitoso disminuye y podemos conseguir un coste $O(n)$.

> Siendo específicos, si cogemos $b = 2^r$ entonces tendremos que el nombre de dígitos pasa a $d = \lceil d/r\rceil$. Entonces el coste pasa a $\Theta((n+2^r)d/r)$. Si $r = c\log_2 n$ para alguna $c<1$ tenemos que el coste es $\Theta(n)$.
#### Bucket Sort
Este algoritmo supone que los valores a ordenar están dentro del rango $[0...m-1]$ y sigue el siguiente procedimiento:
- Crear un vector $B$ de $m$ cubos vacíos numerados de 0 a $m-1$.
- Escanear el vector de elementos y colocar cada elemento de valor $x$ en el cubo $B[x]$ .
- Al finalizar queda devolver los cubos en orden.

->[[3-A-GEI-Sort-h.pdf#page=20|Ejemplo Bucket Sort]]

> En el caso de ordenar números, podemos implementar los cubos como contadores, por otro lado si queremos ordenar datos según una clave, entonces los cubos han de ser colas.

El **coste** de Bucket Sort es $T(n) = O(n+m)$, si $m$ tiende a $n$ ($m = O(n)$), entonces obtenemos un coste lineal $O(n)$.

> [!note] Extensiónes de Bucket Sort
> El algoritmo puede implementarse de tal forma que los *cubos contengan elementos con diferentes claves*, en este caso añadimos el *coste adicional de ordenar* los elementos en cada cubo.
>  
> Una implementación típica es asumir que el input viene de una distribución uniforme de $[0,1)$, entonces se dividen los rangos de los valores y cada intervalo es un cubo. El coste es de $O(n\ log n)$ en caso peor, pero de media es lineal $O(n)$.

## Límites Superior e Inferior de Complejidad Temporal en un Problema

Un problema tiene un **límite superior** $T(n)$ si existe un algoritmo $A$ tal que para cada entrada $x$ de tamaño $n$, $A(x)$ devuelve la respuesta correcta en $\leq T(n)$ pasos. $$\exists A, \forall x \ t_A(x)\leq T(|x|)$$

Un problema tiene un **límite inferior** $L(n)$ si no existe un algoritmo que resuelva el problema en $< L(n)$ pasos para cualquier entrada $e$ de tamaño $n$.
$$\forall A, \exists x\ t_A(x)\geq T(|x|)$$

Para **demostrar un límite superior** es suficiente con encontrar un algoritmo $A$ tal que su límite se mantiene para toda entrada.

Para **demostrar un límite inferior** hace falta demostrar que para cualquier algoritmo posible, el tiempo de cada entrada es mayor o igual al límite inferior.

->[[3-A-GEI-Sort-h.pdf#page=34]]

## Bactracking
Los algoritmos de bactracking son una forma de navegar de forma sistematica a través de todas las posibles configuraciones del espacio de soluciones de un problema. 

> Una **configuración** es normalmente una permutacion de los objetos del problema o subconjunto de ellos, su definición depende del propio problema.

Para que este método sea viable necesitamos generar cada posible configuración exactamente una vez, hay que evitar repeticiones y configuraciones perdidas definiendo una orden sistematico de generación de configuraciones.

La búsqueda exhaustiva busca en todas las posibles configuraciones y permite resolver óptimamente pequeños problemas (con un gran coste temporal), backtracking es una técnica que guía esta búsqueda reduciendo así su coste.

> Se puede reducir aún más su coste usando técnicas de poda como ***branch and bound*** y ***branch and cut***. 

### Búsqueda Combinacional
La búsqueda combinacional consiste en buscar una configuración de elementos que satisfagan una condición o restricción.

Para este problema se puede usar la búsqueda exhaustiva con algoritmos de backtracking.

En búsqueda combinacional, representamos las configuraciones con un vector $A=(a_1, ..., a_n)$ donde $a_i$ es un elemento seleccionado de un conjunto ordenado de candidatos $S_i$ para la posición $i$.

> Esto significa que por cada posición $i$ existe un conjunto de candidatos $S_i$ ordenados según un criterio.

#### Procedimiento
La búsqueda consiste en **soluciones** que van *creciendo elemento a elemento*. En cada paso una solución parcial $(a_1, ..., a_k)$ es construida, se define el conjunto de candidatos $S_{k+1}$  y se **extiende la solución parcial** añadiendo el siguiente elemento ($a_{k+1}$) de $S_{k+1}$.

Siempre y cuando la extensión produzca una solución parcial más larga continuamos extendiendola, si en algún momento $S_{k+1} = \emptyset$ (nos quedamos sin candidatos) entonces tenemos que **deshacer** el último paso (backtrack) y **reemplazar** $a_k$ con el siguiente candidato en $S_k$.

[[6-A-GEI-backtrack-h.pdf#page=5|Implementación Iterativa]] y [[6-A-GEI-backtrack-h.pdf#page=6|Recursiva]].

### Optimización
Con la implementación actual tan solo encontrabamos soluciones exploranmdo el espacio de soluciones, para poder optimizar el problema podemos adaptar el esquema general para encontrar valores óptimos de problemas combinacionales óptimos. 

Para poder adaptar el esquema necesitamos que el algoritmo devuelva el valor de la característica a optimizar de las soluciones parciales, internamente puede tener en cuenta otros parámetros.

Para aplicar el esquema al algoritmo recursivo se han de realizar las siguientes [[6-A-GEI-backtrack-h.pdf#page=8|Modificaciones]].

### Generar Subconjuntos
Dado un conjunto de $n$ elementos, existen $2^n$ subsets en total y $\binom {n}{k}$ subsets con $k$ elementos.

Para representar los cambios de estado podemos usar el orden lexicografico para enumerar los subconjuntos y el símbolo * marcará las configuraciones sin extensiones.

**Ejemplo:**
![[Pasted image 20251112225022.png|550]]

> $\binom {n}{k}$ tiene com cota superior $n^k$ el cual es polinómico cuando $k$ es una constante (no depende de $n$).
### Generar Permutaciones
Dado un conjunto de $n$ elementos, existen $n!$ permutaciones, eso significa que hay $n$ elecciones para el primer elemento, $n-1$ para el segundo y así sucesivamente. $$S_k = [n]-A$$
> $n!$ puede ser acotado usando la fórmula de Stirling: $$n!\approx\sqrt{2\pi n}\left(\frac n e\right)^n$$

Ejemplos del uso del backtacking en [[6-A-GEI-backtrack-h.pdf#page=13|TSP]] y [[6-A-GEI-backtrack-h.pdf#page=15|0-1 Knapsack]] (dependen de la longitud de los números de entrada).

---

# Tema 2 - Algoritmos Voraces
Los algoritmos Voraces están diseñados principalmente para resolver problemas de **optimización combinatoria**. 

Estos, dada una entrada cualquiera hacen una seria de **decisiones óptimas locales** que resultan en una **solución optima global** (no necesariamente la mejor) que satisfaga una función objetivo.

Para poder aplicar algoritmos voraces y obtener una solución óptima o subóptima, hace falta que los problemas posean las siguientes 2 propiedades:
- **Greedy Choice Property:** Se puede llegar a un óptimo global seleccionando una secuencia de óptimos locales.
- **Optimal Substructure:** Después de realizar una decisión local, tiene que darse el caso en que hay una solución óptima al problema que extiende la solución parcial construida hasta el momento.

> Normalmente en estos problemas a cada paso hay que elegir un elemento según un criterio para satisfacer una restricción o función objetivo global.

> En muchos casos el criterio para seleccionar parte de la solución nos permite definir un orden global que guía el algoritmo global.

> Ordenar con MergeSort -> $O(n\ logn)$.
 
## Fractional Knapsack Problem
Uno de los problemas más representativos de los algoritmos voraces es el Fractional Knapsack, en este problema tenemos un saco que puede llevar un peso máximo $W$ y $n$ objetos cada uno con un peso $w_i$ y un valor $v_i$, el objetivo final es guardar fracciones de los objetos para maximizar el valor mientras esté dentro del peso permitido.

  - [[4-A-GEI-greedy-h.pdf#page=5|Resolución Mediante Algoritmos Voraces]] -> Escoger objetos según la relación $\frac {v_i}{w_i}$
  - [[4-A-GEI-greedy-h.pdf#page=10|Demostración Correcteza/Optimalidad]] -> Suponer que existe una solución óptima $S$ y compararla con nuestra solución (que asumimos que no es óptima) para llegar a una contradicción.
  - [[4-A-GEI-greedy-h.pdf#page=15|Demostración Coste]] -> Ordenar según la relación valor/peso ($O(n\ logn)$).

> La versión con objetos enteros (0-1 Knapsack) es un problema NP-hard en el que el algoritmo fraccionario no funciona.

## Scheduling
Este tipo de problemas se definen de la siguiente forma: Dado un conjunto de $n$ tareas (con diferentes características) y 1 o múltiples procesadores devolver un horario que indique cuando y donde cada tarea ha de ser ejecutada de tal forma que sea óptimo según un criterio objetivo.

Problemas típicos de scheduling con un único processador:
### Interval Scheduling
Las tareas de este problema tienen un tiempo de inicio y final, el objetivo final es maximizar el número de tareas realizadas.

- [[4-A-GEI-greedy-h.pdf#page=22|Resolución Mediante Algoritmos Voraces]] -> Ordenar de forma ascendente las tareas según el tiempo de finalización.
- [[4-A-GEI-greedy-h.pdf#page=26|Demostración Correcteza/Optimalidad]] -> Suponer que existe una solución óptima $S$ y demostrar que la tarea con el menor tiempo final pertenece a esta solución, luego demostrar por la propiedad de estructura óptima que se llega a una solución óptima global.
- [[4-A-GEI-greedy-h.pdf#page=29|Demostración Coste]] -> Ordenar según el tiempo de finalizació ($O(n\ logn)$).

> Cuando la diferencia en unidades entre la ventana de ejecución (p.e 24 horas) y los tiempos de finalización (segundos) se puede utilizar un algoritmo como counting sort y obtener un coste temporal de $O(n)$.

### Weighted Activity Selection
En este problema las tareas tienen un tiempo de incio y final además de producir un beneficio, el objetivo es hacer un horario que maximize el beneficio.

El objetivo de este problema es encontrar un conjunto de tareas multualmente compatibles tal que maximicen la suma de los beneficios.

> Es fácil probar criterios voraces y analizar su tiempo de ejecución, sin embargo es difícil establecer su correcteza y optimalidad, muchos algoritmos voraces no son correctos para todos los inputs.

### Lateness Minimization Problem
Las tareas tienen un tiempo de processado (que puede empezar en cualquier momento) y una "fecha límite" para ser realizada. 

Definimos el *retraso* de una tarea como el tiempo entre la deadline y su tiempo de finalización (siempre y cuando este sea mayor que el de la deadline, de otra forma es 0).

> Para considerar que una solución es correcta, esta no ha de poder superar un retraso máximo.

El objetivo es encontrar un horario que ejecute **todas** las tareas y que minimice el retraso total.

- [[4-A-GEI-greedy-h.pdf#page=42|Resolución Mediante Algoritmos Voraces]] -> Ordenar de forma ascendente según la deadline (Hacer primero las más urgentes).
- [[4-A-GEI-greedy-h.pdf#page=50|Demostración Correcteza/Optimalidad]] -> Asumimos horarios sin descansos y demostramos que es óptima usando Inversiones y el [[##Argumento del Intercambio]] .
- [[4-A-GEI-greedy-h.pdf#page=43|Demostración Coste]] -> Solo hace falta ordenar por lo tanto el coste es $O(n\ logn)$.

#### Argumento del Intercambio
Este argumento sirve para demostrar la optimalidad de ciertos algoritmos voraces del tipo scheduling.

Un horario $S$ tiene una inversión si $S(i) < S(j)$ y $d_j < d_i$, entonces si hay una inversión, debe haber una en posiciones consecutivas y intercambiando las tareas adyacentes, reduce el número de inversiones en 1.

Si demostramos que el intercambio no aumenta el retraso total, podemos aplicar estos intercambios hasta que obtengamos las tareas ordenadas según nuestro criterio sin aumentar el retraso total. Esto provaria que nuestra solución y criterio son optimos.

[[4-A-GEI-greedy-h.pdf#page=46|Explicación]] -> Dado dos tareas y una inversión, dependiendo de las deadlines, intercambiar las tareas o no modifica el retraso total ($f_j<d_i$) o solo lo mejora ($L'_i \leq L_j$).

> Hay que tener en cuenta que las tareas anteriores a $i$ y posteriores a $j$ siguen siendo las mismas en el mismo orden por lo que podemos definir $L$ como el retraso de las tareas < $i$ y $R$ como el retraso de las tareas posteriores a $j$, de esta forma solo hay que estudiar la inversión de las tareas adyacentes.

## Compresión de Datos
El objetivo de la compresión de datos es reducir el tiempo de transmisión de datos de gran tamaño y el espacio que ocupan.

Si por ejemplo usamos codificación de longitud variable, necesitamos un sistema que sea fácil de codificar y decodificar.

[[4-A-GEI-greedy-h.pdf#page=53| Ejemplo Cadenas ADN]] -> Asignar el prefijo más corto al elemento más frecuente.

### Códigos de Prefijos
Dado un conjunto de símbolos $\Sigma$ un **código de prefijo** es una transformación $\phi:\Sigma\rightarrow\{0,1\}^+$, es decir una función que transforma cada símbolo de $\Sigma$ en una cadena de uno o más bits, donde para dos símbolos diferentes $x,y\in\Sigma$$, sus prefijos $\phi(x),\ \phi(y)$ no son prefijos del otro.

Por ejemplo:
- Si $\phi(A) = 1$ y $\phi(C) = 101$ entonces $\phi$ no es una codificación de prefijos.
- Sin embargo si p.e $\phi(A) =1, \phi(T) = 01, \phi(G) = 000, \phi(C) = 001$ entonces $\phi$ si es una codificación de prefijos.

> Los códigos de pefijo son fáciles de decodificar de izquierda a derecha.

#### Árboles de Prefijos
Podemos identificar una codificación con la propiedad de prefijos con un árbol binario que denominamos árbol de prefijos.

Un **árbol de prefijos** $T$ es un árbol binario en el qual cada arista izquierda está etiquetada con 0 y cada arista derecha con 1, además cada símbolo de $\Sigma$ se representa con una hoja y las etiquetas desde la raíz hasta la hoja especifican el código para esa hoja.

Ejemplo:![[Pasted image 20251027200821.png|450]]

Dado un texto $S$ sobre un conjunto de símbolos $\Sigma$, con $|S| = n$ y la codificación de prefijos $\phi$, denominamos $B(S)$ a la longitud del texto codificado.

Definimos $f(x)$ como la frecuencia $\forall x\in\Sigma$ y podemos caracterizar $B(S)$ con la siguiente fórmula: $$B(S) = \sum_{x\in\Sigma}nf(x)|\phi(x)|=n\sum_{x\in\Sigma}f(x)|\phi(x)|$$
Finalmente definimos el **factor de compresión** $\alpha(S) = \sum_{x\in\Sigma}f(x)|\phi(x)|$ como la media de bits por símbolo.

> $|\phi(x)|$ es la profundidad de la hoja $x$ en el árbol $T$.

> [[4-A-GEI-greedy-h.pdf##page=58|Diferecia entre codificación de longitud fija y variable]] 

#### Codificación de Prefijos Óptima
Dado un texto, una codificación de prefijos óptima es una codificación que minimiza el número total de bits necesitados para codificar un texto.

> Símbolos más frecuentes tienen que ser asignados los prefijos más cortos.

Propiedad: Los códigos de Prefijos no son óptimos, [[4-A-GEI-greedy-h.pdf#page=61|Demostración]] -> Un árbol de prefijos óptimo ha de ser completo (cada nodo interior ha de tener 2 hijos).

#### Códigos de Huffman
Este método genera árboles binarios completos y etiquetados, de tal forma que las hojas están lo más cerca posible de la raíz, además los símbolos más frecuentes estarán más cerca de la raíz mientras que los menos frecuentes tendrán más profundidad.

El procedimiento es sencillo
- Dadas las frecuecias $f(x)$ de cada símbolo $x\in\Sigma$.
- Mantener una lista ordenada en una cola de prioridad $Q$ y constuir el árbol empezando por las hojas.
	1. Insertar los símbolos $x$ como hojas con clave $f(x)$ en $Q$.
	2. Extraer los primeros 2 elementos de $Q$ y unirlos con un nodo virtual cuya clave será la suma de frecuencias de sus hijos, finalmente insertar el nuevo nodo en $Q$.
- Cuando $Q$ tenga tamaño 1, entonces el elemento resultante será el árbol de prefijos con una codificación óptima.

> [[4-A-GEI-greedy-h.pdf##page=64|Algoritmo en Pseudocódigo]] y [[4-A-GEI-greedy-h.pdf##page=65|Ejemplo]]

- [[4-A-GEI-greedy-h.pdf#page=72|Demostración Correcteza/Optimalidad]] -> Probar la propiedad Greedy y la Subestructura Optima.
- [[4-A-GEI-greedy-h.pdf#page=64|Demostración Coste]] -> Si se implementa $Q$ con un heap el coste temporal es $O(n\ logn)$.

## Algoritmos de Aproximación
Un **algoritmo de aproximación** siempre calcula una solución cercana al óptimo. Los algoritmos voraces son una de las técnicas usadas para crear estos algoritmos.

Para cualquier problema de optimización, definimos $c(*)$ como el valor de la función de aproximación y $Apx$ un algoritmo que para cada entrada $x$ produce una soución válida $Apx(x)$ de $x$. Si $opt(x)$ es el coste de la solución óptima de $x$.

Para un **ratio de aproximación** $r>1$, $Apx$ es una ***r-approximation algorithm*** si para cada entrada $x$: $$ \frac 1 r\leq \frac{Apx(x)}{opt(x)}\leq r$$
Para un problema de optimización, para cada entrada $x$ se rquiere:
- En un problema de maximización $Apx(x)\leq opt(x)\leq rApx(x)$.
- En un problema de minimización $opt(x)\leq Apx(x)\leq ropt(x)$

[[4-A-GEI-greedy-h.pdf#page=79|Ejemplo con el Problema de Cobertura de Vértices]]

---

# Tema 3 - Minimum Spanning Trees
## Introducción MST
El problema MST (Minimum Spanning Trees) se define de la siguiente forma:
- Tenemos un conjunto de lugares y para algunos pares de lugares se pueden construirr enlaces que conecten ambos lugares con un cierto coste.
- El objetivo del problema es construuir una red conectando todos los lugares con coste mínimo. El resultado es un **árbol de expansión mínimo**.

**Propiedades de Árboles:**
- Cualquier grafo connexo no dirigido con $n$ vertices y $n-1$ aristas es un árbol. Además cualquier grafo no dirigido es un árbol si existe un único camino entre cualquier pares de nodos.

- Dado un grafo no dirigido $G = (V,E)$, un subgrafo $G'=(V',E')$ de $G$ es de extensión si $V' = V$, por tanto un árbol de extensión de $G$ es un subgrafo de extensión que tambien es un árbol tal que $|V'| = |V| = n$, $E'\subseteq E$  y $|E'| = n-1$.

> Cualquier grafo connexo tiene un árbol de expansión.

**Definiciones:**
- Un **camino** es una secuencia de vértices consecutivos.
- Un **ciclo** es un camino que acaba y empieza en el mismo vértice.
- Un **corte** es una partición de $V$ en dos conjuntos: $S$ y $V-S$.

**Propiedades MST:**
Dado un gráfo con pesos $G = (V,E,w)$ con pesos diferentes en todas sus aristas.

Un MST $T$ de G sigue las siguientes propiedades:

## Propiedad de Corte
$\forall e\in T \Leftrightarrow e$ es la arista de menor peso entre un corte de $G$. 

- [[5-A-GEI-mst-h.pdf#page=8|Demostración]] -> Si la arista $e \in E(T)$ no es la arista mínima entre un corte de $G$, entonces podemos substituir $e$ por una arista de menor peso generando así un árbol de expansión con un coste menor.

## Propiedad de Ciclo
$\forall e\not\in T \Leftrightarrow e$ es la arista de mayor peso entre un ciclo de $G$.

- [[5-A-GEI-mst-h.pdf#page=10|Demostración]] -> Para una arista $e \not\in T$, añadirla a $T$ crea un grafo $T + e$ con un único ciclo $C_e$ que involucra $e$, si $e$ no es la arista de mayor peso en $T$, entonces podemos eliminar otra arista del ciclo para obtener un árbol de expansión con menor coste.
- [[5-A-GEI-mst-h.pdf#page=11|Ejemplo]]

## Algoritmo Genérico
Este algoritmo usa dos reglas para añadir o descartar aristas formando una subestructura óptima y sirve para diseñar un algoritmo voraz.

**Regla Azul (Propiedad de Corte):** Dado un conjunto de corte entre $S$ y $V-S$ sin aristas azules seleccionar una arista sin colorear con peso mínimo y pintarla azul.

**Rgla Roja (Propiedad de Ciclo):** Dado un ciclo $C$ sin aristas rojas, seleccionar una arista sin colorear de C con tamáño máximo y pintarla roja.

Procedimiento -> Aplicar la regla **roja** y **azul** hasta tener solo $n-1$ aristas azules, estas formaran el MST.

[[5-A-GEI-mst-h.pdf#page=13|Ejemplo Visual]]

[[5-A-GEI-mst-h.pdf#page=31|Demostración Correcteza y Coste]] -> El árbol generado cumple tanto la propiedad de corte como la de Ciclo (Correcto y Óptimo), además como a cada iteración se añade o se quita una arista, el coste es O(m).

Seguimos necesitando una implementación, de los muchos propuestos estudiaremos el **Algoritmo de Prim** y el **Algoritmo de Kruskal**.

## Algoritmo de Prim
Empezando desde un vértice $V$ cualquiera, $T$ crece añadiendo la arista (y el vértice al que esta conectado) de menor peso conectado a un vértice de $T$ (del conjunto corte $V(T), V-V(T)$) usando la regla azul y una cola de prioridad $Q$.

[[5-A-GEI-mst-h.pdf#page=53|Demostración Correcteza]] -> Aplica **la regla roja** pues descarta las aristas de mayor coste que forman ciclos (al solo escojer las aristas de menor peso conectadas a vértices fuera del árbol) y aplica **la regla azul** pues solo añade las aristas de menor peso entre el corte $V(T), V-V(T)$.

[[5-A-GEI-mst-h.pdf#page=54|Demostración Coste]] -> Dependiendo de la implementación de la cola de prioridad $Q$ podemos obtener un coste de hasta $O(|E|+|V|lg|V|)$

[[5-A-GEI-mst-h.pdf#page=53|Implementación en Pseudocódigo]]

[[5-A-GEI-mst-h.pdf#page=36|Ejemplo Visual]]

## Algoritmo de Kruskal
Considera cada arista en orden creciente en función del peso para crear un bosque usando tanto la regla azul como la roja, luego el algoritmo acaba cuando el bosque se convierte en un árbol.

Especificamente escoge la arista de menor peso para algún corte.

**Coste**:
Si ordenamos los vértices obtenemos un tiempo $O(m\ logm)$, como $m \leq n^2$ tenemos al final un coste $\textbf{O(m\ logn)}$.

Para una implementación eficiente del algoritmo necesitamos seleccionar una estructura de datos adecuada.

Por las propiedades del problema y el algoritmo, la mejor implementación la obtenemos utilizando la estructura de datos Union-Find -> [[5-A-GEI-mst-h.pdf#page=69|Más Info]].

[[5-A-GEI-mst-h.pdf#page=75|Demostración Coste]] -> Finalmente usando un analísis amortizado y como todavía tenemos que ordenar las aristas, obtenemos un coste final de $\textbf{O(n+m\ logn)}$.

> Sin ordenar el algoritmo queda en $O(n+m)$ .

[[5-A-GEI-mst-h.pdf#page=74|Implementación en Pseudocódigo]]

[[5-A-GEI-mst-h.pdf#page=56|Ejemplo Visual]]

## Clustering
Es el proceso de agrupar una serie de datos en grupos. Los datos de estos grupos comparten ciertas características o similitud. Normalmente se utiliza una distancia (euclidiana o no) para medir la diferencia entre dos objetos.

Un $k$-clúster es una partición del conjunto de datos en $k$ grupos disjuntos.

Definimos el espaciado $s$ de un $k$-cluster como la distancia mínima entre cualquier par de puntos en diferentes clusters.

El problema del **single-link clustering** consiste en dado un conjunto de datos y una función que mide la distancia y un número de clusters ($k>0$) encontrar un $k$-clustering que **maximize el espaciado** $s$.

**TrKruskal**
Un método es aplicar una versión modificada del algoritmo de Kruskal, **TrKruskal**, que para cuando el bosque alcanza $k$ árboles.

[[5-A-GEI-mst-h.pdf#page=84|Demostración Coste]] -> El coste es de $n^2\ logn$ pues se han de ordenar $n^2$ aristas.
[[5-A-GEI-mst-h.pdf#page=84|Demostración Correcteza]] -> Suponer una solución mejor y demostrar que su espaciado es menor o igual que el de nuestra solución. [ChatGPT - Justificación TrKruskal correcta](https://chatgpt.com/s/t_6900f42e6cf88191b13140dc1869cc8e)
j)

## Particiones
Una particion $\Pi$ de un conjunto no vacio $A$ es una coleccion de subconjuntos no vacios $\Pi = \{A_1,\dots,A_k\}$ tal que subconjuntos diferentes no comparten elementos de $A$. 

$$ i\neq j \to A_i\cap A_j = \emptyset$$

$$A=\cup_{1\leq i \leq k} A_i$$

> Cada $A_i$ se denomina bloque de la partición $\Pi$.

Dada una partición $\Pi$ de $A$, ésta induce una relación de equivalencia $\equiv_\pi$ tal que si $x \equiv_\pi y$ entonces $x$ e $y$ pertenecen a un mismo bloque $A_i \in \Pi$. (p.e una partición por la paridad de los números).

Al subconjunto de elementos equivalentes a otro $x$ se denomina **clase de equivalencia** de $x$. Cada uno de los bloques de la partición es por tanto una clase de equivalencia.

Un elemento cualquiera de la clase/bloque $A_x$ se denomina **representante de la clase**.

Para trabajar eficientemente con particiones, necesitamos una estructura de datos que nos permita determinar si dos elementos pertenecen al mismo bloque (**FIND**) y por otro lado fusionar bloques de elementos distintos en uno solo (**UNION**).

Esta estructura se denomina **Union-Find** o **mfsets** y consta de las siguientes operaciones:
- **MAKE**: Dado un conjunto $A:|A| = n$, crea una partición consistente en $n$ bloques, cada uno conteniendo un solo elemento.
- **FIND**: Dado dos elementos $i$ y $j$ determina si pertenecen a un mismo bloque.
- **UNION**: Dado dos elementos $i$ y $j$ fusiona los bloques a los que pertenece en un solo bloque y lo devuelve.

> Antes de cualquier UNION, hace falta usar FIND para comprobar que $i$ y $j$ pertenecen a bloques diferentes.

**Implementaciones:**
- **Quick-Find:** Consiste en representar la partición mediante un vector $P$ y almacenar en $P[i]$ el representante de la clase a la que pertenece $i$. Así FIND tienen coste constante y UNION tendrá coste $\Theta(n)$ (cambiar los representantes).
- **Quick-Union:** 
- Seguir 278
---

# Tema 4 - Programación Dinámica
## Introducción Programación Dinámica
La programación dinámica es una técnica usada para **implementar eficientemente algoritmos recursivos**, esta técnica consiste en ordenar resultados parciales y reutilizndolos cuando sean necesarios.

Para poder aplicar programación dinámica correctamente es necesario que el problema cumpla 3 características:
- **Que sea divisible en subproblemas**: El problema global se puede resolver dividiendolo en suproblemas con una estructura similar pero de menor tamaño.
- **Que siga la propiedad de las subestructuras óptimas:** La solución óptima del problema global se puede obtener de la composición (relativamente simple) de subproblemas óptimos. 
- **Que resuelva subproblemas repetidos:** El algoritmo recursivo resuelve un número pequeño de subproblemas distintos, pero estos son resueltos repetidamente.

> El último punto nos permite explotar ***memoización*** y almacenar valores intermedios en una estructura o diccionario de datos apropiada para reusarlos cuando sean necesarios.

Programación Dinámica comparte similitudes con los algoritmos voraces, sin embargo la principal **diferencia** entre ambos es que mientras que *greedy escoge en cada paso el óptimo local* (solo explora un subproblema), *programación dinámica explora todos los posibles subproblemas*.

> También se diferencia de Dividir y Vencerás en que los subproblemas no son necesariamente fracciones del tamaño del problema original como ocurre en Dividir y Vencerás.

## Procedimiento para Resolver Problemas Mediante PD
1. Caracterizar la estructura de los subproblemas: Definir variables y verificar que el espacio de subproblemas no es exponencial.
2. Definir Recursivamente el valor de una solución óptima: **Encontrar la recurrencia correcta** (solución global como función de soluciones de subproblemas).
3. Calcular y memoizar de abajo arriba el coste de la solución: Almacenar las soluciones de los subproblemas hasta encontrar el valor óptimo para el problema global.
4. Construir la solución óptima: Calcular información adicional para "rastrear" y reconstrir la solución óptima a partir del valor óptimo.

Veremos a continuación unos ejemplos de la aplicación de programación dinámica en algunos problemas:
### Weighted Activity Selection
El problema consiste en dado un conjunto de actividades donde cada una tiene un peso y tiempo de inicio y de finalización, encontrar el subconjunto de actividades mutuamente compatibles tal que se maximice el peso total.

> Con greedy vimos que no siempre conseguiamos una solución a este problema. 

- [[7-A-GEI-PD-Basics-h.pdf#page=13|Recurrencia]]: Tenemos $n$ subproblemas, definimos $Opt(j)$ como la solución óptima para un problema con acrividades de 1 a $j$ y $p(i)$ como el número más grande tal que $j<i$ y que $i$ y $j$ sean disjuntos (por el contrario 0), entonces nos queda la siguiente recursión: 
![[Pasted image 20251118215219.png]]

> Con $0 < j < n$, en cada subproblema se coge el óptimo del problema cuya última actividad sea disjunta a $t_j$ y añadimos su peso, si no tiene actividades compatibles, entonces se mantiene el último óptimo.
- [[7-A-GEI-PD-Basics-h.pdf#page=20|Estructura de datos]]: Utilizaremos dos vectores, un $P$ que almacenará todos los $p(j)$ y un $W$ que almacenará las soluciones óptimas de cada subproblema.
- [[7-A-GEI-PD-Basics-h.pdf#page=16|Correcteza]]: Por cada tarea $j$ tenemos dos casos, o que $j$ pertenezca a la solución óptima ($O_j$) (y que ningúna tarea no compatible con $j$ pertenezca) o que $j$ no pertenezca.
- [[7-A-GEI-PD-Basics-h.pdf#page=17|Coste]]: El algoritmo constará de 3 fases, el preproceso (calcular p(j)s) con coste $O(nlogn)$, Iterar sobre los subproblemas con coste $O(nlogn+n)$ y reconstruir la solución con coste $O(n)$. Por lo que el coste total es de $O(nlogn+n)$.
- Para recuperar la solución tan solo hay que mirar el máximo entre $W[p[j]]+w_j$ y $W[j-1]$.
### 0-1 Knapsack
En este problema tenemos un conjunto de objetos con un peso y valor asociado y un peso máximo que no podemos superar, el objetivo es escoger objetos enteros maximizando el valor sin superar el peso máximo.

Definimos los subproblemas de la forma $[i,x]$, estos representan la solución óptima para los objetos ${1, ..., i}$ con un peso máximo $x$. 

- [[7-A-GEI-PD-Basics-h.pdf#page=26|Recurrencia]]: Para una solución óptima $S$, tenemos que el último objeto o bien es parte de $S$ ($n\in S\to S-{n}\text{es óptimo para }[i-1,x-w_n]$) o bien no pertenece a $S$ ($n \not\in S \to S \text{ es óptimo para } [i-1,x]$). La recurrencia nos queda como:
![[Pasted image 20251118234250.png]]

- [[7-A-GEI-PD-Basics-h.pdf#page=27|Estructura de Datos]]: Definimos una tabla $P$ que almacena los valores óptimos para cada subproblema. (Costre **pseudopolynomial** $O(nW)$, es decir exponencial en el número de bits que se necesitan para representar $W$).

- [[7-A-GEI-PD-Basics-h.pdf#page=29|Recuperar la Solución]]: Para recuperar la solución, creamos otra tabla $K$ que indique con que método se ha obtenido el máximo ($K[i,j] = 1$ si $i \in S$, por el contrario $K[i,j] = 0$), esta tabla $K$ luego la utilizamos para recorrer $P$ de forma inversa y recuperando los objetos que pertenecen a $S$.
- [[7-A-GEI-PD-Basics-h.pdf#page=33|Coste]]: El coste del algoritmo es de $O(nW)$ y su coste temporal y espacial depende del nº de bits que codifican $W$, si por ejemplo usamos la codificación unaria, el coste espacial es polinómico.

> [[7-A-GEI-PD-Basics-h.pdf##page=28|Ejemplo]]

## Programación Dinámica para Secuencia de Pares
A continuación veremos 3 problemas de programación dinámica sobre secuencias de ADN, podemos ver el ADN como una secuencia de carácteres {A,T,G,C} que evolucionan a través de la mutación, eliminación y inserción de carácteres.

### Distancia de Edición
Este problema consiste en convertir una cadena $X$ en otra $Y$ utilizando el mínimo número de operaciones. (Asumimos que todas las operaciones se realizan sobre $X$).

La distrancia de edición o **distancia de Levenshtein** consta de conjunto de operaciones que son la inserción, eliminación y modificación de carácteres (asumimos que el coste de cada op es 1).

> [[7-A-GEI-PD-Basics-h.pdf#page=42| Ejemplo]]

En una solución óptima $O$, la distancia de edición de dos cadenas $X = {x_1 \ ...\ X_n}$ e $Y = y_1\  ...\ y_m$ tienen tres posibles alineaciones:

![[Pasted image 20251119003344.png]]

1. $O$ **borra** $X_n$ y transforma óptimamente $x_1\ ... x_{n-1}$ a $y_1, ..., y_m$.
2. $O$ **inserta** $y_m$ al final de $x$ y transforma óptimamente $x_1\ ... x_{n-1}$ a $y_1, ..., y_m$.
3. Si $x_n \neq y_m$, $O$ **modifica** $x_n a y_m$ y transforma óptimamente $x_1\ ... x_{n-1}$ a $y_1, ..., y_m$.

A partir de analizar el caso del último elemento podemos definir la estuctura de datos como una tabla $E[i,j]$ que almacenará la distancia mínima de edición de $X[i]$ a $Y[j]$, además de la operación realizada.

![[Pasted image 20251119003838.png|550]]

Entonces la recurrencia queda como:
![[Pasted image 20251119003909.png]]

donde $\lambda$ es el caso base y:

![[Pasted image 20251119003917.png]]

[[7-A-GEI-PD-Basics-h.pdf#page=46|Coste]]: El coste en espacio y tiempo es de $O(nm)$.

[[7-A-GEI-PD-Basics-h.pdf#page=48|Recuperar la Solución]]: Para recuperar la solución, E ha de guardar la última operación realizada, de esta forma podemos navegar la tabla desde $E[n,m]$ hasta el caso base haciendo uso de la recurrencia, de esta forma obtenemos la secuencia de operaciones realizada.

> [[7-A-GEI-PD-Basics-h.pdf##page=47|Ejemplo]] (E guarda la última operación realizada como una flecha).

### Subsecuencia Común más Larga
Una cadena $Z$ es una subsecuencia de otra $X$ si hay una subsecuencia de enteros $1 \leq i_1 \leq ... \leq i_k \leq n$ tal que $z_j = x_{i_j}$. Es decir una secuencia de carácteres no necesariamente consecutivos. (TTT es subsecuencia de ATATAT).

Este problema trata de encontrar la subsecuencia $Z$ más larga que sea común de las secuencias $X$ e $Y$.

**Caracerización de la solución óptima** 

Podemos definir $Z$ como $Z = x_{i_1} ... x_{i_k} = y_{j_1}...y_{j_k}$, es decir una secuencia de $k$ carácteres que sea común entre X e Y, esta es la secuencia que queremos maximizar.

El último carácter de la súbcadena común (Z) de X ($x_{i_k}$) puede aparecer en otras posiciones después de $i_k$, pero no después de $j_k$ en Y y viceversa, sinó podriamos extender la subcadena y Z no seriá máxima.

Existe una solución óptima en que $i_k$ y $j_k$ son las últimas ocurrencias de un carácter $a$ en X e Y respectivamente.

Si definimos $X^- = x_1 ... x_{n-1}$ y $Y^- = y_1 ... y_{m-1}$, según $x_n$ y $y_m$ tenemos:

- Si $x_n = y_m$, entonces $i_k = n$ y $j_k = m$ tal que $Z^- = x_{i_1} ... x_{i_{k-1}}$ es una lcs de $X^-$ y $Y^-$.

- Si $x_n \not = y_m$, entonces tenemos tres posibles casos:
1. Si $i_k<n$ y $j_k<m$, Z es una lcs de $X^-$ y $Y^-$
2. Si $i_k=n$ y $j_k<m$, Z es una lcs de $X$ y $Y^-$
3. Si $i_k<n$ y $j_k=m$, Z es una lcs de $X^-$ y $Y$

Nuestro subproblema entonces es encontrar el lcs de pares de prefijos entre X e Y -> $c[i,j]$ = longitud del LCS de $X[i]$ y $Y[j]$ y queremos $c[n,m]$.

Por lo tanto nuestra recurrencia queda como:

![[Pasted image 20251127163212.png|550]]
> [[7-A-GEI-PD-Basics-h.pdf##page=55|Algoritmo]]

Como el algoritmo realiza dos llamadas recursivas y explora un árbol de profundidad $O(n+m)$, el **coste** del algorimto es de $2^{O(n+m)}$.

> El coste de la [[7-A-GEI-PD-Basics-h.pdf##page=56|recuperar la solución]] en $O(n+m)$ y este consiste en navegar la tabla $c[\ ][\ ]$ según que operación a sido la última en ser aplicada. 

### Más Ejemplos
- [[7-A-GEI-PD-Basics-h.pdf#page=49|Subcadena Común más Larga]]
- [[8-A-GEI-PD-MoreExamples-h.pdf#page=2|Multiplicando Secuencias de Matrices]]
- [[8-A-GEI-PD-MoreExamples-h.pdf#page=28|(Árboles) Maximum Weight Independent Set]]
## Caminos Cortos en Digrafos
### Introducción y Definiciones
Dado un grafo dirigido $G = (V,E)$ con pesos $w:E\to\mathbb{R}$, definimos un camino como la secuencia de vértices $p = (v_0,..., v_k)$ tal que $(v_i, v_{i+1})\in E$ para $0\leq i < k$.

#### Longitud y Peso del Camino
Definimos la **longitud del camino** $p$ como el número de vértices que lo componen $len(p) = k$ y el **peso del camino** $p$ como la suma de pesos de las aristas que lo forman $w(p) = \sum_{i=0}^{k-1} w(v_i,v_{i+1})$ 

> Escribimos $u\leadsto ^p v$ para decir que el camino $p$ empieza en $u$ y acaba en $v$.

#### Distancia entre Vértices
Definimos la **distancia** entre dos nodos $u$ y $v$ ($\delta(u,v)$) en un grafo dirigido como el valor del camino de menor peso entre los vértices $u$ y $v$.

Tenemos dos posibilidades:
- No hay camino de $u$ a $v$ -> $\delta(u,v)=+\infty$
- Existe un camino de $u$ a $v$ -> $\delta(u,v) = min_p{w(p)|u\leadsto^pv}$

Además existe un último caso especial que es cuando el grafo dirigido contiene un **ciclo con pesos negativos**, si un grafo contiene uno, la distancia mínima entre dos vértices cuyo camino pasa por el ciclo sería $-\infty$ porque a cada vuelta que demos en el ciclo, la distáncia disminuirá.

#### Camino más Corto
Definimos el camino más corto entre dos pares de vértices $u$ y $v$ como el camino $p$ que empieza en $u$ y acaba en $v$ cuyo peso es igual a la distancia entre los vértices ($w(p) = \delta(u,v)$).

> En otras palabras el camino de menor peso entre $u$ y $v$, siempre y cuando la distancia entre los vértices esté definida.

> Las definiciones cambian si tratamos con grafos no dirigidos o sin pesos -> [[9-A-GEI-Gdistance-h.pdf#page=13]]

### Propiedades de los Caminos más Cortos
- **Subestructura Óptima:** Para cualquier par de vértices $i,j$ que pertenecan a un camino más corto $p$, el camino entre $i$ y $j$ más corto es un subcamino de $p$.
- **Desigualdad Triangular:** Por definición, el peso del camino más corto es igual a la distancia de sus vértices y es menor al peso de cualquier otro camino, ya que si hubiera uno de menor peso, entonces la distancia y el camino no serían mínimos.  
- **Árbol del Camino más Corto:** Dado un vértice $s$ y subconjuntos de vértices y aristas $V'$ y $E'$, un árbol de caminos más cortos es un árbol enraizado en $s$ donde $V'$ es el conjunto de vértices que se pueden alcanzar desde $s$ tal que el camino de $s$ a culquier $v$ tiene peso $\delta(s,v)$. (Contiene todos los caminos mínimos de $s$ a cualquier vértice de $V'$).
> La solución óptima del problema global se puede obtener de la composición (relativamente simple) de subproblemas óptimos.

### Problemas de Caminos más Cortos
#### Una sola Fuente
Este problema consiste en encontrar el camino más corto entre $s$ y todos los vértices del grafo (si existen y se pueden definir).

De forma general, para resolver este problema se sobreestima la distancia entre $s$ y todos los vértices ($\delta(s,v) = +\infty$) y se usa una lista que contiene el predecesor de cada vértice. 

Luego se itera sobre el grafo y se van actualizando las distancias y predecesores hasta que converga. 

En cada arista se aplica una operación de **relajación** donde se actualizan la distancia y el predecesor del vértice destino si se descubre un camino más corto desde $s$ -> [[9-A-GEI-Gdistance-h.pdf#page=21|Más Información]].

> Estos algoritmos asumen que el grafo se construye como una lista de adyacencias.

Principalmente se usan dos algoritmos:
##### Algoritmo de Dijkstra
> Solo funciona con pesos positivos
- [[9-A-GEI-Gdistance-h.pdf#page=24|Implementación]]: Exploración con cola de prioridad y relajando aristas.
- [[9-A-GEI-Gdistance-h.pdf#page=26|Correcteza]]: Por inducción podemos demostrar que el peso de los caminos mínimos que encuentra son iguales a la distancia entre los vértices.
- [[9-A-GEI-Gdistance-h.pdf#page=27|Coste]]: Dependiendo de la estructura que usemos para la cola de prioridad podemos obtener un tiempo de $O(m\log n)$ usando un heap o $O(m + n\log n)$ usando un heap de fibonacci.

##### Algoritmo de Bellman-Ford
> Funciona con cualquier tipo de pesos y detecta ciclos de peso negativo.
- [[9-A-GEI-Gdistance-h.pdf#page=29|Implementación]]: Relaja todas las aristas con i nodos ¿?
- [[9-A-GEI-Gdistance-h.pdf#page=33|Correcteza]]: Por inducción podemos determinar que en cada iteración $i$ el algoritmo  detecta los caminos más cortos con como mucho $i-1$ aristas. Además podemos demostrar que el algoritmo calcula correctamente las distancias si no existe un ciclo negativo y que de haberlo el algoritmo lo detecta al no cumplir la desigualdad triangular.
- [[9-A-GEI-Gdistance-h.pdf#page=32|Coste]]: El coste es $O(nm)$ porque relaja $n$ veces todas las aristas ($m$).

> Para **grafos dirigidos acíclicos** podemos aplicar ordenación topológica para obtener el camino mínimo (siempre y cuando exista). Coste $O(n+m)$.

#### Todos los Pares
Este problema consiste en encontrar el camino más corto entre todos los pares de vértices de un grafo (sin ciclos negativos).

Una forma simple de calcularlo seria ejecutar $n$ veces el algoritmo de Bellman-Ford ($O(n^2m$)) o Dijkstra ($O(nm\log n)$). 

Asumiremos que el grafo se representa como una matriz de adyacencia $n\times n$ W tal que:

![[Pasted image 20260207203203.png]]

El algoritmo finalmente devolvera una matriz $n\times n$ D con las distancias de los caminos mínimos y otra matriz $n\times n$ P con los predecesores de $j$ en un camino de $i$ a $j$.

Principalmente veremos dos algoritmos:
##### Algoritmo de Floyd-Warshall
Es un algoritmo de programación dinámica tal que:
- [[9-A-GEI-Gdistance-h.pdf#page=45|Recurrencia]]: La distancia entre dos vértices $i$ y $j$ es $w(i,j)$ si no hay vértices intermedios. En caso de que los haya la distancia es el mínimo de la distancia con un vértice menos o la suma del camino de $i$ a $k$ y de $k$ a $j$.
- [[9-A-GEI-Gdistance-h.pdf#page=46|Implementación]]: Algoritmo de programación dinámica donde se prueban todos los $k$, $i$, $j$
- **Coste**: El algoritmo consta de 3 bucles de O(n) por lo que el coste final es de $o(n^3)$.
- **Correcteza:** Como en PD, se puede demostrar por subestrucura óptima y el argumento de la recurrencia
- [[9-A-GEI-Gdistance-h.pdf#page=48|Recuperación de la Solución]]: En este caso recuperar la solución consiste en construir y devolver la matriz de predecesores $P$. Para ello usamos la siguiente recurrencia y modificamos ligeramente la implementación. (El coste sigue siendo $O(n^3)$).

##### Algoritmo de Johnson
Este algoritmo es más eficiente para grafos dispersos donde $m = o(n^2)$.

El grafo de entrada está representado como una lista de adyacencia la qual asumimos que no tiene ciclos negativos (el algoritmo los detectará igualmente).

El funcionamiento de este algoritmo es bastante sencillo: 

1. Aplica Bellman-Ford para reducir los problemas a uno con pesos positivos 
    - El siguiente lema nos muestra que para un cierto camino, podemos modificar los pesos de sus vértices sin modificar el peso del mismo.
![[Pasted image 20260207203307.png]]
    - Para aplicar BF, añadimos un vértice $s$ al grafo y aristas $(s,v)\forall v\in V$ con $w(s,v) = 0$, y aplicamos BF sobre $s$ a todos los vértices. Lo que obtenemos son caminos son las distancias de $s$ a $v$ igual a 0 o negativos.
    - Una vez obtenemos las distancias modificamos los pesos de los vértices del grafo original de acuerdo al lema anterior y obtenemos un grafo $G'$ sin pesos negativos que mantiene los pesos de los caminos. 

2. Finalmente ejecuta $n$ veces el algoritmo de Dijkstra sobre el grafo $G'$
> [Video](https://www.youtube.com/watch?v=MV7EAD9zL64)

- [[9-A-GEI-Gdistance-h.pdf#page=56|Implementación]]: 
- **Correcteza**: La primera parte se basa en el siguiente [[9-A-GEI-Gdistance-h.pdf#page=52|lema]].
- **Coste**: $O(nm) + el coste de $n$ llamadas de Dijkstra -> $O(nm + n^2\log n)$


#### Conclusiones
![[Pasted image 20260207203352.png]]

Para grafos dispersos usar el algoritmo de Johnson.
Para grafos densos usar el algoritmo de Floyd-Warshall.

Dijkstra además devuelve los vértices ordenados por distáncias.

---

# Tema 5 - Flujo de Redes
## Introducción y Definiciones
En el contexto de flujo de redes definimos una red $N$ como un grafo dirigido etiquetado $N = (V,E,c,s,t)$ tal que:
- $V,E$ son los vértices y aristas del grafo dirigido
- $s \in V$ son los vértices "fuente".
- $t \in V$ son los vértices "sumidero".
- $c:E\to \mathbb{R^+}$ son las capacidades de flujo de las aristas.

Un **flujo** es una asignación $f:E\to\mathbb{R^+}\cup\{0\}$ que sigue las leyes de **Kirchoff** tal que:
- El flujo asignado a una arista es un valor entre 0 y la capcacidad de la arista.
- El flujo se conserva, es decir para todos los vértices (a excepción de las fuentes y sumideros), la cantidad de flujo que llega es la misma que la que sale.
- El **Valor de un Flujo** es: $$|f|=\sum_{v\in V} f(s,v) = f(s,V) = f(V,t)$$
> Decimos que una arista está saturada cuando el flujo que la atraviesa es igual a su capcacidad.

## El Problema de Máximo Flujo
Este problema consiste en dada una red $N = (V,E,c,s,t)$, encontrar el flujo de mayor valor en $N$.

### Cortes $(s-t)$
Denominamos un corte $(s-t)$ como una partición de $N$ tal que $V = S\cup T$ y $(S\cap T = \emptyset)$ con $s\in S$ y $t\in T$.

La capacidad del corte es la suma de las capacidades de los vértices que salen de $S$ a $T$, ($c(S,T)=\sum_{u\in S}\sum_{v\in T}c(u,v)$)

El flujo que cruza el corte se calcula como: $$f(S,T) = \sum_{u\in S}\sum_{v\in T}f(u,v)-\sum_{v\in T}\sum_{u\in S}f(v,u)$$
> En otras palabras el flujo de S a T menos el flujo de T a S.

![[Pasted image 20260109131806.png]]

> Debido a la restricción de capacidad, tenemos que: $f(S,T) \leq c(S,T)$

#### El Problema de Corte Mínimo
Este problema consiste en dada una red $N = (V,E,c,s,t)$, encontrar el corte $(s,t)$ de capacidad mínima en $N$. (En otras palabras, el cuello de botella de la red)

Si cambiamos la entrada añadiendo $c$ > 0 a la capacidad de cada arista, puede ser que el corte deje de ser un corte mínimo.

![[Pasted image 20260109131641.png]]

En cambio si multiplicamos por $c$ > capacidad de cada arista, la capacidad de cualquier corte (s,t) en la nueva red es $c$ veces su capacidad en la red original.

![[Pasted image 20260109131614.png]]

## Propiedades de Flujos y Cortes
Definimos el flujo de un vértice $v$ a un conjunto de vértices $U$ ($U\subseteq V \land v\not\in V$) tal que:
- $f(v,U) = \sum_{u\in U} f(v,u)$ y $f(U,v) = \sum_{u\in U} f(u,v)$

Para un corte s-t (S,T) con $v\in S$ definimos $S'=S \setminus \{v\}$ y $T' = T\cup \{v\}$ y entonces:
$$f_{-v}(S,T)=\sum_{u\in S'}\sum_{w\in T}f(u,w)-\sum_{w\in T}\sum_{u\in S'}f(w,u)$$
> Este flujo mide la contribución a $f(S,T)$ de las aristas que no pasan por v

> [!NOTE] Conservación de Flujo en cortes $(s-t)$
> Para una red $N$ y un flujo $f$ de $N$, para cualquier corte (s-t) el flujo $f(S,T) = |f|$.
> [[10-A-GEI-MaxFlow-h.pdf#page=15,16|Demostración]] 

## Gráfo Residual
Dada una red $N$ en la qual pasa un flujo $f$, definimos el grafo residual $G_f = (V, E_f,c_f)$ como el grafo etiquetado con pesos con los mismos vértices y con un conjunto de aristas en las que diferenciamos 2 tipos:
- **Aristas Forward:** Si $c(u,v) - f(u,v) > 0$, entonces $(u,v) \in E_f$ y $c_f(u,v)= c(u,v) -f(u,v)>0$ (Aristas que representan la capacidad residual y pueden ser empleadas).
- **Aristas backward:** Si $f(u,v) > 0$, entonces $(v,u) \in E_f$ y $c_f(v,u) = f(u,v)$ (Aristas que representan el flujo de t a s y pueden ser redireccionadas).

> En otras palabras el  gráfico residual representa la capacidad sobrante de una red $N$ por la cual pasa un flujo $f$ y el flujo de s a t en sentido contrario.

![[Pasted image 20260109131530.png|550]]

> Aristas Forward -> Azul, Aristas Backward -> Rojo

> Las capacidades del gráfo residual $c_f$ se denominan **capacidad residual**.

## Camino Aumentador
Dado una red $N$ por la que circula un flujo $f$, llamamos **camino aumentador** a cualquier camino $P$ que en el grafo residual de $N$ que va de $s$ a $t$ y está formado por aristas forward y/o backward.

Para un camino aumentador $P$, el cuello de botella $b(P)$ es la capacidad mínima de las aristas de $P$.

> [!important] Aumentando el flujo
> Dado un camino aumentador $P$ por el cual transcurre un flujo $f$, si podemos aumentar el flujo a $f'$, entonces $f'$ es un flujo válido de $N$ 
> - El flujo del camino aumentador solo puede incrementarse según su cuello de botella.
> [[10-A-GEI-MaxFlow-h.pdf#page=26|Demostración de las propiedades de flujo (ley de Capacidad y Conservación)]]


## Teorema MaxFlow MinCut
Según el teorema MaxFlow MinCut, para cualquier red $N$, el máximo valor del flujo es igual a la capacidad mínima de los cortes $(S,T)$.

$$max_f\{|f|\}= min_{(S,T)}\{c(S,T)\}$$

> [[10-A-GEI-MaxFlow-h.pdf#page=32|Demostración]]

> Teniendo el flujo máximo podemos mirar el grafo residual para obtener el corte de capacidad mínima

## Algoritmo de Ford-Fulkerson
El algoritmo de Ford-Fulkerson computa el flujo máximo que puede pasar a través de una red, el algoritmo básicamente consiste en detectar caminos aumentadores del grafo residual de la red e ir aumentando el flujo de forma iterativa hasta que no hayan más caminos aumentadores.

- [[10-A-GEI-MaxFlow-h.pdf#page=34|Algoritmo en Pseudocódigo]]
- [[10-A-GEI-MaxFlow-h.pdf#page=35|Ejemplo Visual]]
- Su [[10-A-GEI-MaxFlow-h.pdf#page=43|Coste]] es pseudopolinómico $O(|f|(n+m)) = O(|f|m)$

## Algoritmo de Edmonds-Karp
Este algorimo al igual que el de Ford-Fulkerson calcula el flujo máximo de una red, sin embargo reduce el tiempo de computo escogiendo "buenos" caminos aumentadores aplicando BFS en el grafo residual $G_f$.

- [[11-A-GEI-MaxFlow-EK-h.pdf#page=25|Algoritmo en Pseudocódigo]]: Igual que FF pero aplica BFS para escoger el camino aumentador en $G_f$ de menor tamaño (en cuanto a nº de aristas).
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=26|Correcteza del Algoritmo]]
- Su [[11-A-GEI-MaxFlow-EK-h.pdf#page=33|Coste]] es polinómico $O(mn(n+m))$
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=34|Como obtener el corte de mínima capacidad]]

## Problemas de Ejemplo
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=3|Maximum Matching in Bipartite Graphs]]
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=11|Disjoint Path Problem]]
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=37|Problemas de Asignaciones Generalizados]]
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=41|Circulaciones con Demanda]]
- [[11-A-GEI-MaxFlow-EK-h.pdf#page=78|Problema de Flujo Máximo con Coste Mínimo]]

> Más en [[12-A-GEI-ExamplesMF-h.pdf]]

# Tema Extra - Demostraciones
Para demostrar la correcteza de un algoritmo o alguna de sus propiedades nos podemos ayudar de métodos de razonamientos lógicos.

Algunos de estos métodos son:

## Razonamiento Directo
Este tipo de demostraciones consiste en realizar cadenas de deducciones, de forma que de una afirmación $A$ deducimos otra $A_{i+1}$.
$$A_i\to A_2\to A_3\to \dots \to A_n$$
## Equivalencias
En este caso tenemos dos afirmaciones que se implican mútuamente.
$$A_1 \Longleftrightarrow A_2$$
## Contrarecíproco
En lugar de demostrar directamente la propiedad que nos interesa, demostramos una afirmación equivalente. Esto se base en que cada vez que sucede $A_1$ también sucede $A_2$, es lo mismo que decir que si no pasa $A_2$ nunca podra pasar $A_1$.
$$(A_1\Rightarrow A_2) \Longleftrightarrow (\neg{A_2}\Rightarrow\neg A_1) $$

## Reducción al Absurdo
La demostración por reducción al absurdo se base en tratar de demostrar lo contrario a lo que queremos demostrar y acabar con un resultado imposible o incoherente.

$$(\neg A \Rightarrow Absurdo)\Rightarrow A $$

> No confundir con contrarecíproco.

## Inducción
La demostración inductiva consiste en demostrar una secuencia infinita de afirmaciones en las que una depende de una (o más) afirmaciones anteriores. 

Poder demostrar una afirmación a partir de otra nos permite demostrar toda la secuencia.

Consiste en un *caso base*, *hipótesis inductiva* y *caso inductivo*.

## Cálculos
En casos concretos podemos realizar demostraciones realizando cálculos matemáticos. En la realidad estamos realizando equivalencias.
