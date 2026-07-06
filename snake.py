import os
import time
import random
import keyboard

ancho = 40
alto = 20

serpiente = [[4, 4], [3, 4], [2, 4]] 
comida = [3, 2]
puntaje = 0
nivel = 1
obstaculos = []
direccion = [1, 0] 

def limpiarpantalla():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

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
while True:
    limpiarpantalla()
    print(f"juego snake - nivel: {nivel},controles: w, a, s, d")
    
    for i in range(alto):
        linea = ""
        for j in range(ancho):
            if i == 0 or i == alto - 1 or j == 0 or j == ancho - 1:
                linea += "="
            elif [j, i] == comida:
                linea += "*"
            elif [j, i] in obstaculos:
                linea += "#"
            elif [j, i] in serpiente:
                linea += "o"  
            else:
                linea += " "
        print(linea)
    print(f"puntaje: {puntaje} (siguiente nivel a los {nivel * 10})")


    for _ in range(20):
        if keyboard.is_pressed('w') and direccion != [0, 1]:
            direccion = [0, -1]
        elif keyboard.is_pressed('s') and direccion != [0, -1]:
            direccion = [0, 1]
        elif keyboard.is_pressed('a') and direccion != [1, 0]:
            direccion = [-1, 0]
        elif keyboard.is_pressed('d') and direccion != [-1, 0]:
            direccion = [1, 0]
        time.sleep(0.01)

    cabezaj = serpiente[0][0] + direccion[0]
    cabezai = serpiente[0][1] + direccion[1]
    nuevacabeza = [cabezaj, cabezai]

    if cabezaj == 0 or cabezaj == ancho - 1 or cabezai == 0 or cabezai == alto - 1:
        print("game over chocaste con la pared")
        break
        
    if nuevacabeza in serpiente:
        print("game over te mordiste")
        break

    if nuevacabeza in obstaculos:
        print("game over chocaste con un obstaculo")
        break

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