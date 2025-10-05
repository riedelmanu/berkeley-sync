# Sincronización de relojes - Algoritmo de Berkeley

Este proyecto implementa el algoritmo de sincronización de relojes de **Berkeley** utilizando Python y sockets TCP.

## Descripción
Un nodo coordinador obtiene la hora de los clientes, calcula la diferencia promedio y envía ajustes para sincronizar los relojes.

## Estructura
```
berkeley-sync/
├── coordinator.py
├── client1.py
├── client2.py
└── README.md
```

## Ejecución
1. Ejecutar el coordinador:
   ```bash
   python coordinator.py
   ```
2. Ejecutar los clientes:
   ```bash
   python client1.py
   python client2.py
   ```

