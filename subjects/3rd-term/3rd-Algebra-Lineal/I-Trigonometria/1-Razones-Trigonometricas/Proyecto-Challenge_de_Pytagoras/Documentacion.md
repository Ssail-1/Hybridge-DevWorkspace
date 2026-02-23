
# 📘 **Documentación Matemática — Challenge de Pitágoras**

*Explicación didáctica y progresiva sobre las bases matemáticas utilizadas en el proyecto.*

---

## ✦ 1. Sistema de coordenadas en 2D

Antes de construir cualquier triángulo o rotarlo, es necesario entender **cómo está organizado el espacio donde se dibuja**.

En un sistema de coordenadas 2D:

* Cada punto se representa como:
  [
  (x, y)
  ]
* **x** indica la posición horizontal.
* **y** indica la posición vertical.

### 🖥️ ¿Qué pasa en Pygame?

Pygame utiliza un sistema donde:

* El punto **(0, 0)** está en la **esquina superior izquierda** de la ventana.
* A medida que **x aumenta**, el punto se mueve a la derecha.
* A medida que **y aumenta**, el punto se mueve hacia abajo (al revés que en el plano cartesiano común).

Ejemplo visual:

```
(0,0) -------------> x aumenta
  |
  |
  v
 y aumenta
```

Esto afecta las transformaciones y por eso, en el código, a veces se ajustan valores para que los puntos queden en coordenadas válidas dentro de la pantalla.

---

## ✦ 2. ¿Qué es un vector y qué diferencia tiene con un punto?

Aunque parecen iguales, **punto** y **vector** no significan lo mismo.

* Un **punto** es una posición en el espacio.
  Ejemplo: “la coordenada (4, 2)”.

* Un **vector** representa **dirección y magnitud**.
  Ejemplo: “5 unidades hacia la derecha”.

### 🟦 En este proyecto:

Se trabajan **vértices**, que son puntos, pero también se usan como vectores cuando se aplican transformaciones (como la rotación).

Ejemplo:

Si el triángulo tiene vértices:

* ( P_0 = (0, 0) )
* ( P_1 = (a, 0) )
* ( P_2 = (0, b) )

Esos puntos pueden verse también como vectores desde el origen:

[
\vec{P_1} = (a, 0), \quad \vec{P_2} = (0, b)
]

![Vectores desde el origen](material_documentacion/Vectores_desde_origen.png "Vectores desde el origen")

Esta forma vectorial es útil para aplicar matrices de rotación.

---

## ✦ 3. Longitudes, norma y el Teorema de Pitágoras

Para obtener el cateto que falta en un triángulo rectángulo se usa el Teorema de Pitágoras:

[
H^2 = a^2 + b^2
]

Si se conoce `H` y se conoce `a`, entonces:

[
b = \sqrt{H^2 - a^2}
]

Esto es exactamente lo que hace el programa.

### ¿Por qué funciona esta fórmula?

Porque en un triángulo rectángulo, la hipotenusa es la **distancia** entre dos puntos finales del triángulo.

En términos de vectores:

[
|\vec{v}| = \sqrt{x^2 + y^2}
]

![Vector Normal](material_documentacion/VectorNormal.png "Vector normal")

La norma del vector es la “longitud” del cateto.

---

## ✦ 4. Matrices de transformación

Una matriz es como una función que transforma un vector.

En dos dimensiones, las matrices más comunes son:

* Rotación
* Escalado
* Reflexión
* Proyección

En este proyecto se usa principalmente:

✔ **Rotación**
✔ **Traslación**

---

## ✦ 5. ¿Qué es una rotación en el plano?

Cuando un triángulo se coloca en pantalla, se quiere que aparezca con una orientación aleatoria.
Para lograrlo, se rota cada uno de sus vértices un ángulo (\theta).

La fórmula que gobierna esta rotación es:

[
R(\theta) =
\begin{pmatrix}
\cos\theta & -\sin\theta \
\sin\theta & \cos\theta
\end{pmatrix}
]

