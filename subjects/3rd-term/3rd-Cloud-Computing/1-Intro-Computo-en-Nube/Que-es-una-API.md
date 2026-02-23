
# 📘 **¿Qué es una API?**

*Cloud Computing — Documentación de Curso*

## 1️⃣ ¿Qué significa API?

**API** es la sigla de **Application Programming Interface**
o **Interfaz de Programación de Aplicaciones**.

## 2️⃣ API explicado de forma simple y clara

Una API es **una forma estandarizada de que dos sistemas hablen entre sí**.

Dos programas pueden estar hechos en lenguajes distintos, ejecutarse en plataformas diferentes y tener propósitos variados, pero aun así necesitan comunicarse.
La API es **el puente** que los conecta.

### 🌟 Metáfora del restaurante

Imagina que quieres pedir comida en un restaurante.
Tú no entras a la cocina, no tocas las ollas, no manipulas la estufa.

❗Solo interactúas con el menú y el mesero.
Esos son la API.

* El menú = *lo que puedes pedir* → (**endpoints**)
* El mesero = *quien lleva tu solicitud y trae la respuesta* → (**la API**)
* La cocina = *toda la lógica interna del sistema*, a la que **no tienes acceso**

Tú no sabes cómo cocina el chef.
Sólo sabes qué puedes pedir y qué te devuelve.

Tú solo interactúas con el menú y el mesero.
No ves cómo se cocinan las cosas, pero recibes lo que pediste.

Eso es una API:
👉 **Eso es una API:** un conjunto de reglas que te dice qué puedes pedirle a un sistema y qué tipo de respuesta recibirás.

---

## 3️⃣ ¿Por qué existen las APIs? (resumen)

Las APIs permiten:

* Que aplicaciones diferentes trabajen juntas.
* Que se use funcionalidad avanzada sin conocer el código interno.
* Crear arquitecturas modulares y escalables.
* Automatizar servicios (clave en la nube).
* Cualquier programador pueda usar funciones avanzadas sin reescribir todo desde cero.

---

## 4️⃣ Ejemplos reales (muy resumido)

- **Google Maps API** → Apps que muestran mapas sin generarlos ellas mismas.
- **APIs de pago** (PayPal, Stripe) → Cobran sin manejar tarjetas directamente.
- **ChatGPT API** → Tu navegador envía solicitudes y recibe respuestas.
  - Tu navegador le envía solicitudes a la API de ChatGPT.
La API recibe tu mensaje → lo procesa → devuelve la respuesta

---

## 5️⃣ Importancia de las API en AWS (Cloud Computing)

Amazon creció porque:

* Diseñó **APIs consistentes y bien documentadas**
* Cada servicio de la nube (EC2, S3, Lambda, RDS…) puede operarse mediante APIs
* Esto permitió automatización, escalabilidad y desarrollo rápido
* Cualquier desarrollador puede controlar infraestructura “como LEGO”

---
