import tkinter as tk

filas = 25
columnas = 25
tamanocelda = 20
velocidadms = 200

colorfondo = "#141414"
colorceldaviva = "#00c800"
colorlinea = "#2a2a2a"
colortexto = "#ffffff"

cuadricula = []
estacorriendo = False


def crearcuadriculavacia():
    nueva = []
    for fila in range(filas):
        filanueva = [0] * columnas
        nueva.append(filanueva)
    return nueva


def contarvecinasvivas(cuadriculaactual, fila, columna):
    total = 0

    for deltafila in (-1, 0, 1):
        for deltacolumna in (-1, 0, 1):

            if deltafila == 0 and deltacolumna == 0:
                continue

            filavecina = fila + deltafila
            columnavecina = columna + deltacolumna

            dentrodelacuadricula = 0 <= filavecina < filas and 0 <= columnavecina < columnas
            if dentrodelacuadricula:
                total += cuadriculaactual[filavecina][columnavecina]

    return total


def calcularsiguientegeneracion(cuadriculaactual):
    nuevacuadricula = crearcuadriculavacia()

    for fila in range(filas):
        for columna in range(columnas):
            vecinasvivas = contarvecinasvivas(cuadriculaactual, fila, columna)
            celdaestaviva = cuadriculaactual[fila][columna] == 1

            if celdaestaviva and vecinasvivas in (2, 3):
                nuevacuadricula[fila][columna] = 1
            elif not celdaestaviva and vecinasvivas == 3:
                nuevacuadricula[fila][columna] = 1
            else:
                nuevacuadricula[fila][columna] = 0

    return nuevacuadricula


def dibujarcuadricula(canvas):
    canvas.delete("celda")

    for fila in range(filas):
        for columna in range(columnas):
            if cuadricula[fila][columna] == 1:
                x1 = columna * tamanocelda
                y1 = fila * tamanocelda
                x2 = x1 + tamanocelda
                y2 = y1 + tamanocelda
                canvas.create_rectangle(x1, y1, x2, y2, fill=colorceldaviva, outline=colorlinea, tags="celda")


def actualizartextoestado(canvas, textoid):
    estado = "Corriendo" if estacorriendo else "Pausado"
    canvas.itemconfig(textoid, text=f"{estado} espacio para iniciar o pausar y  clic para marcar celdas")


def alhacerclic(evento, canvas, textoid):
    columna = evento.x // tamanocelda
    fila = evento.y // tamanocelda

    dentrodelacuadricula = 0 <= fila < filas and 0 <= columna < columnas
    if dentrodelacuadricula:
        if cuadricula[fila][columna] == 1:
            cuadricula[fila][columna] = 0
        else:
            cuadricula[fila][columna] = 1
        dibujarcuadricula(canvas)
        actualizartextoestado(canvas, textoid)


def alternarpausa(evento, canvas, textoid):
    global estacorriendo
    estacorriendo = not estacorriendo
    actualizartextoestado(canvas, textoid)


def avanzargeneracion(raiz, canvas, textoid):
    global cuadricula

    if estacorriendo:
        cuadricula = calcularsiguientegeneracion(cuadricula)
        dibujarcuadricula(canvas)

    raiz.after(velocidadms, lambda: avanzargeneracion(raiz, canvas, textoid))


def main():
    global cuadricula

    raiz = tk.Tk()
    raiz.title("Juego de la Vida ")
    raiz.resizable(False, False)

    anchoventana = columnas * tamanocelda
    altoventana = filas * tamanocelda

    canvas = tk.Canvas(raiz, width=anchoventana, height=altoventana + 25, bg=colorfondo, highlightthickness=0)
    canvas.pack()

    textoid = canvas.create_text(10, altoventana + 12, anchor="w", fill=colortexto, font=("Arial", 10), text="")

    cuadricula = crearcuadriculavacia()
    dibujarcuadricula(canvas)
    actualizartextoestado(canvas, textoid)

    canvas.bind("<Button-1>", lambda evento: alhacerclic(evento, canvas, textoid))
    raiz.bind("<space>", lambda evento: alternarpausa(evento, canvas, textoid))

    raiz.after(velocidadms, lambda: avanzargeneracion(raiz, canvas, textoid))

    raiz.mainloop()


if __name__ == "__main__":
    main()
