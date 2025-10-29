''' INSTRUCCIONES
Crea un juego en Pygame que haga lo siguiente:

- De manera aleatoria se determinará la medida de la hipotenusa de un triángulo rectángulo.
- Se mostrará esta medida al jugador y éste ingresará un número que corresponderá a la medida de uno de los catetos de dicho triángulo.
- El triángulo que se forme se dibujará aleatoriamente en la pantalla como un triángulo relleno.
- Sin borrar el triángulo, se repiten los pasos 1 y 2.
- El nuevo triángulo creado se dibujará sin encimarse con ninguno de los triángulos existentes.
- El jugador pierde una vez que cree un triángulo que ya no se pueda dibujar.
hybridge://assigment?assigment_id=318ed8f0-80f0-46d0-9349-692ff5f892e4
'''

import pygame
import random
import math
import sys

# ---------------------------
# Configuración general
# ---------------------------
ANCHO, ALTO = 1100, 720
FPS = 60
FUENTE_NOMBRE = "freesansbold.ttf"

# Rango de hipotenusas en "unidades de juego" (no pixeles)
H_MIN, H_MAX = 70, 140
# Conversión unidades→pixeles para dibujar (constante global)
SCALE = 2.2  # p.ej., H=140 -> ~308 px de hipotenusa máx.

# Intentos de colocación para evitar encimarse
MAX_INTENTOS_COLOCAR = 220

# ---------------------------
# Utilidades geométricas
# ---------------------------

def rotar_punto(px, py, ang_rad):
    ca, sa = math.cos(ang_rad), math.sin(ang_rad)
    return (px * ca - py * sa, px * sa + py * ca)

def bbox_de_puntos(pts):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    return minx, miny, maxx, maxy

def crear_superficie_triangulo(a_px, b_px, ang_deg, color):
    """
    Crea una Surface con el triángulo rectángulo (0,0)-(a,0)-(0,b) rotado ang_deg,
    recortado a su bounding box y rellenado.
    Devuelve (surf, mask, ancho, alto) y los puntos ya trasladados a (>=0,>=0).
    """
    # Triángulo base con el ángulo recto en el origen
    p0 = (0.0, 0.0)
    p1 = (a_px, 0.0)
    p2 = (0.0, b_px)

    ang = math.radians(ang_deg)
    r0 = rotar_punto(*p0, ang)
    r1 = rotar_punto(*p1, ang)
    r2 = rotar_punto(*p2, ang)

    minx, miny, maxx, maxy = bbox_de_puntos([r0, r1, r2])
    # Trasladar para que el triángulo quede con coordenadas positivas
    shiftx, shifty = -minx, -miny
    pts = [(r0[0] + shiftx, r0[1] + shifty),
           (r1[0] + shiftx, r1[1] + shifty),
           (r2[0] + shiftx, r2[1] + shifty)]

    w = math.ceil(maxx - minx) + 2  # margen 1px
    h = math.ceil(maxy - miny) + 2

    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.polygon(surf, color, pts)
    mask = pygame.mask.from_surface(surf)
    return surf, mask, w, h

def colores_vivos():
    # Evitar colores demasiado oscuros/claros: mantener en rango intermedio-alto
    return (random.randint(40, 230), random.randint(40, 230), random.randint(40, 230))

# ---------------------------
# Textos / UI
# ---------------------------

def render_texto(fuente, texto, color=(240, 240, 240)):
    return fuente.render(texto, True, color)

def dibujar_ui(screen, fuente, hipotenusa_actual, entrada, ronda, puntaje, mensaje=""):
    padding = 12
    # Barra superior
    pygame.draw.rect(screen, (20, 20, 28), (0, 0, ANCHO, 86))

    t1 = render_texto(fuente, f"Hipotenusa H = {hipotenusa_actual:.2f}")
    t2 = render_texto(fuente, f"Ingresa un cateto (a) y presiona ENTER: {entrada}")
    t3 = render_texto(fuente, f"Ronda: {ronda}   Triángulos colocados: {puntaje}")
    screen.blit(t1, (padding, 10))
    screen.blit(t2, (padding, 38))
    screen.blit(t3, (padding, 62))

    if mensaje:
        m = render_texto(fuente, mensaje, (255, 220, 120))
        screen.blit(m, (ANCHO - m.get_width() - padding, 10))

# ---------------------------
# Lógica del juego
# ---------------------------

def nueva_hipotenusa():
    return float(random.randint(H_MIN, H_MAX))

