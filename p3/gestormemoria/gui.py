# gui.py - interfaz gráfica con tkinter: muestra la memoria en una tabla
import tkinter as tk

from logica import ESTRATEGIAS, NOMBRES, TAM_MEMORIA, UNIDAD, leer_procesos, simular

COLORES = {"OS": "#595959", "P1": "#5B9BD5", "PE1": "#ED7D31", "P2": "#70AD47", "PE2": "#FFC000",
           "P3": "#7030A0", "P4": "#C00000", "P5": "#00B0F0", "P6": "#FF66CC"}
OSCUROS = ["OS", "P3", "P4"]   # sobre estos colores el texto va en blanco


def iniciar(archivo, algoritmo):
    procesos = leer_procesos(archivo)
    pasos = simular(procesos, ESTRATEGIAS[algoritmo])

    ventana = tk.Tk()
    ventana.title(NOMBRES[algoritmo])

    # lienzo con barra de desplazamiento, porque la tabla es larga
    lienzo = tk.Canvas(ventana, width=1090, height=600)
    barra = tk.Scrollbar(ventana, command=lienzo.yview)
    lienzo.configure(yscrollcommand=barra.set)
    barra.pack(side="right", fill="y")
    lienzo.pack(side="left", fill="both", expand=True)
    tabla = tk.Frame(lienzo)
    lienzo.create_window((0, 0), window=tabla, anchor="nw")

    # cabecera: el tamaño de memoria acumulado (100, 200, ... 2000)
    tk.Label(tabla, text="Instante", width=8, relief="solid", borderwidth=1).grid(row=0, column=0)
    for c in range(TAM_MEMORIA // UNIDAD):
        tk.Label(tabla, text=str((c + 1) * UNIDAD), width=5, relief="solid",
                 borderwidth=1, bg="#D9D9D9").grid(row=0, column=c + 1)

    # una fila por paso; cada celda vale 100 y se pinta con el color del proceso
    for fila, paso in enumerate(pasos, start=1):
        tk.Label(tabla, text=str(paso.instante), width=8, relief="solid",
                 borderwidth=1).grid(row=fila, column=0)
        columna = 1
        for inicio, nombre, tamano in paso.estado:
            fondo = "#F2F2F2"
            letra = "#888888"
            texto = "hueco"
            if nombre is not None:
                texto = nombre
                fondo = COLORES.get(nombre, "#C9C9C9")
                letra = "black"
                if nombre in OSCUROS:
                    letra = "white"
            for i in range(tamano // UNIDAD):
                tk.Label(tabla, text=texto, width=5, bg=fondo, fg=letra, relief="solid",
                         borderwidth=1, font=("Arial", 8)).grid(row=fila, column=columna)
                columna += 1

    tabla.update_idletasks()
    lienzo.configure(scrollregion=lienzo.bbox("all"))
    ventana.mainloop()
