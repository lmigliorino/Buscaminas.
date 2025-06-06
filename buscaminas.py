import random
from typing import Any
import os

# Constantes para dibujar
BOMBA = chr(128163)  # simbolo de una mina
BANDERA = chr(127987)  # simbolo de bandera blanca
VACIO = " "  # simbolo vacio inicial

# Tipo de alias para el estado del juego
EstadoJuego = dict[str, Any]

def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
    """Chequea si existe el archivo en la ruta dada"""
    return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))
estado3={'filas': 4, 'columnas': 4, 'minas': 2, 'juego_terminado': False, 'tablero': [[-1, 1, 0, 0], [1, 1, 0, 0], [1, 1, 1, 0], [1, -1, 1, 0]], 'tablero_visible': [[' ', ' ', ' ', ' '], [' ', ' ', ' ', ' '], [' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ']]}

def es_matriz(matriz: list[list[int]]) -> bool:
    """Esta funcion chequea si la lista de listas es una matriz"""
    if len(matriz) == 0:
        return False
    if len(matriz[0]) == 0:
        return False
    i :int= 0 
    while i < len(matriz) - 1:
        if len(matriz[i]) != len(matriz[i+1]):
            return False
        i += 1 
    return True
#Funcion que chequea la validez de una matriz
    
def colocar_minas(filas:int, columnas:int, minas:int) -> list[list[int]]:
    """Esta funcion pone minas de manera aleatoria en un campo de dimension filas*columnas"""
    res:list[list[int]] = []
    for f in range(filas):
        fila:list[int] = []
        for c in range(columnas):
            fila.append(0)
        res.append(fila)
        #Esta primera parte crea una matriz con todos los valores iguales a 0 para despues colocar minas

    minas_colocadas:int = 0
    while minas_colocadas < minas:
        f:int = random.randint(0, filas - 1)
        c:int = random.randint(0, columnas - 1)
        if res[f][c] != -1:
            res[f][c] = -1
            minas_colocadas += 1
        #Esta segunda parte elije valores al azar de la matriz para transformar en minas (-1), creando un contador (minas_colocadas) que termina cuando es igual a la cantidad de minas pedidas
    if es_matriz(res) == True:
        return res
    #Esta funcion se encarga de crear la base del campo minado para luego completarlo con el resto de las funciones


def cuenta(tablero: list[list[int]],fila: int, columna: int) -> int:
    """Esta funcion recorre las posiciones adyacentes de un cierto tablero[f][c] para calcular la cantidad de bombas adyacentes,
    empieza en fila-1, termina en fila +1 (fila+2 no es inclusivo), esto debido a que tenemos que buscar las posiciones horizontales
    y diagonales, incluyendo la fila anterior y la fila siguiente, y luego analogamente con las columnas
    si da menos que 0 entonces no es una posicion valida y da error,
    sif==largofilas o c==largocolumnas en algunas situaciones daba fuera de rango """
    
    contador : int = 0
    largofilas : int =len(tablero)
    largocolumnas : int=len(tablero[0])
    for f in range(fila-1,fila+2): 
        for c in range(columna-1,columna+2): 
            if 0<=f<largofilas and 0<=c<largocolumnas: 
                if columna==c and fila==f: #si tablero [f][c]==-1 contador suma uno
                    continue
                if tablero[f][c]==-1:
                    contador+=1
    return contador

def calcular_numeros(tablero: list[list[int]]) -> None:
    """Esta funcion utilisa cuenta() para reemplazar una casilla por la cantidad de bombas adyacentes"""
    for filas in range(len(tablero)):
        columnas:list[int]=tablero[filas]
        for columna in range(len(columnas)):
            if columnas[columna]==0:
                columnas[columna]=cuenta(tablero,filas,columna)

#Creamos esta función como auxiliar para crear_juego. Entendiendo que es necesaria para cumplir su cuarto asegura.
def generar_tablero_visible(filas: int, columnas: int) -> list[list[str]]:
    """Esta funcion crea un tablero lleno de VACIOs para luego reemplazarlos por otros caracteres"""
    res: list[list[str]] = []
    for f in range(filas):
        fila: list[str] = []
        for c in range(columnas):
            fila.append(VACIO)
        res.append(fila)
    return res

