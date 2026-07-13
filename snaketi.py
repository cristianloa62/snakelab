import tkinter as tk
import random

ancho = 40
alto = 40
tamanocelda = 20

serpiente = [[4, 4], [3, 4], [2, 4]] 
comida = [3, 2]
puntaje = 0
nivel = 1
obstaculos = []
direccion = [1, 0] 
enjuego = True

def cargarobstaculos(nivelactual):
    nuevosobs = []
    centroj = ancho // 2
    centroi = alto // 2

    if nivelactual == 2:
        for j in range(centroj - 5, centroj + 6):
            nuevosobs.append([j, centroi])
        for i in range(centroi - 3, centroi + 4):
            nuevosobs.append([centroj, i])

    elif nivelactual == 3:
        for i in range(3, alto - 3):
            nuevosobs.append([10, i])
            nuevosobs.append([ancho - 11, i])

    elif nivelactual >= 4:
        for j in range(2, 12):
            nuevosobs.append([j, 2])
            nuevosobs.append([j, alto - 3])
            nuevosobs.append([ancho - j - 1, 2])
            nuevosobs.append([ancho - j - 1, alto - 3])
        for i in range(2, 8):
            nuevosobs.append([2, i])
            nuevosobs.append([ancho - 3, i])
            nuevosobs.append([2, alto - i - 1])
            nuevosobs.append([ancho - 3, alto - i - 1])

    return nuevosobs

def cambiardireccion(event):
    global direccion
    tecla = event.keysym.lower()
    
    if tecla == 'w' and direccion != [0, 1]:
        direccion = [0, -1]
    elif tecla == 's' and direccion != [0, -1]:
        direccion = [0, 1]
    elif tecla == 'a' and direccion != [1, 0]:
        direccion = [-1, 0]
    elif tecla == 'd' and direccion != [-1, 0]:
        direccion = [1, 0]

def actualizarjuego():
    global puntaje, nivel, comida, obstaculos, enjuego

    if not enjuego:
        return

    cabezaj = serpiente[0][0] + direccion[0]
    cabezai = serpiente[0][1] + direccion[1]
    nuevacabeza = [cabezaj, cabezai]

    if cabezaj == 0 or cabezaj == ancho - 1 or cabezai == 0 or cabezai == alto - 1:
        gameover("chocaste con la pared")
        return
        
    if nuevacabeza in serpiente:
        gameover("te mordiste")
        return

    if nuevacabeza in obstaculos:
        gameover("chocaste con un obstaculo")
        return

    serpiente.insert(0, nuevacabeza)

    if nuevacabeza == comida:
        puntaje += 1
        if puntaje % 10 == 0:
            nivel += 1
            obstaculos = cargarobstaculos(nivel)
            
        while True:
            nuevaj = random.randint(1, ancho - 2)
            nuevai = random.randint(1, alto - 2)
            comida = [nuevaj, nuevai]
            if comida not in serpiente and comida not in obstaculos: 
                break
    else:
        serpiente.pop()

    dibujarpantalla()
    
    velocidad = max(50, 150 - (nivel * 10))
    ventana.after(velocidad, actualizarjuego)

def dibujarcelda(x, y, color):
    x1 = x * tamanocelda
    y1 = y * tamanocelda
    x2 = x1 + tamanocelda
    y2 = y1 + tamanocelda
    canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="white")

def dibujarpantalla():
    canvas.delete("all")
    
    for i in range(alto):
        for j in range(ancho):
            if i == 0 or i == alto - 1 or j == 0 or j == ancho - 1:
                dibujarcelda(j, i, "gray")

    for obs in obstaculos:
        dibujarcelda(obs[0], obs[1], "black")

    dibujarcelda(comida[0], comida[1], "red")

    for i, segmento in enumerate(serpiente):
        color = "darkgreen" if i == 0 else "lightgreen"
        dibujarcelda(segmento[0], segmento[1], color)

    labelinfo.config(text=f"juego snake - nivel: {nivel} , puntaje: {puntaje} (siguiente a los {nivel * 10})")

def gameover(razon):
    global enjuego
    enjuego = False
    centrox = (ancho * tamanocelda) / 2
    centroy = (alto * tamanocelda) / 2
    canvas.create_text(centrox, centroy - 20, text="GAME OVER", fill="red", font=("Arial", 24, "bold"))
    canvas.create_text(centrox, centroy + 20, text=razon, fill="black", font=("Arial", 14, "bold"))

ventana = tk.Tk()
ventana.title("Snake")
ventana.resizable(False, False)

labelinfo = tk.Label(ventana, text="", font=("arial", 12))
labelinfo.pack()

canvas = tk.Canvas(ventana, width=ancho * tamanocelda, height=alto * tamanocelda, bg="#000000")
canvas.pack()

ventana.bind('<KeyPress>', cambiardireccion)

dibujarpantalla()
actualizarjuego()

ventana.mainloop()