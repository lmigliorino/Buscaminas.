import unittest
from buscaminas import (crear_juego, descubrir_celda, marcar_celda, obtener_estado_tablero_visible,existe_archivo,
                               reiniciar_juego, colocar_minas, calcular_numeros, verificar_victoria, guardar_estado, cargar_estado, BOMBA, BANDERA, VACIO, EstadoJuego)
import os

'''
Ayudamemoria: entre los métodos para testear están los siguientes:

    self.assertEqual(a, b) -> testea que a y b tengan el mismo valor
    self.assertTrue(x)     -> testea que x sea True
    self.assertFalse(x)    -> testea que x sea False
    self.assertIn(a, b)    -> testea que a esté en b (siendo b una lista o tupla)
'''
def cant_minas_en_tablero(tablero: list[list[int]]) -> bool:
    """Chequea que el número de minas en el tablero sea igual al número de minas esperado"""
    contador_minas:int = 0
    for fila in tablero:
        for celda in fila:
            if celda == -1:
                contador_minas += 1
    return contador_minas

def son_solo_ceros_y_bombas (tablero: list[list[int]]) -> bool:
    for fila in tablero:
        for celda in fila:
            if celda not in [0, -1]:
                return False
    return True

def dimension_correcta(tablero: list[list[int]], filas: int, columnas: int) -> bool:
    """Chequea que el tablero tenga las dimensiones correctas"""
    if len(tablero) != filas:
        return False
    for fila in tablero:
        if len(fila) != columnas:
            return False
    return True

#* 96.27% de cubrimiento de lineas, bien!
#! 86.24% de cubrimiento de ramas, insuficiente.

#! Comentario general:
#! Recuerden que las entradas con las que van a testear sus funciones, deben ser entradas válidas (deben cumplir el requiere del problema).

class colocar_minasTest(unittest.TestCase):
    def test_ejemplo(self):
        filas = 2
        columnas = 2
        minas = 1
        
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        # Testeamos que el tablero tenga solo bombas o ceros
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    
    def test_normal_valido(self):
        filas = 3
        columnas = 3
        minas = 3
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)

    def test_borde_filas(self):
        filas = 1
        columnas = 2
        minas = 1
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    
    def test_borde_columnas(self):
        filas = 2
        columnas = 1
        minas = 1
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    
    def test_borde_minas_maximas(self):
        filas = 3
        columnas = 3
        minas = 8
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    

    #! Testeo deficiente. Mínimo 3 o 4 tests más.


class calcular_numerosTest(unittest.TestCase):
    def test_ejemplo(self):
        tablero = [[0,-1],
                   [0, 0]]

        calcular_numeros(tablero)
        # Testeamos que el tablero tenga los números correctos
        self.assertEqual(tablero, [[1,-1],
                                   [1, 1]])
    
    def test_ejemplo_mas_minas(self):
        tablero = [[ 0,-1],
                   [-1, 0]]

        calcular_numeros(tablero)
        self.assertEqual(tablero, [[ 2,-1],
                                   [-1, 2]])
    
    def test_martiz_mas_grande(self):
        tablero = [[ 0,-1, 0,-1],
                   [-1, 0,-1, 0],
                   [ 0,-1, 0,-1],
                   [-1, 0,-1, 0]]

        calcular_numeros(tablero)
        self.assertEqual(tablero, [[ 2,-1, 3,-1],
                                   [-1, 4,-1, 3],
                                   [ 3,-1, 4,-1],
                                   [-1, 3,-1, 2]])
    
    def test_8_adyacentes(self): #* una sólo posición sin bomba, este es un caso de test borde, bien!
        tablero = [[-1,-1,-1],
                   [-1, 0,-1],
                   [-1,-1,-1]]

        calcular_numeros(tablero)
        self.assertEqual(tablero, [[-1,-1,-1],
                                   [-1, 8,-1],
                                   [-1,-1,-1]])
    
    def test_matriz_1x2(self):
        tablero = [[0,-1]]
        calcular_numeros(tablero)
        self.assertEqual(tablero, [[1,-1]])

    def test_matriz_2x1(self):
        tablero = [[0],[-1]]
        calcular_numeros(tablero)
        self.assertEqual(tablero, [[1],[-1]])
    
    #! agregar uno o dos tests más. 


