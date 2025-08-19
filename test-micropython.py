from machine import Pin
import neopixel
import time

# --- Configuración inicial ---
LED_PIN = 14               # Pin de datos conectado a la matriz
LED_COUNT = 64             # 8x8 = 64 LEDs
MATRIX_WIDTH = 8           # Ancho de la matriz
MATRIX_HEIGHT = 8          # Alto de la matriz
BRIGHTNESS_PERCENT = 2   # Brillo al 10% (ajusta entre 1-100)

# Inicializar NeoPixel
np = neopixel.NeoPixel(Pin(LED_PIN), LED_COUNT)

# --- Colores con brillo bajo ---
def color(brightness_percent, r, g, b):
    """Convierte colores a bajo brillo"""
    return (
        int(r * brightness_percent / 100),
        int(g * brightness_percent / 100),
        int(b * brightness_percent / 100)
    )

COLORS = {
    "rojo": color(BRIGHTNESS_PERCENT, 255, 0, 0),
    "verde": color(BRIGHTNESS_PERCENT, 0, 255, 0),
    "azul": color(BRIGHTNESS_PERCENT, 0, 0, 255),
    "amarillo": color(BRIGHTNESS_PERCENT, 255, 255, 0),
    "morado": color(BRIGHTNESS_PERCENT, 80, 0, 80),
    "apagado": (0, 0, 0)
}

# --- Funciones principales ---
def clear():
    """Apaga todos los LEDs"""
    np.fill(COLORS["apagado"])
    np.write()

def fill(color_name):
    """Llena toda la matriz con un color"""
    np.fill(COLORS[color_name])
    np.write()

def color_wipe(color_name, delay=0.03):
    """Barrido de color LED por LED"""
    for i in range(LED_COUNT):
        np[i] = COLORS[color_name]
        np.write()
        time.sleep(delay)

def xy_to_index(x, y):
    """Convierte coordenadas (x,y) a índice lineal (para matrices en zigzag)"""
    if y % 2 == 0:  # Filas pares: izquierda -> derecha
        return y * MATRIX_WIDTH + x
    else:           # Filas impares: derecha -> izquierda
        return (y + 1) * MATRIX_WIDTH - x - 1

def moving_dot(color_name, delay=0.1):
    """Punto que se mueve por la matriz"""
    for y in range(MATRIX_HEIGHT):
        for x in range(MATRIX_WIDTH):
            clear()
            np[xy_to_index(x, y)] = COLORS[color_name]
            np.write()
            time.sleep(delay)

# --- Efectos personalizados ---
def rainbow_cycle(delay=0.05):
    """Efecto arcoíris suave"""
    for j in range(256):  # Ciclo de colores
        for i in range(LED_COUNT):
            # Cálculo del color del arcoíris con brillo bajo
            wheel_pos = (i * 256 // LED_COUNT + j) & 255
            if wheel_pos < 85:
                r, g, b = wheel_pos * 3, 0, 255 - wheel_pos * 3
            elif wheel_pos < 170:
                wheel_pos -= 85
                r, g, b = 0, wheel_pos * 3, 255 - wheel_pos * 3
            else:
                wheel_pos -= 170
                r, g, b = wheel_pos * 3, 255 - wheel_pos * 3, 0
            np[i] = color(BRIGHTNESS_PERCENT, r, g, b)
        np.write()
        time.sleep(delay)

# --- Programa principal ---
clear()
print(f"Matriz NeoPixel 8x8 lista (Brillo al {BRIGHTNESS_PERCENT}%)")

while True:
    # Secuencia de efectos (todos con brillo bajo)
    color_wipe("rojo")
    color_wipe("verde")
    color_wipe("azul")
    
    moving_dot("amarillo")
    fill("morado")
    time.sleep(1)
    
    rainbow_cycle()  # Efecto arcoíris suave
    clear()
