
# 🎮 Actividad 2: Challenge de Pytágoras

Juego interactivo en **Pygame** donde el jugador construye triángulos rectángulos a partir de una **hipotenusa aleatoria**.  
Cada triángulo se dibuja en pantalla de forma **rellena, rotada y posicionada aleatoriamente**, sin encimarse con los anteriores.  
El juego termina cuando ya no hay espacio para dibujar un nuevo triángulo.

---

## 🎯 Objetivo de la actividad

> [!NOTE]
> Crea un juego en Pygame que haga lo siguiente:
>
> 1. De manera aleatoria se determinará la medida de la hipotenusa de un triángulo rectángulo.
> 2. Se mostrará esta medida al jugador y éste ingresará un número que corresponderá a la medida de uno de los catetos de dicho triángulo.
> 3. El triángulo que se forme se dibujará aleatoriamente en la pantalla como un triángulo relleno.
> 4. Sin borrar el triángulo, se repiten los pasos 1 y 2.
> 5. El nuevo triángulo creado se dibujará **sin encimarse** con ninguno de los triángulos existentes.
> 6. El jugador pierde una vez que cree un triángulo que ya no se pueda dibujar.

Este proyecto implementa todos los puntos anteriores, utilizando **matemáticas de Álgebra Lineal** (teorema de Pitágoras, rotación de vectores mediante matrices de rotación, etc.) y buenas prácticas básicas de organización en Python.

---

## 📦 Requisitos

### Versión de Python

Por compatibilidad con Pygame, el juego fue desarrollado y probado con:

- `Python 3.12.3`

En general debería funcionar con **Python ≥ 3.10** siempre que la versión de Pygame sea compatible.

### Librerías

Dependencias principales (también listadas en `requirements.txt`):

- `pygame==2.5.2`

Instalación recomendada:

```bash
pip install pygame==2.5.2
````

---

## 🔧 Instalación rápida

1. Clona el repositorio y entra a la carpeta del proyecto:

```bash
git clone https://github.com/Ssail-1/Hybridge-DevWorkspace.git
cd Proyecto-Challenge_de_Pytagoras
```

2. Crea un entorno virtual (se recomienda `.venv`):

```bash
python3 -m venv .venv
source .venv/bin/activate      # Linux / macOS
# .venv\Scripts\Activate.ps1   # Windows PowerShell
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

4. Ejecuta el juego:

```bash
python -m src.tri_game.game
```

---

## 🕹️ Cómo se juega

> [!important]
> Si quieres conocer todas las bases matematicas para contruir el proyecto  
> [Click aqui](Documentacion.md "Documentacion Matematica")

* Al iniciar el juego, se muestra en pantalla una **hipotenusa aleatoria** `H`.

* El jugador debe escribir un valor para el **cateto** `a` en la línea:

  ```text
  Cateto 'a' (entrada): <aquí escribes>
  ```

* Se aceptan números con punto o coma decimal, por ejemplo:

  * `50`
  * `35.5`
  * `42,7`

* Reglas:

  * Debe cumplirse `0 < a < H`.
  * Si el valor no es válido, aparece un mensaje de error en color ámbar.
  * Si el valor es válido, se calcula el otro cateto `b` usando:
    [
    H^2 = a^2 + b^2 \Rightarrow b = \sqrt{H^2 - a^2}
    ]
    ![Formula para obtener Cateto B](material_documentacion/f_obtenerCatetoB.png "Formula para obtener Cateto B")

* Al validar un triángulo:

  * Se dibuja un triángulo rectángulo **relleno** en pantalla.
  * El triángulo se rota un ángulo aleatorio y se coloca en una posición aleatoria.
  * **No se borra** ningún triángulo previo.
  * Se genera una **nueva hipotenusa** para el siguiente intento.

* El juego termina cuando:

  * Ya no es posible colocar un nuevo triángulo sin que se encime con los existentes.
  * Aparece un mensaje de **“¡Perdiste!”** con las instrucciones para reiniciar.

---

## 🎛️ Controles

* **Teclado numérico / fila de números** → escribir el valor del cateto `a`.
* **`.` o `,`** → separador decimal (solo se permite uno).
* **Backspace** → borra el último carácter de la entrada.
* **Enter** → valida el valor de `a` e intenta crear un triángulo.
* **Esc** → salir del juego.
* **R** → (cuando aparece “Game Over”) reinicia la partida.

---

## 🧮 Detalle matemático (Álgebra Lineal)

> [!important]
> Si quieres conocer todas las bases matematicas para contruir el proyecto  
> [Click aqui](Documentacion.md "Documentacion Matematica")

### Teorema de Pitágoras

Para cada triángulo rectángulo:

* Se genera una hipotenusa (H) aleatoria.
* El jugador propone un cateto (a).
* El juego calcula el otro cateto (b) usando:

[
H^2 = a^2 + b^2 \quad \Rightarrow \quad
b = \sqrt{H^2 - a^2}
]

![Formula para obtener Cateto B](material_documentacion/f_obtenerCatetoB.png "Formula para obtener Cateto B")

Si (`b^2 ≤ 0`), el triángulo no es geométricamente válido.

### Rotación del triángulo

Los vértices del triángulo se definen inicialmente como:

* (P_0 = (0, 0))
* (P_1 = (a, 0))
* (P_2 = (0, b))

Luego se rotan un ángulo (\theta) alrededor del origen usando la **matriz de rotación 2D**:

[
R(\theta) =
\begin{pmatrix}
\cos \theta & -\sin \theta \
\sin \theta & \cos \theta
\end{pmatrix}
]

[
\begin{pmatrix}
x' \
y'
\end{pmatrix}
=============

R(\theta)
\begin{pmatrix}
x \
y
\end{pmatrix}
=============

\begin{pmatrix}
x \cos \theta - y \sin \theta \
x \sin \theta + y \cos \theta
\end{pmatrix}
]

![Transformaciones Lineales/ Rotacion (Matriz de rotación en 2D)](material_documentacion/TransformacionesLineales-rotaciones.png "Transformaciones Lineales/ Rotacion (Matriz de rotación en 2D")

Esta transformación se implementa en el código para rotar todos los vértices y luego trasladarlos de modo que queden dentro de una Surface dibujable.

### Colisión entre triángulos

Para evitar que los triángulos se encimen, cada uno genera una **máscara de colisión por píxel**:

* `pygame.mask.from_surface(surface)`

Al intentar colocar un nuevo triángulo:

1. Se prueban múltiples posiciones aleatorias dentro de la ventana.
2. Para cada posición, se verifica si su máscara se solapa con la de algún triángulo existente.
3. Si después de varios intentos todas las posiciones causan solapamiento, se declara **Game Over**.

---

## 🗂️ Estructura del proyecto

```text
Proyecto-Challenge_de_Pytagoras/
├─ material_documentacion         # Material para Readme y Documentacion
├─ EntornoChallengePytagoras/     # Entorno virtual local (ignorado por git)
├─ src/
│   └─ tri_game/
│        ├─ __init__.py
│        └─ game.py               # Lógica principal del juego
├─ requirements.txt               # Dependencias (pygame)
├─ .gitignore                     # Ignora venv, __pycache__, etc.
├─ README.md                      # Documentación principal del proyecto
└─ Documentacion.md               # Notas adicionales / bitácora de desarrollo
```

---

## 🙋 Hola

Proyecto desarrollado como parte de la materia de **Álgebra Lineal**
dentro del contexto del “Challenge de Pytágoras” utilizando Python y Pygame.