class crear_juegoTest(unittest.TestCase):
    def test_ejemplo(self):
        filas = 2
        columnas = 2
        minas = 1
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        # Testeamos que el tablero tenga las dimensiones correctas
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        # Testeamos que el tablero visible tenga las dimensiones correctas
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        # Testeamos que el tablero visible esté vacío
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        # Testeamos que el resto es lo esperado
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)

    def test_matriz_mas_grande(self):
        filas = 4
        columnas = 4
        minas = 3
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)

    def test_caso_borde_filas(self):
        filas = 2
        columnas = 1
        minas = 1
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)
    
    def test_caso_borde_columnas(self):
        filas = 1
        columnas = 2
        minas = 1
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)
    
    def test_minas_maximas(self):
        filas = 3
        columnas = 3
        minas = 8
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)
    #! Agreguen dos o tres casos de tests más, piensen los casos borde: las dimensiones más pequelas que la especificación permite,
    #! Con cantidad de minas, piensen los casos borde, etc.


class marcar_celdaTest(unittest.TestCase):
    def test_ejemplo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [VACIO, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        marcar_celda(estado, 0, 0)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO],
            [VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)

    def test_casilla_ya_marcada(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        marcar_celda(estado, 0, 0)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)

    def test_marcar_numero(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, '1'],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        marcar_celda(estado, 0, 1)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, '1'],
            [VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)

    def test_Juego_terminado_bandera(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': True
        }
        marcar_celda(estado, 0, 0)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO],
            [VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertTrue(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)

    def test_Juego_terminado_numero(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, VACIO],
                [1, VACIO]
            ],
            'juego_terminado': True
        }
        marcar_celda(estado, 1, 0)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO],
            [1, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertTrue(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
    
    def test_Juego_terminado_vacio(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, VACIO],
                [1, VACIO]
            ],
            'juego_terminado': True
        }
        marcar_celda(estado, 1, 1)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO],
            [1, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertTrue(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        

    #! Testeo deficiente, no detecta un error en el código. Agreguen dos o tres casos más.


class descubrir_celdaTest(unittest.TestCase): #! Hay un test que no cumple con la especificación. Revisen, y corrijan.
    def test_ejemplo(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO, VACIO],
            [VACIO, "3", "1"],
            [VACIO, "2", "0"]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])

    def test_descubro_numero(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 1, 1)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO, VACIO],
            [VACIO, "3", VACIO],
            [VACIO, VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])
    
    def test_hay_bandera(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [BANDERA, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 1, 1)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO, VACIO],
            [VACIO, "3", VACIO],
            [VACIO, VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])

    def test_descubro_mina(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 0, 1)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, BOMBA, VACIO],
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertTrue(estado['juego_terminado'])
    
    def test_juego_terminado(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': True
        }
        descubrir_celda(estado, 0, 1)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertTrue(estado['juego_terminado'])
    def test_descubridora_de_caminos(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, BANDERA, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, BANDERA, VACIO],
            [VACIO, "3","1"],
            [VACIO, "2", "0"]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])
    def test_descubridora_de_caminos_bandera(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, BANDERA, VACIO],
                [VACIO, BANDERA, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, BANDERA, VACIO],
            [VACIO, BANDERA,"1"],
            [VACIO, "2", "0"]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])
    

class verificar_victoriaTest(unittest.TestCase): #! Hay un test que no cumple con la especificación. Revisen, y corrijan.
    def test_ejemplo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                ["1", "1"]
            ],
            'juego_terminado': False
        }
        # Testeamos que el juego no esté terminado y que no haya ganado
        self.assertTrue(verificar_victoria(estado))
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO,"1"],
            ["1", "1"]
        ])
        self.assertFalse(estado['juego_terminado'])
    
    def test_no_terminado(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, VACIO],
                ["1", "1"]
            ],
            'juego_terminado': False
        }
        # Testeamos que el juego no esté terminado y que no haya ganado
        self.assertFalse(verificar_victoria(estado))
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            ["1", "1"]
        ])
        self.assertFalse(estado['juego_terminado'])
    
    def test_terminado_true(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                ["1", "1"]
            ],
            'juego_terminado': True
        }
        # Testeamos que el juego no esté terminado y que no haya ganado
        self.assertTrue(verificar_victoria(estado))
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, "1"],
            ["1", "1"]
        ])
        self.assertTrue(estado['juego_terminado'])
    def test_BOMBA(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [BOMBA, VACIO],
                ["1", "1"]
            ],
            'juego_terminado': True
        }
        # Testeamos que el juego no esté terminado y que no haya ganado
        self.assertFalse(verificar_victoria(estado))
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [BOMBA, VACIO],
            ["1", "1"]
        ])
        self.assertTrue(estado['juego_terminado'])



