import numpy as np
import time

def generar_matriz_aleatoria_numpy(N):
    return np.random.randint(1, 10, size=(N, N))

m_1000 = generar_matriz_aleatoria_numpy(1000)

start = time.time()
np.dot(m_1000, m_1000)
# o bien, m_1000 @ m_1000
end = time.time()
tiempo = end - start
print(f"Multiplicar dos matrices de 1000x1000 con Numpy tardó {tiempo} seg.")