def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:
    """Crea un diccionario que contiene la informacion relevante de una partida a base de una cantidad de filas, columnas y minas"""
    estado:EstadoJuego={}
    estado["filas"]=filas
    estado["columnas"]=columnas
    estado["minas"]=minas
    estado["juego_terminado"]=False
    tablero:list[list[int]]=colocar_minas(filas,columnas,minas)
    calcular_numeros(tablero)
    estado["tablero"]= tablero
    estado["tablero_visible"]= generar_tablero_visible(filas,columnas)
    return estado

def obtener_estado_tablero_visible(estado: EstadoJuego) -> list[list[str]]:
    """Esta funcion crea una copia del tablero visbile de un diccionario y la presenta"""
    tablero_visible:list[list[str]]=estado["tablero_visible"]
    res:list[list[str]]=[]
    for i in range(len(tablero_visible)):
        fila:list[str]=[]
        for j in tablero_visible[i]:
            fila.append(j)
        res.append(fila)
    return res


def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """Esta funcion marca una celda si es un vacio con una bandera, y si es una bandera las "saca" y pone un vacio, siempre y cuando no sea un juego terminado"""
    if estado["juego_terminado"] == False:
        if estado["tablero_visible"][fila][columna] == VACIO:
            estado["tablero_visible"][fila][columna] = BANDERA
        elif estado["tablero_visible"][fila][columna]:
            estado["tablero_visible"][fila][columna] = VACIO


def todas_las_celdas_seguras_descubiertas(tablero: list[list[int]], tablero_visible: list[list]) -> bool:
    """Esta funcion chequea que si todas las celdas de un tablero estan descubiertas o son bombas para luego determinar si el juego esta terminado o no"""
    for i in range(len(tablero)):
        for j in range(len(tablero[i])):
            if tablero[i][j] == -1:
                if tablero_visible[i][j] in [BANDERA,VACIO]:
                    continue
                else:
                    return False
            else:
                if not str(tablero[i][j]) == tablero_visible[i][j]:
                    return False
    return True


def auxiliar_creadora_de_caminos(tablero: list[list[int]],tablero_visible: list[list[str]], fila: int, columna: int) -> list[tuple[int,int]]:
    """Esta funcion funciona analogamente a cuenta(), pero con la intencion de descubrir todas las celdas adyacentes a una celda descubierta de valor 0,
    para esto agrega a una lista las coordenadas como tuplas, con la intencion de descubirlas con otra funcion"""
    res:list[tuple[int,int]]=[]
    largofilas : int =len(tablero)
    largocolumnas : int=len(tablero[0])
    for f in range(fila-1,fila+2): 
        for c in range(columna-1,columna+2): 
            if 0<=f<largofilas and 0<=c<largocolumnas: 
                if columna==c and fila==f: 
                    continue
                if tablero_visible[f][c]==BANDERA:
                    continue
                else:
                    res.append((f,c))
    return res

def descubrir_caminos(coordenadas:list[tuple],estado:EstadoJuego) -> None:
    """Esta funcion utiliza las tuplas creadas en auxiliar_creadora_de_caminos() para descubir todas las celdas en un camino de 0/numeros adyacentes"""
    for i in range(len(coordenadas)):
        descubrir_celda(estado,coordenadas[i][0],coordenadas[i][1])

def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """Esta funcion descubre la celda relativa a la fila-columna dada, y utiliza descubrir_caminos() para encontrar todas las celdas que deban ser descubiertas al descubir un,
    para esto utiliza recursion entre descubrir_celda(),descubir_caminos() y uxiliar_creadora_de_caminos() ya que cada 0 descubierto implica el descubirmiento de todos sus adyacentes"""
    if estado["juego_terminado"]:
        return
    tablero :list[list[int]]= estado["tablero"]
    tablero_visible :list[list[int]] = estado["tablero_visible"]
    if tablero_visible[fila][columna] != " ": #no hace nada si ya está descubierta
        return
    if tablero[fila][columna] == -1:
        tablero_visible[fila][columna] = BOMBA
        estado["juego_terminado"] = True
    elif 1 <= tablero[fila][columna] <= 8:
        tablero_visible[fila][columna] = str(tablero[fila][columna])
    else:
        tablero_visible[fila][columna]= "0"
        descubrir_caminos(auxiliar_creadora_de_caminos(tablero,tablero_visible,fila,columna),estado)
    if not estado["juego_terminado"]:
        estado["juego_terminado"] = todas_las_celdas_seguras_descubiertas(tablero, tablero_visible)
    