def puede_colocar(mask_nueva, x_nuevo, y_nuevo, colocados):
    """
    Verifica solapamiento por píxel con máscaras ya colocadas.
    colocados: lista de dicts con keys: mask, x, y
    """
    for t in colocados:
        # Offset es pos del viejo relativa a la nueva
        offset = (int(t["x"] - x_nuevo), int(t["y"] - y_nuevo))
        if mask_nueva.overlap(t["mask"], offset) is not None:
            return False
    return True

def intentar_colocar(screen, a_px, b_px, colocados):
    # Intentos con rotación y posición aleatorias
    for _ in range(MAX_INTENTOS_COLOCAR):
        ang = random.uniform(0, 360)
        color = colores_vivos()
        surf, mask, w, h = crear_superficie_triangulo(a_px, b_px, ang, color)

        # Elegir una posición que quepa en pantalla
        if w > ANCHO or h > (ALTO - 90):  # margen para barra UI
            continue
        x = random.randint(0, ANCHO - w)
        y = random.randint(90, ALTO - h)  # evitar tapar barra UI

        if puede_colocar(mask, x, y, colocados):
            # Dibujar y registrar
            screen.blit(surf, (x, y))
            colocados.append({"mask": mask, "x": x, "y": y, "w": w, "h": h})
            return True
    return False

def main():
    pygame.init()
    screen = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Triángulos Rectángulos — No encimar (Álgebra Lineal)")
    clock = pygame.time.Clock()
    fuente = pygame.font.Font(FUENTE_NOMBRE, 22)

    # Fondo de dibujo
    screen.fill((14, 14, 18))

    # Estado del juego
    colocados = []  # guarda máscaras y posiciones
    ronda = 1
    puntaje = 0
    hipotenusa = nueva_hipotenusa()
    entrada = ""
    mensaje = "Evita encimar los triángulos."

    juego_terminado = False

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if not juego_terminado:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        entrada = entrada[:-1]
                    elif event.key == pygame.K_RETURN:
                        # Procesar entrada de cateto
                        if not entrada.strip():
                            mensaje = "Ingresa un número válido."
                        else:
                            try:
                                a = float(entrada.strip())
                                if a <= 0:
                                    mensaje = "El cateto debe ser positivo."
                                elif a >= hipotenusa:
                                    mensaje = "Debe cumplirse a < H."
                                else:
                                    # Calcular b
                                    b2 = hipotenusa**2 - a**2
                                    if b2 <= 0:
                                        mensaje = "Cateto inválido para esta H."
                                    else:
                                        b = math.sqrt(b2)

                                        # Convertir a pixeles
                                        a_px = a * SCALE
                                        b_px = b * SCALE

                                        exito = intentar_colocar(screen, a_px, b_px, colocados)
                                        if exito:
                                            puntaje += 1
                                            ronda += 1
                                            hipotenusa = nueva_hipotenusa()
                                            entrada = ""
                                            mensaje = "¡Bien! Nuevo H generado."
                                        else:
                                            juego_terminado = True
                                            mensaje = "No hay espacio: ¡perdiste!"
                            except ValueError:
                                mensaje = "Número inválido. Ej: 35.5"
                    else:
                        # Aceptar números, punto y coma
                        ch = event.unicode
                        if ch.isdigit() or ch in (".", ","):
                            if ch == ",":
                                ch = "."
                            # Evitar múltiples puntos
                            if ch == "." and "." in entrada:
                                pass
                            else:
                                entrada += ch
            else:
                # Juego terminado: permitir reiniciar con R o salir con ESC
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        screen.fill((14, 14, 18))
                        colocados.clear()
                        ronda = 1
                        puntaje = 0
                        hipotenusa = nueva_hipotenusa()
                        entrada = ""
                        mensaje = "Reiniciado. ¡Suerte!"
                        juego_terminado = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

        # Redibujar UI (los triángulos quedan)
        dibujar_ui(screen, fuente, hipotenusa, entrada, ronda, puntaje, mensaje)

        if juego_terminado:
            # Cartel de fin de juego
            overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 170))
            screen.blit(overlay, (0, 0))
            grande = pygame.font.Font(FUENTE_NOMBRE, 30)
            t_end = render_texto(grande, "¡Perdiste! No se pudo colocar el nuevo triángulo.")
            t_tip = render_texto(fuente, "Presiona R para reiniciar o ESC para salir.")
            screen.blit(t_end, ((ANCHO - t_end.get_width()) // 2, (ALTO // 2) - 20))
            screen.blit(t_tip, ((ANCHO - t_tip.get_width()) // 2, (ALTO // 2) + 20))

        pygame.display.flip()

if __name__ == "__main__":
    main()
