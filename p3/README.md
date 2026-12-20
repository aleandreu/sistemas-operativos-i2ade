# practica 3
En este directorio se realizara la practica 3.

Memoria total: 2000. Unidad mínima de asignación: 100 (lo que pide cada proceso
se redondea hacia arriba: 195 pasa a 200).

## Uso
```
python gestormemoria.py              # menú: peor hueco / mejor hueco
python gestormemoria.py otro.txt     # con otro fichero de procesos
```

Entrada (una línea por proceso): `<Proceso> <Instante_llegada> <Memoria_requerida> <Tiempo_de_ejecución>`

Salida (consola y `particiones.txt`): una línea por cada entrada o salida de un proceso:

```
20 [0 OS 200] [200 P1 300] [500 hueco 1500]
```

Cada corchete es `[dirección_inicio estado tamaño]`; el estado es el nombre del proceso o `hueco`.

## Ficheros

| Fichero | Papel |
|---|---|
| `gestormemoria.py` | Programa principal: menú |
| `logica.py` | Toda la lógica: modelo, entrada, gestor, algoritmos, simulador y salida |
| `datos/SO.txt` | Fichero de procesos de la práctica |