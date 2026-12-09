# Utilidades

## Lista de procesos

*Utilidades > Lista de procesos* muestra los procesos en ejecución.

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

## Servicios

*Utilidades > Servicios* lista los servicios del sistema y los controla, mediante systemd, OpenRC, runit o SysVinit.

![La ventana Servicios: siete unidades con su estado y si se inician al arrancar](shots/services.svg)

| Tecla | Qué hace |
|---|---|
| `Enter` | Mostrar los detalles de un servicio |
| `F3` | Mostrar su registro, y seguirlo |
| `F4` | Editar su configuración |
| `F5`, `F6`, `F7` | Iniciar, reiniciar, recargar |
| `F8`, `Del` | Detener, tras preguntar |
| `Ctrl+E`, `Ctrl+D` | Activar y desactivar el inicio al arrancar |
| `Ctrl+U` | Mostrar sus propios servicios |
| `Ctrl+A` | Mostrar unidades de todos los tipos |
| `Ctrl+S` | Filtrar la lista |
| `Ctrl+R` | Volver a leer la lista |

Cambiar un servicio del sistema suele requerir root, lo que se le ofrece.

## Monitor del sistema

*Utilidades > Monitor del sistema* muestra la carga de cada procesador, la memoria y el espacio de intercambio en
uso, y las temperaturas y velocidades de los ventiladores que informa la máquina.

![La ventana Monitor del sistema: una barra para cada procesador, la memoria y el intercambio, y dos temperaturas](shots/system-monitor.svg)

## Editar el entorno

*Utilidades > Editar entorno* muestra las variables de entorno que reciben los programas iniciados desde Navigator,
y le permite cambiarlas.

![El Editor de variables de entorno: las variables en una lista y el valor de la que está bajo el cursor](shots/environment.svg)

- *Variables* lista los nombres. El valor de la que está bajo el cursor aparece en la línea *Valor*, donde puede
  editarlo.
- *Renombrar* da otro nombre a la variable.
- *Añadir* agrega una variable nueva.
- *Eliminar* quita la variable bajo el cursor.
- *Aceptar* conserva los cambios; *Cancelar* los descarta todos.

Los cambios llegan a los programas que Navigator inicie a partir de ese momento: el visor y el editor externos, los
comandos del menú de usuario y el shell de la consola. Duran hasta que sale de Navigator.

## Información del sistema

*Utilidades > Información del sistema* muestra qué máquina es: la *Placa base* y el procesador, las *Unidades de
disco*, la *Memoria*, y en *Otros* el sistema, su núcleo, el nombre del equipo y cuánto tiempo lleva en marcha.

![El cuadro Información del sistema: la placa base, los discos, la memoria y el sistema](shots/system-information.svg)

## Calendario

*Utilidades > Calendario* muestra un mes, con el día de hoy marcado. Bajo las semanas, el día bajo el cursor aparece
escrito con el formato de fecha de los ajustes de [País](settings.md#país).

![La ventana Calendario mostrando enero de 2026](shots/calendar.svg)

| Tecla | Qué hace |
|---|---|
| Flechas | Moverse de un día a otro |
| `PgUp`, `PgDn` | El mes anterior y el siguiente |
| `Ctrl+PgUp`, `Ctrl+PgDn` | El año anterior y el siguiente |
| `M`, `Y` | Elegir un mes, o un año, de una lista |
| `T` | Ir a hoy; también el botón *Ir a la fecha actual* |
| `C` | Alternar entre el otro calendario y el gregoriano |
| `Esc` | Cerrar el calendario |

El menú *Calendario* tiene los mismos comandos y dos más. *Sistema de calendario* muestra el mes en otro calendario,
como el hebreo, el islámico o el persa. *Vista calendario* indica qué parte de él se muestra junto al mes gregoriano:
solo su mes, el día escrito en él bajo el mes gregoriano, su mes con el día gregoriano escrito debajo, o los dos
meses lado a lado.

## Tabla de caracteres

`Ctrl+B`, o *Utilidades > Tabla de caracteres*, busca un carácter y lo escribe donde está el cursor.

![El cuadro Tabla de caracteres: los bloques a la izquierda, los caracteres de Basic Latin, y el nombre y los códigos del elegido](shots/character-table.svg)

- *Buscar* encuentra caracteres por su nombre, como `arrow` o `euro`.
- La lista de la izquierda elige un grupo de caracteres, y la línea debajo de ella filtra los grupos por nombre.
- La cuadrícula de la derecha muestra el grupo. El carácter bajo el cursor se describe en la parte inferior.
- *Insertar* escribe el carácter, y *Copiar* lo pone en el portapapeles.

En un terminal configurado con caracteres ASCII simples, la tabla es la *Tabla ASCII* de DOS Navigator: 256
caracteres, con el código del que está bajo el cursor en decimal y en hexadecimal.

## SmartPad

`Alt+Q`, o *SmartPad* en el menú `≡`, abre un bloc de notas que se conserva de una sesión a la siguiente. Cada vez
que se abre, añade al final una línea con la fecha y la hora y pone el cursor debajo, de modo que el bloc se lee
como un diario. Es una ventana del [editor](editor.md), y se guarda sola al cerrarla.

## El menú del sistema

El menú `≡`, en el extremo izquierdo de la barra de menús, contiene lo que pertenece a Navigator en su conjunto.

| Elemento | Qué hace |
|---|---|
| *Acerca de* | Muestra la versión, la licencia y el autor |
| *Paleta de comandos* | Encuentra cualquier [comando](windows.md#paleta-de-comandos) por unas pocas de sus letras |
| *Redibujar pantalla* | Vuelve a pintar toda la pantalla, sobre lo que otro programa haya dejado en ella |
| *Protector de pantalla* | Inicia ahora el protector de pantalla |
| *Captura de pantalla*, `Shift+Alt+Ins` | Copia un rectángulo de la pantalla al portapapeles |
| *Pantalla de usuario*, `Alt+F5` | Muestra la [consola](console.md#la-consola) hasta que se pulsa una tecla |
| *Ventana de salida*, `Ctrl+O` | Aparta las ventanas para escribir en la consola, y las vuelve a traer |
| *SmartPad*, `Alt+Q` | Abre el [bloc de notas](#smartpad) |
| *Papelera sí/no* | Muestra u oculta la papelera sobre la que se sueltan los archivos para borrarlos |
| *Juegos > Tetris y Pentix*, `Alt+F9` | Abre [el juego](game.md) |

`Alt+X` sale de Navigator. Antes pregunta; *No preguntar más* en la pregunta, o *Confirmar salida* en la página
[Confirmaciones](settings.md#confirmaciones), desactiva la pregunta.
