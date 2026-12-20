# gestormemoria.py - programa principal (menú por consola)
# Uso: python gestormemoria.py [fichero]     (por defecto datos/SO.txt)
import sys

from logica import (ESTRATEGIAS, NOMBRES, escribir_particiones, leer_procesos, lineas_log,
                    simular)


def ejecutar(archivo, algoritmo):
    procesos = leer_procesos(archivo)
    pasos = simular(procesos, ESTRATEGIAS[algoritmo])
    print("---", NOMBRES[algoritmo], "---")
    for linea in lineas_log(pasos):
        print(linea)
    escribir_particiones("particiones.txt", pasos)
    print("Resultado guardado en particiones.txt")
    abrir_gui(archivo, algoritmo)   # después del log se abre la interfaz gráfica


def abrir_gui(archivo, algoritmo):
    try:
        from gui import iniciar
        iniciar(archivo, algoritmo)
    except Exception as error:
        print("No se pudo abrir la interfaz gráfica:", error)


def main():
    archivo = "datos/SO.txt"
    if len(sys.argv) > 1:
        archivo = sys.argv[1]
    while True:
        print()
        print("=== gestormemoria ===")
        print("1) Peor hueco")
        print("2) Mejor hueco")
        print("0) Salir")
        opcion = input("Opción: ").strip()
        try:
            if opcion == "1":
                ejecutar(archivo, "peor")
            elif opcion == "2":
                ejecutar(archivo, "mejor")
            elif opcion == "0":
                break
            else:
                print("Opción no válida")
        except (OSError, ValueError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()