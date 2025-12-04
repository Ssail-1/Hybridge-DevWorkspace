
import pygame      # Motor de videojuegos 2D
import sys         # Para salir limpiamente del programa
import random      # Para generar hipotenusas y ángulos aleatorios
import math        # Para cálculos con sqrt, cos, sin, etc.

"""
Visita el repo para conocer el proyecto completo!!!
https://github.com/Ssail-1/Hybridge-DevWorkspace.git
"""

# ----------------- Utilidades matemáticas -----------------

def generar_hipotenusa():
    """
    Genera una hipotenusa aleatoria dentro de un rango razonable.
    Usamos enteros para que las cuentas sean más amigables.
    """
    H_MIN = 50
    H_MAX = 140
    return float(random.randint(H_MIN, H_MAX))


def rotar_punto(px, py, ang_rad):
    """
    Rota un punto (px, py) alrededor del origen (0, 0) un ángulo ang_rad (en radianes).
    Devuelve las nuevas coordenadas (x', y').
    """
    cos_a = math.cos(ang_rad)
    sin_a = math.sin(ang_rad)
    x_nuevo = px * cos_a - py * sin_a
    y_nuevo = px * sin_a + py * cos_a
    return x_nuevo, y_nuevo


def color_aleatorio_vivo():
    """
    Devuelve un color al azar, intentando evitar colores muy oscuros o muy claros.
    """
    r = random.randint(40, 230)
    g = random.randint(40, 230)
    b = random.randint(40, 230)
    return (r, g, b)


def crear_superficie_triangulo(cateto_a, cateto_b, escala):
    """
    Crea una Surface de pygame que contiene un triángulo rectángulo relleno.

    - cateto_a, cateto_b: longitudes de los catetos (en unidades "matemáticas").
    - escala: factor para convertir esas unidades a píxeles.

    Pasos:
    1. Convertir catetos a píxeles.
    2. Definir un triángulo rectángulo con vértice recto en (0, 0).
    3. Rotar el triángulo un ángulo aleatorio.
    4. Trasladar el triángulo para que todas sus coordenadas sean positivas.
    5. Dibujar el triángulo sobre una Surface transparente.
    6. Devolver la Surface.
    7. Devolvemos la mask.
    """
    # 1. Convertir a píxeles
    a_px = cateto_a * escala
    b_px = cateto_b * escala
    # 2. Triángulo base (rectángulo) con ángulo recto en el origen
    #    P0 = (0, 0), P1 = (a_px, 0), P2 = (0, b_px)
    p0 = (0.0, 0.0)
    p1 = (a_px, 0.0)
    p2 = (0.0, b_px)
    
    # 3. Elegir un ángulo aleatorio para rotar (en grados → radianes)
    ang_grados = random.uniform(0, 360)
    ang_rad = math.radians(ang_grados)

    r0 = rotar_punto(*p0, ang_rad)
    r1 = rotar_punto(*p1, ang_rad)
    r2 = rotar_punto(*p2, ang_rad)

    # 4. Calcular bounding box del triángulo rotado
    xs = [r0[0], r1[0], r2[0]]
    ys = [r0[1], r1[1], r2[1]]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    # Para que todo quede en coordenadas positivas, trasladamos
    # el triángulo de modo que el punto mínimo quede cerca de (0, 0).
    shift_x = -min_x + 1 # +1 de margen
    shift_y = -min_y + 1

    p0_final = (r0[0] + shift_x, r0[1] + shift_y)
    p1_final = (r1[0] + shift_x, r1[1] + shift_y)
    p2_final = (r2[0] + shift_x, r2[1] + shift_y)

    # Nuevo bounding box en píxeles para la Surface
    ancho = int(math.ceil(max_x - min_x)) + 2
    alto  = int(math.ceil(max_y - min_y)) + 2
    
    if ancho <= 0:
        ancho = 2
    if alto <= 0:
        alto = 2

    # 5. Crear Surface con canal alfa (transparente)
    surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)

    # Color aleatorio para el triángulo
    color = color_aleatorio_vivo()

    # Dibujar el triángulo relleno
    pygame.draw.polygon(surf, color, [p0_final, p1_final, p2_final])

    # Máscara de colisión pixel-perfect
    mask = pygame.mask.from_surface(surf)

    return surf, mask


def puede_colocar(mask_nueva, x_nueva, y_nueva, triangulos):
    """
    Comprueba si la máscara nueva se solapa con alguna ya existente.
    """
    for tri in triangulos:
        # Offset: posición del triángulo viejo relativa a la nueva
        offset = (int(tri["x"] - x_nueva), int(tri["y"] - y_nueva))
        if mask_nueva.overlap(tri["mask"], offset) is not None:
            return False
    return True


