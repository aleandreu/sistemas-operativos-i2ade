TAM_MEMORIA = 2000 # memoria total
UNIDAD = 100 # unidad mínima de asignación


def redondear(cantidad):
    # sube al siguiente múltiplo de UNIDAD (195 -> 200, 3450 -> 3500)
    if cantidad % UNIDAD == 0:
        return cantidad
    return (cantidad // UNIDAD + 1) * UNIDAD


class Proceso:
    def __init__(self, nombre, llegada, memoria_pedida, ejecucion):
        self.nombre = nombre
        self.llegada = llegada
        self.memoria = redondear(memoria_pedida) # lo que ocupa de verdad
        self.ejecucion = ejecucion
        self.entrada = None # instante en que entra en memoria
        self.salida = None # instante en que termina

class Particion:
    def __init__(self, inicio, tamano, proceso=None):
        self.inicio = inicio
        self.tamano = tamano
        self.proceso = proceso # None = hueco

def leer_procesos(ruta):
    # cada línea del fichero: nombre llegada memoria ejecucion
    procesos = []
    with open(ruta, encoding="utf-8-sig") as f:
        for linea in f:
            campos = linea.split()
            if len(campos) == 0: # línea en blanco
                continue
            if len(campos) != 4:
                raise ValueError("Línea mal formada: " + linea.strip())
            llegada = int(campos[1])
            memoria = int(campos[2])
            ejecucion = int(campos[3])
            if memoria <= 0 or ejecucion <= 0:
                raise ValueError("Memoria y ejecución deben ser mayores que 0: " + linea.strip())
            procesos.append(Proceso(campos[0], llegada, memoria, ejecucion))
    return procesos

class GestorMemoria:
    def __init__(self, estrategia):
        self.estrategia = estrategia                      # función que elige el hueco
        self.particiones = [Particion(0, TAM_MEMORIA)]    # al principio, un solo hueco

    def huecos(self):
        return [p for p in self.particiones if p.proceso is None]

    def buscar(self, proceso):
        # devuelve la partición que ocupa el proceso
        for p in self.particiones:
            if p.proceso is proceso:
                return p
        raise ValueError("el proceso no está en memoria")

    def asignar(self, proceso, instante):
        # devuelve False si no cabe en ningún hueco
        hueco = self.estrategia(self.huecos(), proceso.memoria)
        if hueco is None:
            return False
        posicion = self.particiones.index(hueco)
        resto = hueco.tamano - proceso.memoria
        self.particiones[posicion] = Particion(hueco.inicio, proceso.memoria, proceso)
        if resto > 0:   # lo que sobra queda como un hueco más pequeño
            self.particiones.insert(posicion + 1, Particion(hueco.inicio + proceso.memoria, resto))
        proceso.entrada = instante
        proceso.salida = instante + proceso.ejecucion
        return True

    def liberar(self, proceso):
        self.buscar(proceso).proceso = None
        self.fusionar_huecos()

    def fusionar_huecos(self):
        # dos huecos seguidos se juntan en uno
        i = 0
        while i < len(self.particiones) - 1:
            actual = self.particiones[i]
            siguiente = self.particiones[i + 1]
            if actual.proceso is None and siguiente.proceso is None:
                actual.tamano += siguiente.tamano
                self.particiones.pop(i + 1)
            else:
                i += 1

    def estado(self):
        # foto de la memoria: lista de (inicio, nombre o None si es hueco, tamaño)
        lista = []
        for p in self.particiones:
            nombre = None
            if p.proceso is not None:
                nombre = p.proceso.nombre
            lista.append((p.inicio, nombre, p.tamano))
        return lista

def peor_hueco(huecos, tamano):
    # el hueco más grande
    elegido = None
    for h in huecos:
        if h.tamano >= tamano and (elegido is None or h.tamano > elegido.tamano):
            elegido = h
    return elegido

def mejor_hueco(huecos, tamano):
    # el hueco más pequeño en el que cabe
    elegido = None
    for h in huecos:
        if h.tamano >= tamano and (elegido is None or h.tamano < elegido.tamano):
            elegido = h
    return elegido

ESTRATEGIAS = {"peor": peor_hueco, "mejor": mejor_hueco}
NOMBRES = {"peor": "Peor hueco", "mejor": "Mejor hueco"}

class Paso:
    # un evento (entra o sale un proceso) y cómo queda la memoria después
    def __init__(self, instante, accion, proceso, estado):
        self.instante = instante
        self.accion = accion # "entra" o "sale"
        self.proceso = proceso
        self.estado = estado


def simular(procesos, estrategia):
    gestor = GestorMemoria(estrategia)
    pendientes = []
    for p in procesos:
        p.entrada = None
        p.salida = None
        if p.memoria > TAM_MEMORIA:
            print("Aviso:", p.nombre, "pide más que la memoria total, se ignora")
        else:
            pendientes.append(p)
    pendientes.sort(key=lambda p: p.llegada)
    en_memoria = []
    cola = []
    pasos = []

    while len(pendientes) > 0 or len(en_memoria) > 0 or len(cola) > 0:
        # siguiente instante en el que pasa algo
        instantes = [p.salida for p in en_memoria]
        if len(pendientes) > 0:
            instantes.append(pendientes[0].llegada)
        if len(instantes) == 0:
            break
        t = min(instantes)

        # 1) salidas, por orden de dirección
        salen = [p for p in en_memoria if p.salida == t]
        salen.sort(key=lambda p: gestor.buscar(p).inicio)
        for p in salen:
            gestor.liberar(p)
            en_memoria.remove(p)
            pasos.append(Paso(t, "sale", p, gestor.estado()))

        # 2) llegadas
        while len(pendientes) > 0 and pendientes[0].llegada == t:
            cola.append(pendientes.pop(0))

        # 3) meter en memoria a los que esperan, por orden
        while len(cola) > 0 and gestor.asignar(cola[0], t):
            p = cola.pop(0)
            en_memoria.append(p)
            pasos.append(Paso(t, "entra", p, gestor.estado()))

    return pasos

def formatear_linea(instante, estado):
    # ejemplo: 20 [0 OS 200] [200 P1 300] [500 hueco 1500]
    linea = str(instante)
    for inicio, nombre, tamano in estado:
        if nombre is None:
            nombre = "hueco"
        linea += " [" + str(inicio) + " " + nombre + " " + str(tamano) + "]"
    return linea


def lineas_log(pasos):
    # una línea por cada entrada o salida de un proceso
    return [formatear_linea(p.instante, p.estado) for p in pasos]


def escribir_particiones(ruta, pasos):
    with open(ruta, "w", encoding="utf-8") as f:
        for linea in lineas_log(pasos):
            f.write(linea + "\n")
