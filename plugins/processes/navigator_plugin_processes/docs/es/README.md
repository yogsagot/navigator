# Lista de procesos

*Utilidades > Complementos > Lista de procesos* muestra los procesos en ejecución.

![La ventana Lista de procesos: ocho procesos con su usuario, estado, parte de CPU, memoria y comando](shots/process-list.svg)

| Tecla | Qué hace |
|---|---|
| Escribir, `F4` | Filtrar la lista a los procesos cuyo comando, nombre, usuario o número contiene el texto; `Esc` lo borra |
| `Ctrl+T` | Mostrar los procesos como un árbol de padres e hijos |
| `Ctrl+H` | Mostrar solo sus propios procesos |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Ordenar por número, usuario, estado, carga de CPU, memoria, comando |
| `Left`, `Right` | Desplazar los comandos largos |
| `F3` | Mostrar los detalles de un proceso |
| `F7` | Enviar la señal que elija |
| `F8`, `Del` | Terminar el proceso, tras preguntar |
| `Ctrl+R` | Volver a leer la lista |

Un clic en el título de una columna ordena por ella. Cuando una señal se rechaza por falta de permisos, se le ofrece
enviarla como root.

## Monitor del sistema

*Utilidades > Complementos > Monitor del sistema* muestra la carga de cada procesador, la memoria y el espacio de intercambio en
uso, y las temperaturas y velocidades de los ventiladores que informa la máquina.

![La ventana Monitor del sistema: una barra para cada procesador, la memoria y el intercambio, y dos temperaturas](shots/system-monitor.svg)
