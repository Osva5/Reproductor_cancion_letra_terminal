# Letra_Cancion — reproductor de letra animada en la terminal

Programa en Python que **reproduce una canción (MP3)** y muestra su **letra
sincronizada** en la terminal, letra por letra, dibujada como texto grande en
estilo ASCII con `pyfiglet`.

## Contenido

| Archivo | Descripción |
|---|---|
| `Main.py` | Programa principal (todo el código está en este archivo). |
| `Junior_H_Intro.mp3` | Audio que se reproduce (~4 MB). |
| `Junior_H_Intro.lrc` | Letra en formato **LRC** con las marcas de tiempo (`[mm:ss.xx]texto`). |


## Requisitos

- Python 3.8 o superior.
- Dependencias:

```bash
pip install pygame pyfiglet
```

- Una terminal que soporte **códigos ANSI** (Windows 10/11, PowerShell, CMD o
  cualquier consola de Linux/macOS). El programa ejecuta `os.system("")` en Windows
  para habilitarlos.

## Cómo ejecutarlo

```bash
cd Letra_Cancion
python Main.py
```

- El MP3 y el LRC deben estar **en la misma carpeta** que `Main.py` y llamarse
  exactamente como las constantes del archivo.
- **`Ctrl + C`** detiene la reproducción y limpia la pantalla.

### Cambiar de canción

Edita las dos primeras constantes de `Main.py`:

```python
ARCHIVO_MP3 = "Junior_H_Intro.mp3"
ARCHIVO_LRC = "Junior_H_Intro.lrc"
```

Y coloca los archivos nuevos con esos nombres. Formato LRC (uno por línea):

```
[00:13.50]Te extrano...
[00:16.50]Pero no podemos continuar si sigues asi...
```

### Parámetros configurables

| Constante | Valor | Qué controla |
|---|---|---|
| `FUENTE` | `"standard"` | Fuente de `pyfiglet` (hay decenas: `slant`, `big`, `doom`, …). |
| `ANCHO_FIGLET` | `200` | Ancho máximo del arte ASCII generado. |
| `MAX_CARACTERES` | `18` | Caracteres por línea antes de dividir la frase (`textwrap.wrap`). |
| `VELOCIDAD_LINEA` | `0.03` s | Velocidad con que aparece cada línea del texto grande. |
| `PAUSA_ENTRE_PARTES` | `0.3` s | Pausa entre bloques cuando una frase se parte en varias. |

## Cómo funciona

1. **`cargar_lrc()`** lee el archivo `.lrc`, extrae los tiempos con la expresión
   regular `\[(\d+):(\d+\.\d+)\]`, quita los corchetes del texto y guarda tuplas
   `(tiempo_segundos, texto)`, ordenadas por tiempo.
2. **`pygame.mixer`** carga y reproduce el MP3 (`play()`).
3. Un bucle principal consulta `pygame.mixer.music.get_pos()` cada ~3 ms y, cuando el
   tiempo alcanza el de la siguiente línea, llama a `animar_letras()`.
4. **`animar_letras()`** limpia el texto (`limpiar_texto()` elimina caracteres
   especiales y espacios repetidos), lo divide en partes de 18 caracteres y dibuja
   cada parte con `pyfiglet`, escribiendo línea por línea con `sys.stdout.write` y
   moviendo el cursor al inicio (`\033[H`) para que el texto crezca de abajo hacia
   arriba sin parpadear.

## Qué se demuestra

- **Parsing de archivos de texto** con expresiones regulares (formato LRC).
- **Sincronización audio–texto** consultando la posición de reproducción.
- Control fino de la terminal con **códigos de escape ANSI** (borrar pantalla,
  mover el cursor).
- Generación de **texto grande (ASCII art)** y ajuste de líneas con `textwrap`.
- Animación por tiempo con `time.sleep` y bucles, y manejo de excepciones
  (`KeyboardInterrupt` para salir limpio).
