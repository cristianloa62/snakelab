import turtle
import time
import random

tamanocelda = 15
ancho = 40
alto = 40

ventana = turtle.Screen()
ventana.title("juego snake")
ventana.setup(width=(ancho * tamanocelda) + 40, height=(alto * tamanocelda) + 80)
ventana.bgcolor("black")
ventana.tracer(0)

lapiz = turtle.Turtle()
lapiz.hideturtle()
lapiz.penup()
lapiz.speed(0)
lapiz.shape("square")
lapiz.shapesize((tamanocelda - 1) / 20)

direccion = [1, 0]

def irarriba():
    global direccion
    if direccion != [0, 1]:
        direccion = [0, -1]

def irabajo():
    global direccion
    if direccion != [0, -1]:
        direccion = [0, 1]

def irizquierda():
    global direccion
    if direccion != [1, 0]:
        direccion = [-1, 0]

def irderecha():
    global direccion
    if direccion != [-1, 0]:
        direccion = [1, 0]

teclareset = False
teclasalir = False

def activarreset():
    global teclareset
    teclareset = True

def activarsalir():
    global teclasalir
    teclasalir = True

ventana.listen()
ventana.onkey(irarriba, "w")
ventana.onkey(irabajo, "s")
ventana.onkey(irizquierda, "a")
ventana.onkey(irderecha, "d")
ventana.onkey(activarreset, "r")
ventana.onkey(activarsalir, "q")

def mostrarmensaje(texto):
    lapiz.penup()
    lapiz.goto(0, 0)
    lapiz.color("yellow")
    lapiz.write(texto + "\n\npresiona r para reiniciar\npresiona q para salir", align="center", font=("arial", 18, "bold"))
    ventana.update()

def cargarobstaculos(nivelactual):
    nuevosobs = []
    centroj = ancho // 2
    centroi = alto // 2

    if nivelactual == 2:
        for j in range(centroj - 6, centroj + 7):
            nuevosobs.append([j, centroi])
            nuevosobs.append([j, centroi + 1]) 
        for i in range(centroi - 5, centroi + 6):
            nuevosobs.append([centroj, i])
            nuevosobs.append([centroj + 1, i]) 

    elif nivelactual == 3:
        for i in range(4, alto - 4):
            nuevosobs.append([10, i])
            nuevosobs.append([11, i]) 
            nuevosobs.append([ancho - 12, i])
            nuevosobs.append([ancho - 11, i]) 

    elif nivelactual == 4:
        for j in range(2, 14):
            nuevosobs.append([j, 2])
            nuevosobs.append([j, 3])
            nuevosobs.append([j, alto - 3])
            nuevosobs.append([j, alto - 4])
            nuevosobs.append([ancho - j - 1, 2])
            nuevosobs.append([ancho - j - 1, 3])
            nuevosobs.append([ancho - j - 1, alto - 3])
            nuevosobs.append([ancho - j - 1, alto - 4])
        for i in range(2, 10):
            nuevosobs.append([2, i])
            nuevosobs.append([3, i])
            nuevosobs.append([ancho - 3, i])
            nuevosobs.append([ancho - 4, i])
            nuevosobs.append([2, alto - i - 1])
            nuevosobs.append([3, alto - i - 1])
            nuevosobs.append([ancho - 3, alto - i - 1])
            nuevosobs.append([ancho - 4, alto - i - 1])

    elif nivelactual >= 5:
        for j in range(4, ancho - 4):
            nuevosobs.append([j, 4])
            nuevosobs.append([j, alto - 5])
        for i in range(4, alto - 4):
            nuevosobs.append([ancho - 5, i]) 
        for i in range(8, alto - 5):
            nuevosobs.append([4, i]) 
            
        for j in range(8, ancho - 8):
            nuevosobs.append([j, 8])
            nuevosobs.append([j, alto - 9])
        for i in range(8, alto - 8):
            nuevosobs.append([ancho - 9, i])
        for i in range(12, alto - 9):
            nuevosobs.append([8, i])
            
        if [4, alto - 5] in nuevosobs: 
            nuevosobs.remove([4, alto - 5])

    obsunicos = []
    for obs in nuevosobs:
        if obs not in obsunicos:
            obsunicos.append(obs)
            
    return obsunicos

def dibujarbloque(j, i, color):
    x = - (ancho * tamanocelda) // 2 + (j * tamanocelda) + (tamanocelda // 2)
    y = (alto * tamanocelda) // 2 - (i * tamanocelda) - (tamanocelda // 2)
    lapiz.penup()
    lapiz.goto(x, y)
    lapiz.color(color)
    lapiz.stamp()

try:
    jugandogeneral = True
    
    while jugandogeneral:
        serpiente = [[4, 4], [3, 4], [2, 4]] 
        comida = [15, 15]
        puntaje = 0
        nivel = 1
        obstaculos = []
        direccion = [1, 0] 
        vivo = True
        teclareset = False
        teclasalir = False
        
        while vivo:
            lapiz.clear()
            
            lapiz.penup()
            lapiz.goto(- (ancho * tamanocelda) // 2, (alto * tamanocelda) // 2 + 10)
            lapiz.color("white")
            if nivel >= 5:
                lapiz.write(f"nivel: {nivel} (espiral) , puntaje: {puntaje} , sobrevive", font=("arial", 11, "bold"))
            else:
                lapiz.write(f"nivel: {nivel} , puntaje: {puntaje} , siguiente nivel a los {nivel * 10}", font=("arial", 11, "bold"))
            
            for i in range(ancho):
                for j in range(alto):
                    if i == 0 or i == ancho - 1 or j == 0 or j == ancho - 1:
                        dibujarbloque(j, i, "gray")
                    elif [j, i] == comida:
                        dibujarbloque(j, i, "red")
                    elif [j, i] in obstaculos:
                        dibujarbloque(j, i, "orange")
                    elif [j, i] in serpiente:
                        if [j, i] == serpiente[0]:
                            dibujarbloque(j, i, "light green")
                        else:
                            dibujarbloque(j, i, "green")

            ventana.update()
            time.sleep(0.08)

            cabezaj = serpiente[0][0] + direccion[0]
            cabezai = serpiente[0][1] + direccion[1]
            nuevacabeza = [cabezaj, cabezai]

            if cabezaj == 0 or cabezaj == ancho - 1 or cabezai == 0 or cabezai == alto - 1:
                mostrarmensaje("game over\nchocaste con la pared")
                vivo = False
                break
                
            if nuevacabeza in serpiente:
                mostrarmensaje("game over\nte mordiste la cola")
                vivo = False
                break

            if nuevacabeza in obstaculos:
                mostrarmensaje("game over\nchocaste con un obstaculo")
                vivo = False
                break

            serpiente.insert(0, nuevacabeza)

            if nuevacabeza == comida:
                puntaje += 1
                if puntaje > 0 :
                    nivel += 1
                    obstaculos = cargarobstaculos(nivel)
                
                while True:
                    nuevaj = random.randint(1, alto - 2)
                    nuevai = random.randint(1, ancho - 2)
                    comida = [nuevaj, nuevai]
                    if comida not in serpiente and comida not in obstaculos: 
                        break
            else:
                serpiente.pop()

        esperandorespuesta = True
        while esperandorespuesta:
            if teclareset:
                esperandorespuesta = False
                time.sleep(0.2)
            elif teclasalir:
                esperandorespuesta = False
                jugandogeneral = False
            ventana.update()
            time.sleep(0.05)

except turtle.Terminator:
    print("juego cerrado")

ventana.bye()