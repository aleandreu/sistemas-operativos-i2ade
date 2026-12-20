# ---------- 1. MODELO ----------

TAM_MEMORIA = 2000   # memoria total
UNIDAD = 100         # unidad mínima de asignación


def redondear(cantidad):
    # sube al siguiente múltiplo de UNIDAD (195 -> 200, 3450 -> 3500)
    if cantidad % UNIDAD == 0:
        return cantidad
    return (cantidad // UNIDAD + 1) * UNIDAD


class Proceso:
    def __init__(self, nombre, llegada, memoria_pedida, ejecucion):
        self.nombre = nombre
        self.llegada = llegada
        self.memoria = redondear(memoria_pedida)   # lo que ocupa de verdad
        self.ejecucion = ejecucion
        self.entrada = None   # instante en que entra en memoria
        self.salida = None    # instante en que termina


class Particion:
    def __init__(self, inicio, tamano, proceso=None):
        self.inicio = inicio
        self.tamano = tamano
        self.proceso = proceso   # None = hueco


# ---------- 2. ENTRADA ----------

def leer_procesos(ruta):
    # cada línea del fichero: nombre llegada memoria ejecucion
    procesos = []
    with open(ruta, encoding="utf-8-sig") as f:   # utf-8-sig por si el fichero trae BOM
        for linea in f:
            campos = linea.split()
            if len(campos) == 0:   # línea en blanco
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