class obtener_estado_tableroTest(unittest.TestCase): #! Hay un test que no cumple con la especificación. Revisen, y corrijan.
    def test_ejemplo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        # Testeamos que el estado del tablero sea el esperado
        self.assertEqual(obtener_estado_tablero_visible(estado), [
            [VACIO, "1"],
            [VACIO, VACIO]
        ])
         # Testeamos que nada se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, "1"],
            [VACIO, VACIO]
        ])
        self.assertFalse(estado['juego_terminado'])
    
    def test_con_bandera(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [BANDERA, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        # Testeamos que el estado del tablero sea el esperado
        self.assertEqual(obtener_estado_tablero_visible(estado), [
            [BANDERA, "1"],
            [VACIO, VACIO]
        ])
         # Testeamos que nada se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, "1"],
            [VACIO, VACIO]
        ])
        self.assertFalse(estado['juego_terminado'])
    def test_confirma_que_es_copia(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        copia=obtener_estado_tablero_visible(estado)
        copia=[[VACIO, VACIO],
                [VACIO, VACIO]]
        self.assertNotEqual(estado['tablero_visible'],copia)
        self.assertEqual(obtener_estado_tablero_visible(estado), [
            [VACIO, "1"],
            [VACIO, VACIO]
        ])
         # Testeamos que nada se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, "1"],
            [VACIO, VACIO]
        ])
        self.assertFalse(estado['juego_terminado'])

    


