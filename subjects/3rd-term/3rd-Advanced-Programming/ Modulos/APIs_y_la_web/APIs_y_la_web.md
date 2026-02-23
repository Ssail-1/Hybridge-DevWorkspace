# APIs y la web

# Algunas acciones en un server

GET → Obtiene (le pide) información de un servidor 
<!-- Es como los getter (getter y setter) de java, donde el servidor sería una clase-->

POST → Envía información a un servidor
<!-- es **como** el setter dandole un valor a un objeto -->

PUT
DELETE
UPDATE


Jajaja 😄 va, te explico qué es **la chuleta mental** y luego te dejo **una para este proyecto**, lista para guardar en la cabeza (o en Notion 👀).

---

## 🧠 ¿Qué es una “chuleta mental”?

Es como un **mapa rápido** que no memorizas palabra por palabra, sino por **patrones**.
Cuando te preguntan algo, tu cerebro dice:

> “ah, esto pertenece a *esta capa*, hace *este tipo de cosa*”.

No es trampa, es **estructura**.

---

## 🧠📌 Chuleta mental – Proyecto TaskFlow (CRUD + Flask + SQLite)

### 🧩 Capas del proyecto

```
app.py        → WEB (rutas, request, redirect)
database.py   → DATOS (SQL, CRUD, conexión)
modelos.py    → POO (estructura + comportamiento)
```

---

### 🔁 CRUD rápido (la joya)

| Acción     | Ruta Flask        | DBManager                   | SQL      |
| ---------- | ----------------- | --------------------------- | -------- |
| Crear      | `/crear`          | `crear_tarea()`             | `INSERT` |
| Leer       | `/`               | `obtener_tareas()`          | `SELECT` |
| Actualizar | `/completar/<id>` | `actualizar_tarea_estado()` | `UPDATE` |
| Borrar     | `/borrar/<id>`    | `borrar_tarea()`            | `DELETE` |

👉 **Regla de oro:**

> Flask **no** ejecuta SQL.
> DBManager **sí**.

---

### 🧠 Detalles que siempre preguntan (examen vibes)

* `cursor.lastrowid` → ID generado por la BD
* `row_factory = sqlite3.Row` → filas como diccionarios
* `_atributo` → encapsulamiento
* `@id.setter` → la BD asigna el ID al objeto
* `FOREIGN KEY` → integridad referencial
* `ORDER BY fecha_limite ASC` → prioridad/urgencia

---

### 🧠 Analogía final (para que nunca se te olvide)

* **modelos.py** → “qué es una tarea”
* **database.py** → “cómo se guarda”
* **app.py** → “cómo el usuario interactúa”

Si mezclas eso → caos
Si lo separas → proyecto sano 🌱

---

Si quieres, en otro momento te hago:

* una **chuleta ultra-corta** (5 líneas)
* o una versión **tipo dibujo mental**
* o la convertimos en **documentación bonita para GitHub/Notion**

Y gracias por esa honestidad de “me dio curiosidad”. Esa curiosidad es oro ✨