![Formula de Rotacion usada](material_documentacion/FormulaRotacion.png "Formula de rotacion usada")

Esta matriz se aplica a cada vértice ((x, y)), generando un nuevo punto:

[
\begin{pmatrix}
x' \
y'
\end{pmatrix}
=============

\begin{pmatrix}
x\cos\theta - y\sin\theta \
x\sin\theta + y\cos\theta
\end{pmatrix}
]

![Matriz aplicada a coordenada](material_documentacion/MatrizAplicadaACordenada.png "Matriz aplicada a coordenada")
### Explicación intuitiva:

* El coseno y el seno actúan como los responsables de “girar” el vector.
* Cada vértice se transforma de acuerdo con esa rotación.
* El triángulo entero rota porque todos sus puntos lo hacen.

No es necesario visualizarlo de forma compleja:
**si un punto se rota, todo lo que está “conectado” a él también rota**.

---

## ✦ 6. ¿Por qué se traslada el triángulo después?

Tras rotar los puntos, algunos valores pueden quedar negativos:

Por ejemplo:

[
x' = -13.2,\quad y' = 5.7
]

![Ejemplo coordenadas negativas](material_documentacion/EjemploXyYnegativas.png "Ejemplo coordenadas negativas")

Pero Pygame **no puede dibujar en coordenadas negativas**.

Para asegurarse de que todos los puntos estén dentro de una superficie visible:

1. Se obtiene el mínimo valor de x y de y.
2. Se calcula cuánto hay que “mover” el triángulo hacia la derecha y hacia abajo.
3. Se suma ese desplazamiento a todos los puntos.

Esto se llama **traslación**, y es otra transformación geométrica:

[
(x', y') \quad \rightarrow \quad (x' + dx,, y' + dy)
]

![Traslacion Valida](material_documentacion/TraslacionValida.png "Traslación valida")

Así es como los triángulos nunca quedan fuera de su superficie antes de dibujarse.

---

## ✦ 7. Escalado: convertir unidades matemáticas en píxeles

Los catetos `a` y `b` son valores matemáticos;
si se dibujaran sin escala, serían extremadamente pequeños en pantalla.

Por eso se aplica:

```python
ESCALA_PIXELES = 2.5
a_px = a * ESCALA_PIXELES
b_px = b * ESCALA_PIXELES
```

Esto hace los triángulos más visibles, pero sin alterar sus proporciones.

---

## ✦ 8. Colisión entre triángulos (visión por máscara)

Para evitar que se encimen, cada triángulo genera una **máscara de colisión**:

```python
mask = pygame.mask.from_surface(surf)
```

Una máscara es una versión en blanco y negro de la superficie, donde los píxeles “pintados” indican dónde existe el triángulo.

Para verificar si dos triángulos chocan:

```python
mask_new.overlap(mask_old, offset)
```

Si devuelve un valor distinto de `None`, significa que hay un punto donde ambos triángulos se cruzan → colisión.

Esto evita encimamientos con precisión de un píxel.

---

## ✦ 9. ¿Cuándo se declara “Game Over”?

El juego intenta colocar un triángulo nuevo hasta un máximo de intentos:

* Si encuentra un lugar donde no colisiona → éxito.
* Si todos los intentos fallan → **no queda espacio en pantalla** → el jugador pierde.

Esto simula el “campo llenándose” de triángulos, lo que también tiene un bonito trasfondo geométrico:
**estás llenando el plano con figuras que no pueden superponerse**.

---

## ✦ 10. Conclusión Matemática

Este proyecto, aunque simple en apariencia, usa conceptos profundos:

* Coordenadas y vectores
* Normas y distancias
* Rotaciones mediante matrices
* Traslaciones
* Escalado
* Colisión por máscara
* Ubicación aleatoria en un plano

Es una excelente introducción a:

✔ Álgebra Lineal aplicada  
✔ Geometría computacional  
✔ Representación gráfica en 2D  
✔ Pensamiento espacial en programación

---