def verificar_victoria(estado: EstadoJuego) -> bool:
    """Funcion que utiliza todas_las_celdas_seguras_descubiertas() para asertar si el jugador gano"""
    return todas_las_celdas_seguras_descubiertas(estado["tablero"], estado["tablero_visible"])

def reiniciar_juego(estado: EstadoJuego) -> None:
    """Esta funcion crea un nuevo juego que reemplaza el anterior y se asegura que tenga tableros diferentes a el juego anterior"""
    filas:int = estado['filas']
    columnas:int = estado['columnas']
    minas:int = estado['minas']
    tableropre:list[list[int]]= estado["tablero"]
    estado["juego_terminado"]=False
    tablero:list[list[int]]=colocar_minas(filas,columnas,minas)
    calcular_numeros(tablero)
    while True:
        if tableropre==tablero:
            tablero:list[list[int]]=colocar_minas(filas,columnas,minas)
            calcular_numeros(tablero)
        else:
            estado["tablero"]=tablero
            break
    estado["tablero_visible"]= generar_tablero_visible(filas,columnas)


def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:
    """Guarda el estado del juego en dos archivos de texto: tablero.txt y tablero_visible.txt."""
    ruta_archivo_tablero = ruta_directorio + "/tablero.txt"
    ruta_archivo_tablero_visible = ruta_directorio + "/tablero_visible.txt"

    archivo1 = open(ruta_archivo_tablero, "w")
    archivo2 = open(ruta_archivo_tablero_visible, "w")

    tablero = estado['tablero']
    tablero_visible = estado['tablero_visible']
    columnas = estado['columnas']

    #Guardar tablero.txt
    for fila in tablero:
        columnas_cantidad = 0
        for celda in fila:
            archivo1.write(str(celda))
            columnas_cantidad += 1
            if columnas_cantidad == columnas:
                archivo1.write("\n")
            else:
                archivo1.write(",")

    #Guardar tablero_visible.txt
    for fila in tablero_visible:
        columnas_cantidad = 0
        for celda in fila:
            if celda == ' ':
                archivo2.write('?')
            elif celda == BANDERA:
                archivo2.write('*')
            else:
                archivo2.write(str(celda))
            columnas_cantidad += 1
            if columnas_cantidad == columnas:
                archivo2.write("\n")
            else:
                archivo2.write(",")

    archivo1.close()
    archivo2.close()



def cantidad_de_numeros(texto:list[str])-> int:
    """Funcion que cuenta la cantidad de numeros en una fila para determinar la cantidad de columnas en la matriz para cargar_juego()"""
    res : int = 1
    for i in texto[0]:
        if i == ',':
            res+=1
    return res

def cantidad_de_minas(texto:list[str])-> int:
    """Funcion que cuenta la cantidad de -1s en una fila para determinar la cantidad de minas en la matriz para cargar_juego()"""
    res : int = 0
    for i in range(len(texto)):
        for j in texto[i]:
            if j =='-':
                res+=1
    return res


def transformar_en_tablero(texto:list[str]) -> list[list[int]]:
    "Funcion que toma el texto de talbero.txt y lo transforma de nuevo en una matriz para cargar_juego"
    tablero : list[list[int]] = []
    for linea in texto:
        fila = []
        num = ""
        for c in linea:
            if c == ',' or c == '\n':
                if num:
                    fila.append(int(num))
                    num = ""
            else:
                num += c
        if num:
            fila.append(int(num))
        tablero.append(fila)
    return tablero

def transformar_en_tablero_visible(texto: list[str]) -> list[list[object]]:
    """Transforma el texto de tablero_visible.txt en una matriz."""
    tablero = []
    for linea in texto:
        fila = []
        num = ""
        for c in linea:
            if c in ['\n', ',']:
                if num:
                    if num == "?":
                        fila.append(" ")
                    elif num == "*":
                        fila.append(BANDERA)
                    else:
                        fila.append(num)  
                    num = ""
            else:
                num += c
        if num:
            if num == "?":
                fila.append(" ")
            elif num == "*":
                fila.append(BANDERA)
            else:
                fila.append(num)  
        tablero.append(fila)
    return tablero



