import cv2
import numpy as np

image = cv2.imread('imagen.jpg')
original = cv2.imread('imagen.jpg')

# Estamos trabajando en BGR (OpenCV)
# v = (B, G, R)^T

A = np.array([
    [1.2, 0.0, 0.3],  # B' = 1.2B + 0.3R
    [0.0, 1.0, 0.0],  # G' = G
    [0.1, 0.0, 0.7]   # R' = 0.1B + 0.7R
], dtype=float)

c = np.array([[0.0], [0.0], [10.0]])  # pequeño brillo extra en rojo

alto, ancho, colores = image.shape

for m in range(alto):
    for n in range(ancho):
        b, g, r = image[m, n].astype(float)
        v = np.array([[b], [g], [r]])        # vector columna
        u = A @ v + c                        # transformación lineal
        u = np.clip(u, 0, 255)               # recorte a rango válido
        image[m, n] = (u[0, 0], u[1, 0], u[2, 0])

cv2.imshow('original', original)
cv2.imshow('filtro_frio', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
