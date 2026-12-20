# practica 3
En este directorio se realizara la practica 3.

Memoria total: 2000. Unidad mínima de asignación: 100 (lo que pide cada proceso
se redondea hacia arriba: 195 pasa a 200).

## Contenido
- `gestormemoria/`: código fuente en Python
- `Memoria Práctica 3 - Alejandro Andreu.pdf` y `.docx`: memoria
- `esperado_peor.txt`, `esperado_mejor.txt`: resultados calculados a mano en Excel
- `doc/Práctica3.pdf`: enunciado

## Cómo ejecutarlo
Requisitos: Python 3.8 o superior y tkinter.

    cd gestormemoria
    python gestormemoria.py

Menú: 1) peor hueco, 2) mejor hueco, 0) salir. Al elegir un algoritmo se muestra el log
por consola, se guarda en `particiones.txt` y se abre una ventana con la tabla de la memoria.
Se puede pasar otro fichero de procesos: `python gestormemoria.py otro.txt`

## Ficheros del código
| Fichero | Papel |
|---|---|
| `gestormemoria.py` | Programa principal: menú |
| `logica.py` | Lógica: modelo, entrada, gestor, algoritmos, simulador y salida |
| `gui.py` | Interfaz gráfica: tabla con la memoria en cada paso |
| `datos/SO.txt` | Fichero de procesos de la práctica |