def archivo_valido(ruta_directorio: str) -> bool:
    """Funcion que asegura que los archivos dados a cargar en cargar_juego() cumplan condiciones necesarias para poder ser tableros"""
    if not (existe_archivo(ruta_directorio,"tablero.txt") and existe_archivo(ruta_directorio,"tablero_visible.txt")):
        return False
    ruta_archivo_tablero = ruta_directorio + "/tablero.txt"
    ruta_archivo_tablero_visible = ruta_directorio + "/tablero_visible.txt"
    
    archivo1 = open(ruta_archivo_tablero, "r")
    archivo2 = open(ruta_archivo_tablero_visible, "r")
    tablero_texto = archivo1.readlines()
    tablero_visible_texto = archivo2.readlines()
    archivo1.close()
    archivo2.close()

    #Valida cantidad de comas en cada fila de tablero.txt
    comas = 0
    for i in range(len(tablero_texto)):
        comas_por_fila = 0
        for j in tablero_texto[i]:
            if j == ',':
                if i == 0:
                    comas += 1
                comas_por_fila += 1
        if not comas == comas_por_fila:
            return False

    #Valida coherencia de tablero (cuenta vs número en cada celda)
    tablero_matriz = transformar_en_tablero(tablero_texto)
    for i in range(len(tablero_matriz)):
        for j in range(len(tablero_matriz[i])):
            if tablero_matriz[i][j] != -1:
                if cuenta(tablero_matriz, i, j) != tablero_matriz[i][j]:
                    return False

    #Valida cantidad de comas en tablero_visible.txt
    comas = 0
    for i in range(len(tablero_visible_texto)):
        comas_por_fila = 0
        for j in tablero_visible_texto[i]:
            if j == ',':
                if i == 0:
                    comas += 1
                comas_por_fila += 1
        if not comas == comas_por_fila:
            return False

    #Valida que haya al menos una mina
    if cantidad_de_minas(tablero_texto) < 1:
        return False

    #Valida tablero_visible: debe contener solo int válidos o VACIO o BANDERA
    tablero_matriz_visible = transformar_en_tablero_visible(tablero_visible_texto)
    for i in range(len(tablero_matriz_visible)):
        for j in range(len(tablero_matriz_visible[i])):
            celda = tablero_matriz_visible[i][j]

            if celda in ['0','1','2','3','4','5','6','7','8']:
                if int(celda) != tablero_matriz[i][j]:
                    print(f"Valor no coincide en ({i},{j}): visible={celda}, tablero={tablero_matriz[i][j]}")
                    return False
            elif celda not in [' ', BANDERA]:
                print(f"Valor inválido en visible[{i}][{j}]: {celda}")
                return False
    return True


def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    """Funcion que busca en un directorio dado tablero.txt y tablero_visible.txt, mediante archivo_valido() se asegura que deba cargarlos y luego
    reemplaza un estado con la informacion necesaria para crear el estado referente a la informacion en los .txt"""
    if not archivo_valido(ruta_directorio):
        return False
    ruta_archivo_tablero : str=ruta_directorio+"/tablero.txt"
    ruta_archivo_tablero_visible : str=ruta_directorio+"/tablero_visible.txt"
    archivo1= open(ruta_archivo_tablero,"r")
    archivo2= open(ruta_archivo_tablero_visible,"r")
    tablero_texto = archivo1.readlines()
    tablero_visible_texto = archivo2.readlines()
    archivo1.close()
    archivo2.close()
    estado.clear()
    estado["filas"]=len(tablero_texto)
    estado["columnas"]=cantidad_de_numeros(tablero_texto)
    estado["minas"]=cantidad_de_minas(tablero_texto)
    estado["juego_terminado"]=False
    estado["tablero"]= transformar_en_tablero(tablero_texto)
    estado["tablero_visible"]= transformar_en_tablero_visible(tablero_visible_texto)

    return True