# ----------------- Juego principal -----------------

def main():
    pygame.init()

    # Tamaño de la ventana
    ANCHO, ALTO = 900, 650
    screen = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Challenge de Pytagoras — Fase Final")

    # Reloj para controlar FPS
    clock = pygame.time.Clock()

    # Colores
    COLOR_FONDO = (18, 18, 26)
    COLOR_TEXTO = (235, 235, 235)
    COLOR_ALERTA = (255, 210, 120)
    COLOR_OK = (150, 255, 150)
    COLOR_GAME_OVER = (255, 120, 120)

    # Fuentes (son genericas)
    fuente = pygame.font.Font(pygame.font.get_default_font(), 24)
    fuente_titulo = pygame.font.Font(pygame.font.get_default_font(), 30)

    # Escala para convertir unidades "H, a, b" → píxeles
    ESCALA_PIXELES = 2.5      # Se puede modificar para que sean mas grandes o mas chicos
    TRI_Y_MIN = 280           # margen para dejar libre el texto
    MAX_INTENTOS = 200        # intentos para buscar posición sin solaparse

    # -----------------------------
    # Estado del juego
    # -----------------------------
    hipotenusa = generar_hipotenusa()
    entrada_cateto = ""
    mensaje = "Ingresa un valor para el cateto 'a' y presiona ENTER."
    
    cateto_a = None
    cateto_b = None

    # Lista donde guardaremos los triángulos ya creados.
    # Cada elemento será un diccionario con:
    # { "surf": Surface del triángulo, "x": pos_x, "y": pos_y }
    triangulos = []  # cada tri: {"surf", "mask", "x", "y"}

    juego_terminado = False

    while True:
        # 1. Manejo de eventos
        for event in pygame.event.get():
            
            # Cerrar ventana
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # Eventos de teclado
            if event.type == pygame.KEYDOWN:
                
                # Si el juego terminó
                if juego_terminado:
                    
                    # R para reiniciar el juego
                    if event.key == pygame.K_r:
                        # Reiniciar estado del juego
                        hipotenusa = generar_hipotenusa()
                        entrada_cateto = ""
                        mensaje = "Juego reiniciado. Ingresa un nuevo 'a'."
                        cateto_a = None
                        cateto_b = None
                        triangulos.clear()
                        juego_terminado = False
                        
                    # ESC → salir
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                        
                    # Ignoramos otras teclas mientras está el game over
                    continue

                # JUEGO ACTIVO
                
                # ESC → salir
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                # BACKSPACE → borrar último carácter
                elif event.key == pygame.K_BACKSPACE:
                    entrada_cateto = entrada_cateto[:-1]

                # ENTER → procesar la entrada
                elif event.key == pygame.K_RETURN:
                    texto = entrada_cateto.strip()
                    
                    if texto == "": # Si esta vaio a
                        mensaje = "Por favor, escribe un número para el cateto 'a'."
                        cateto_a = None
                        cateto_b = None
                    else:
                        try:
                            # Reemplazar coma por punto si el jugador la usó
                            texto = texto.replace(",", ".")
                            valor_a = float(texto)

                            if valor_a <= 0:
                                mensaje = "El cateto 'a' debe ser un número positivo."
                                cateto_a = None
                                cateto_b = None
                            elif valor_a >= hipotenusa:
                                mensaje = "Por geometría, debe cumplirse: 0 < a < H."
                                cateto_a = None
                                cateto_b = None
                            else:
                                # Cálculo del otro cateto
                                b_cuadrado = hipotenusa**2 - valor_a**2

                                if b_cuadrado <= 0:
                                    mensaje = "Los valores no generan un triángulo rectángulo válido."
                                    cateto_a = None
                                    cateto_b = None
                                else:
                                    valor_b = math.sqrt(b_cuadrado)

                                    cateto_a = valor_a
                                    cateto_b = valor_b

                                    # Creamos triángulo (Surface + mask)
                                    tri_surf, tri_mask = crear_superficie_triangulo(
                                        cateto_a, cateto_b, ESCALA_PIXELES
                                    )
                                    tri_ancho, tri_alto = tri_surf.get_size()

                                    # Intentar encontrar posición sin solaparse
                                    # TRI_Y_MIN es la altura para no solaparse con el texto
                                    colocado = False
                                    for _ in range(MAX_INTENTOS):
                                        max_x = max(0, ANCHO - tri_ancho)
                                        max_y = max(TRI_Y_MIN, ALTO - tri_alto)

                                        # Evitar problemas si el triángulo es más grande que la pantalla en alguna dimensión
                                        pos_x = random.randint(0, max_x if max_x > 0 else 0)
                                        pos_y = random.randint(
                                            TRI_Y_MIN,
                                            max_y if max_y > TRI_Y_MIN else TRI_Y_MIN
                                        )

                                        if puede_colocar(tri_mask, pos_x, pos_y, triangulos):
                                            # Guardar el triángulo en la lista
                                            triangulos.append({
                                                "surf": tri_surf,
                                                "mask": tri_mask,
                                                "x": pos_x,
                                                "y": pos_y,
                                            })
                                            colocado = True
                                            break

                                    if colocado:
                                        mensaje = (
                                            "¡Triángulo creado sin encimarse! "
                                            "Se generó una nueva hipotenusa. Ingresa otro 'a'."
                                        )
                                        hipotenusa = generar_hipotenusa()
                                        entrada_cateto = ""
                                    else:
                                        mensaje = (
                                            "No hay espacio para un nuevo triángulo sin encimar. "
                                            "¡Perdiste! (R para reiniciar, ESC para salir)."
                                        )
                                        juego_terminado = True

                        except ValueError:
                            mensaje = "Entrada inválida. Usa sólo números (ej. 35 o 35.5)."
                            cateto_a = None
                            cateto_b = None

                else:
                    # Entrada normal de caracteres para formar el número
                    caracter = event.unicode
                    # Aceptamos dígitos, punto y coma
                    if caracter.isdigit() or caracter in (".", ","):
                        # Evitar más de un separador decimal
                        if caracter in (".", ",") and ("." in entrada_cateto or "," in entrada_cateto):
                            # Ya hay un separador, ignoramos este.
                            pass
                        else:
                            # Agregamos el carácter a la entrada actual
                            entrada_cateto += caracter

        # ----------------- Dibujado -----------------
        # Dibujado en pantalla
        screen.fill(COLOR_FONDO)
        
        # Título
        titulo_surface = fuente_titulo.render(
            "Challenge de Pytagoras — Fase Final", True, COLOR_TEXTO
        )
        screen.blit(titulo_surface, (20, 15))

        # Hipotenusa actual
        texto_H = fuente.render(f"Hipotenusa (H): {hipotenusa:.2f}", True, COLOR_TEXTO)
        screen.blit(texto_H, (20, 70))

        # Entrada actual
        texto_entrada = fuente.render(
            f"Cateto 'a' (entrada): {entrada_cateto}", True, COLOR_TEXTO
        )
        screen.blit(texto_entrada, (20, 110))
        
        # Mensaje
        color_mensaje = COLOR_ALERTA
        
        if juego_terminado:
            color_mensaje = COLOR_GAME_OVER
        elif cateto_a is not None and cateto_b is not None:
            color_mensaje = COLOR_OK

        mensaje_surface = fuente.render(mensaje, True, color_mensaje)
        screen.blit(mensaje_surface, (20, 160))

        # Mostrar detalles de ultimo triangulo valido
        if cateto_a is not None and cateto_b is not None:
            detalles_a = fuente.render(f"a = {cateto_a:.3f}", True, COLOR_TEXTO)
            detalles_b = fuente.render(
                f"b = sqrt(H^2 - a^2) = {cateto_b:.3f}", True, COLOR_TEXTO
            )
            screen.blit(detalles_a, (20, 210))
            screen.blit(detalles_b, (20, 240))

        for tri in triangulos:
            screen.blit(tri["surf"], (tri["x"], tri["y"]))

        if juego_terminado:
            # Sobreponemos un overlay
            overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
            # Overlay negro con transparencia 160
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))
            texto_go = fuente_titulo.render("¡Perdiste!", True, COLOR_GAME_OVER)
            texto_info = fuente.render(
                "No se pudo colocar un nuevo triángulo sin encimar.",
                True, COLOR_TEXTO
            )
            texto_tip = fuente.render("Pulsa R para reiniciar o ESC para salir.", True, COLOR_TEXTO)
            screen.blit(texto_go, ((ANCHO - texto_go.get_width()) // 2, 260))
            screen.blit(texto_info, ((ANCHO - texto_info.get_width()) // 2, 310))
            screen.blit(texto_tip, ((ANCHO - texto_tip.get_width()) // 2, 340))

        # Actualizar pantalla
        pygame.display.flip()
        
        # Limitar FPS
        clock.tick(60)

# ---------------------------------------------------------------
# Punto de entrada
# ---------------------------------------------------------------
if __name__ == "__main__":
    main()