class reiniciar_juegoTest(unittest.TestCase): #! Agreguen al menos dos o tres casos de tests más.
    def test_ejemplo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        # Testeamos que el juego esté reiniciado
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]
        ])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(len(estado['tablero']), 2)
        self.assertEqual(len(estado['tablero'][0]), 2)
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que es diferente tablero
        self.assertNotEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
    
    def test_1x2(self):
        estado: EstadoJuego = {
            'filas': 1,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1,
                 1]
            ],
            'tablero_visible': [
                [VACIO,
                VACIO]
            ],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        self.assertEqual(estado['tablero_visible'], [
            [VACIO,
            VACIO]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertEqual(estado['filas'], 1)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(len(estado['tablero']), 1)
        self.assertEqual(len(estado['tablero'][0]), 2)
        self.assertFalse(estado['juego_terminado'])
        self.assertNotEqual(estado['tablero'], [
            [-1,
             1]
        ])
    def test_2x1(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 1,
            'minas': 1,
            'tablero': [
                [-1],
                [ 1]
            ],
            'tablero_visible': [
                [VACIO],
                [VACIO]
            ],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        self.assertEqual(estado['tablero_visible'], [
            [VACIO],
            [VACIO]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 1)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(len(estado['tablero']), 2)
        self.assertEqual(len(estado['tablero'][0]), 1)
        self.assertFalse(estado['juego_terminado'])
        self.assertNotEqual(estado['tablero'], [
            [-1],
            [ 1]
        ])
    def test_minas_maximas(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 3,
            'tablero': [
                [-1, 1],
                [ -1, -1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(len(estado['tablero']), 2)
        self.assertEqual(len(estado['tablero'][0]), 2)
        self.assertFalse(estado['juego_terminado'])
        self.assertNotEqual(estado['tablero'], [
            [-1, 1],
            [ -1, -1]
        ])

    



class guardar_estadoTest(unittest.TestCase): #! Falta testear que los archivos existen, que no se modifico estado, y quitar las funciones no permitidas, en cada uno de sus tests.
    def test_archivos_correctos(self): #! Que estan testeando acá?
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, '1'],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        
        estado_pre = {  #! se agregó
        'filas': estado['filas'],
        'columnas': estado['columnas'],
        'minas': estado['minas'],
        'tablero': [fila[:] for fila in estado['tablero']],
        'tablero_visible': [fila[:] for fila in estado['tablero_visible']],
        'juego_terminado': estado['juego_terminado']
        }

        ruta = "./save_test"

        # crea la carpeta
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)

        guardar_estado(estado, ruta)

        # Lee el archivo tablero.txt, verifica el tablero esperado y que el archivo existe #! Hay que testear que ambos archivos existen.
        self.assertTrue(existe_archivo(ruta,"tablero.txt")) #! se agregó
        archivo1 = open(ruta + "/tablero.txt", "r")
        contenido_tablero = archivo1.read()
        archivo1.close()
        


        self.assertEqual(contenido_tablero, "-1,1\n1,1\n")

        # Lee el archivo tablero_visible.txt, verifica el tablero esperado y que el archivo existe
        self.assertTrue(existe_archivo(ruta,"tablero_visible.txt"))
        archivo2 = open(ruta + "/tablero_visible.txt", "r")
        contenido_visible = archivo2.read()
        archivo2.close()
        # se espera que BANDERA se guarde como '*', VACIO como '?', y otros valores igual
        self.assertEqual(contenido_visible, "*,1\n?,?\n")

        #! Hay que chequear que estado no se modificó. ¿Por qué?
        self.assertEqual(estado, estado_pre) #! se agregó

        
    def test_tablero_mas_grande(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 2,
            'tablero': [
                [-1, 1, 0],
                [1, 2, 1],
                [0, 1, -1]
            ],
            'tablero_visible': [
                [BANDERA, '1','0'],
                [VACIO, '2', '1'],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        estado_pre = {
        'filas': estado['filas'],
        'columnas': estado['columnas'],
        'minas': estado['minas'],
        'tablero': [fila[:] for fila in estado['tablero']],
        'tablero_visible': [fila[:] for fila in estado['tablero_visible']],
        'juego_terminado': estado['juego_terminado']
        }

        ruta = "./save_test"

        if not existe_archivo(ruta,"" ):
            os.mkdir(ruta)

        guardar_estado(estado, ruta)
        
        self.assertTrue(existe_archivo(ruta, "tablero.txt"))
        archivo1 = open(ruta + "/tablero.txt", "r")
        contenido_tablero = archivo1.read()
        archivo1.close()

        self.assertEqual(contenido_tablero, "-1,1,0\n1,2,1\n0,1,-1\n")
        
        self.assertTrue(existe_archivo(ruta, "tablero_visible.txt"))
        archivo2 = open(ruta + "/tablero_visible.txt", "r")
        contenido_visible = archivo2.read()
        archivo2.close()
        
        self.assertEqual(contenido_visible, "*,1,0\n?,2,1\n?,?,?\n")
        self.assertEqual(estado, estado_pre)

       
        
    def test_bandera_al_final_de_fila(self): 
        estado: EstadoJuego = {
        'filas': 2,
        'columnas': 2,
        'minas': 1,
        'tablero': [
            [-1, 1],
            [1, 1]
        ],
        'tablero_visible': [
            ['1', BANDERA],
            ['1', '1']
        ],
        'juego_terminado': False
        }
        estado_pre = {
        'filas': estado['filas'],
        'columnas': estado['columnas'],
        'minas': estado['minas'],
        'tablero': [fila[:] for fila in estado['tablero']],
        'tablero_visible': [fila[:] for fila in estado['tablero_visible']],
        'juego_terminado': estado['juego_terminado']
        }


        ruta = "./save_test"

        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)

        guardar_estado(estado, ruta)
        
        self.assertTrue(existe_archivo(ruta, "tablero.txt")) 
        archivo1 = open(ruta + "/tablero.txt", "r")
        contenido_tablero = archivo1.read()
        archivo1.close()

        self.assertEqual(contenido_tablero, "-1,1\n1,1\n")
        
        self.assertTrue(existe_archivo(ruta, "tablero_visible.txt")) 
        archivo2 = open(ruta + "/tablero_visible.txt", "r")
        contenido_visible = archivo2.read()
        archivo2.close()

        self.assertEqual(contenido_visible, "1,*\n1,1\n")
        self.assertEqual(estado, estado_pre)
        

class cargar_estadoTest(unittest.TestCase):
    
    def test_ejemplo(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w") #* Esta bien, pero podía también mandarnos la carpeta con los archivos para testear esta función.
        archivo1.write("-1,1\n1,1\n")               #* https://docs.google.com/document/u/2/d/e/2PACX-1vQvLjydqQ246kYMcj71lWPlRZ53zHMn9PvICX3VfBKKcpZYvXYJ3oIKcbHTAh0QCQ_1sTqSYPSWEjxp/pub
        archivo1.close()                            #* Como les habiamos indicado en ese aviso

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,1\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertTrue(resultado)
        self.assertEqual(estado, estado_esperado)
    def test_ejemplo_sin_salto_final(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w") #* Esta bien, pero podía también mandarnos la carpeta con los archivos para testear esta función.
        archivo1.write("-1,1\n1,1")               #* https://docs.google.com/document/u/2/d/e/2PACX-1vQvLjydqQ246kYMcj71lWPlRZ53zHMn9PvICX3VfBKKcpZYvXYJ3oIKcbHTAh0QCQ_1sTqSYPSWEjxp/pub
        archivo1.close()                            #* Como les habiamos indicado en ese aviso

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,1\n?,?")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertTrue(resultado)
        self.assertEqual(estado, estado_esperado)
    def test_ejemplo_sin_salto_final_y_con_numero(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w") #* Esta bien, pero podía también mandarnos la carpeta con los archivos para testear esta función.
        archivo1.write("-1,1\n1,1")               #* https://docs.google.com/document/u/2/d/e/2PACX-1vQvLjydqQ246kYMcj71lWPlRZ53zHMn9PvICX3VfBKKcpZYvXYJ3oIKcbHTAh0QCQ_1sTqSYPSWEjxp/pub
        archivo1.close()                            #* Como les habiamos indicado en ese aviso

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,1\n?,1")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, '1']],
            'juego_terminado': False
        }

        self.assertTrue(resultado)
        self.assertEqual(estado, estado_esperado)
    def test_ejemplo_sin_salto_final_y_con_bandera(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w") #* Esta bien, pero podía también mandarnos la carpeta con los archivos para testear esta función.
        archivo1.write("-1,1\n1,1")               #* https://docs.google.com/document/u/2/d/e/2PACX-1vQvLjydqQ246kYMcj71lWPlRZ53zHMn9PvICX3VfBKKcpZYvXYJ3oIKcbHTAh0QCQ_1sTqSYPSWEjxp/pub
        archivo1.close()                            #* Como les habiamos indicado en ese aviso

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,1\n?,*")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, BANDERA]],
            'juego_terminado': False
        }

        self.assertTrue(resultado)
        self.assertEqual(estado, estado_esperado)
    
    def test_ejemplo_numero_diferente(self):
#! Es el único escenario posible en el que esta función debe dar false? También deberia dar false
#! si pasa esto, si pasa esto otro, o si pasa esto, etc. Lo mismo para el true, aunque quizas para true
#! sean menos casos posibles. Analisenlo ustedes, y planteen más coasos de tests.
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("-1,9\n1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,1\n?,1\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)

#! Testeo deficiente. Son varias las condiciones, que influyen para que res = False. Cómo chequearon con dos tests, que su implementación
#! andaba correctamente, para los distintos casos de entradas validas.
#! Para este problema pueden pensar y agregar al menos entre 8 y 13 tests más.
    def test_ejemplo_numero_coma_extra(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("-1,1\n1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,,1\n?,1\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_ejemplo_numero_salto_de_linea_extra(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("-1,1\n1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("*,\n1\n?,1\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1], [1, 1]],
            'tablero_visible': [[BANDERA, '1'], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    
    def test_ejemplo_cantidad_de_bombas_invalidas_por_arriba(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("-1,-1\n-1,-1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("?,?\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, -1], [-1, -1]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_ejemplo_cantidad_de_bombas_invalidas_por_abajo(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta, ""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("0,0\n0,0\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("?,?\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[0, 0], [0, 0]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_ejemplo_numeros_extra(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("1,1,0\n-1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("?,?\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[1, 1,0], [-1, 1]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    
    def test_ejemplo_caracteres_invalidos_visible(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("1,1a\n-1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("?,?\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[1,1], [-1, 1]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_ejemplo_caracteres_invalidos(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("1,1\n-1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("?,?sad\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[1,1], [-1, 1]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_no_existe_archivo(self):
        ruta = "./cargar_estado_test_no_hay_archivo"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[1,1], [-1, 1]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_ejemplo_mala_suma(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("2,0\n-1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("?,?\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[2,0], [-1, 1]],
            'tablero_visible': [[VACIO, VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
    def test_ejemplo_mala_suma_visible(self):
        ruta = "./cargar_estado_test"
        if not existe_archivo(ruta,""):
            os.mkdir(ruta)


        archivo1 = open(ruta + "/tablero.txt", "w")
        archivo1.write("1,1\n-1,1\n")
        archivo1.close()

        archivo2 = open(ruta + "/tablero_visible.txt", "w")
        archivo2.write("2,?\n?,?\n")
        archivo2.close()


        estado = {}
        resultado= cargar_estado(estado, ruta)
 
        estado_esperado = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[1,1], [-1, 1]],
            'tablero_visible': [["2", VACIO], [VACIO, VACIO]],
            'juego_terminado': False
        }

        self.assertNotEqual(estado, estado_esperado)
        self.assertFalse(resultado)
if __name__ == '__main__':
    unittest.main(verbosity=2)