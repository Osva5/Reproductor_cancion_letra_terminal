import os
import re
import time
import sys
import pygame
import pyfiglet
import textwrap

# --- CONFIGURACIÓN ---
ARCHIVO_MP3 = "Junior_H_Intro.mp3"
ARCHIVO_LRC = "Junior_H_Intro.lrc"

FUENTE = "standard"
ANCHO_FIGLET = 200

# Cantidad máxima de caracteres por línea antes de dividir
MAX_CARACTERES = 18

VELOCIDAD_LINEA = 0.03
PAUSA_ENTRE_PARTES = 0.3

FIGLET = pyfiglet.Figlet(font=FUENTE, width=ANCHO_FIGLET)


def limpiar_pantalla_completa():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def limpiar_texto(texto):
    texto = texto.strip()
    texto = re.sub(r"[^\w\sáéíóúÁÉÍÓÚñÑ¿?¡!.,:;'\"()-]", "", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


def dividir_frase(texto):
    
    # Divide una frase larga en varias partes para que Figlet no la rompa.
    partes = textwrap.wrap(texto, width=MAX_CARACTERES)
    return partes


def animar_letras(texto):
    texto_limpio = limpiar_texto(texto)

    if not texto_limpio:
        return

    partes = dividir_frase(texto_limpio)

    limpiar_pantalla_completa()

    salida_total = "\n\n\n"  # margen arriba

    for parte in partes:
        arte = FIGLET.renderText(parte)
        lineas = arte.splitlines()

        # Animación estable: imprime línea por línea
        salida_bloque = ""
        for linea in lineas:
            salida_bloque += linea + "\n"
            sys.stdout.write("\033[H" + salida_total + salida_bloque)
            sys.stdout.flush()
            time.sleep(VELOCIDAD_LINEA)

        # cuando termina esa parte, la guardamos fija abajo
        salida_total += salida_bloque + "\n"

        time.sleep(PAUSA_ENTRE_PARTES)


def cargar_lrc(archivo):
    letras = []
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            for linea in f:
                tiempos = re.findall(r"\[(\d+):(\d+\.\d+)\]", linea)
                texto = re.sub(r"\[.*?\]", "", linea).strip()

                for mm, ss in tiempos:
                    t = int(mm) * 60 + float(ss)
                    letras.append((t, texto))
    except Exception as e:
        print(f"Error leyendo el archivo LRC: {e}")
        return []

    letras.sort(key=lambda x: x[0])
    return letras


def reproducir():
    if not os.path.exists(ARCHIVO_MP3):
        print("No se encontró el archivo MP3:", ARCHIVO_MP3)
        return

    if not os.path.exists(ARCHIVO_LRC):
        print("No se encontró el archivo LRC:", ARCHIVO_LRC)
        return

    letras = cargar_lrc(ARCHIVO_LRC)

    if not letras:
        print("No se encontraron letras válidas en el archivo LRC.")
        return

    try:
        pygame.mixer.init()
        pygame.mixer.music.load(ARCHIVO_MP3)
    except pygame.error as e:
        print("Error cargando audio:", e)
        return

    limpiar_pantalla_completa()
    print("Reproduciendo canción... (Ctrl + C para salir)")
    time.sleep(1)

    pygame.mixer.music.play()

    indice = 0
    ultima_letra = None

    try:
        while pygame.mixer.music.get_busy() and indice < len(letras):
            tiempo_actual = pygame.mixer.music.get_pos() / 1000

            if tiempo_actual < 0:
                tiempo_actual = 0

            tiempo_verso, texto = letras[indice]

            if tiempo_actual >= tiempo_verso:
                if texto.strip() and texto != ultima_letra:
                    animar_letras(texto)
                    ultima_letra = texto

                indice += 1

            time.sleep(0.003)

        limpiar_pantalla_completa()
        print("Canción terminada.")

    except KeyboardInterrupt:
        pygame.mixer.music.stop()
        limpiar_pantalla_completa()
        print("Reproducción detenida por el usuario.")


if __name__ == "__main__":
    if os.name == "nt":
        os.system("")
    reproducir()