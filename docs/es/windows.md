# Ventanas

Los gestores de archivos, los visores, los editores y las herramientas se abren cada uno en su propia ventana en el
escritorio. El menú *Ventana* los organiza.

## Trabajar con ventanas

| Tecla | Qué hace |
|---|---|
| `F9` | Va a la ventana siguiente |
| `Shift+F9` | Va a la ventana anterior |
| `Alt+0` | Lista las ventanas |
| `Alt+Z` | Amplía la ventana a todo el escritorio, y vuelve |
| `Ctrl+F5` | Mueve la ventana con las flechas, o la dimensiona con `Shift` y las flechas; `Enter` la deja así, `Esc` la devuelve a su sitio |
| `Ctrl+F4` | Cierra la ventana |

*Ventana > Mosaico* y *Cascada* organizan todas las ventanas a la vez, y *Cerrar todo* las cierra todas. Con el
ratón, arrastre una ventana por su borde superior, cambie su tamaño por la esquina inferior derecha y haga clic en
una ventana para traerla al frente.

Cada ventana tiene un número, que se muestra en la lista de ventanas.

## Dos vistas de un mismo texto

*Ventana > Nueva vista*, o *Editor > Archivo > Nueva vista*, abre una segunda ventana con el texto del editor que
está al frente. Ambas muestran el mismo texto: lo que escribe en una aparece en la otra, y comparten un mismo
historial de deshacer y un mismo guardado. Cada una tiene su propio cursor, desplazamiento y bloque, de modo que
puede trabajar a la vez en dos lugares de un archivo largo.

## Operaciones en segundo plano

Una copia, un movimiento o una eliminación se pueden enviar a segundo plano con *Segundo plano* en su cuadro de
progreso. Un porcentaje en la barra de menús muestra entonces cuánto ha avanzado, y un `?` que espera una
respuesta. *Ventana > Operación en segundo plano*, o un clic en el porcentaje, vuelve a mostrar el cuadro de
progreso; si hay más de una operación en curso, primero las lista, la más antigua primero, con el cursor sobre una
que espera una respuesta.

## Guardar el escritorio

*Opciones > Guardar escritorio* guarda las ventanas abiertas: cada gestor de archivos con los directorios, las
vistas y la ordenación de sus paneles, cada editor con su archivo y su posición, cada visor con su archivo y su
posición, cada tabla con su registro, la ventana del árbol, la ventana Volúmenes, la calculadora, el calendario y
el lugar donde está cada ventana. *Opciones > Cargar escritorio* cierra las ventanas abiertas en ese momento y
restaura las guardadas; el panel activo se queda en el directorio en el que está ahora, a menos que *Conservar
directorio* esté marcado en la página [Inicio](settings.md#inicio) de los ajustes. Con *Guardar escritorio*
marcado allí, el escritorio se guarda al salir y se restaura en el siguiente inicio; los directorios indicados en
la [línea de comandos](command-line.md) tienen prioridad sobre los guardados.

## Lista de ventanas

`Alt+0`, o *Ventana > Lista*, lista las ventanas abiertas, la del frente primero.

![El cuadro Administrador de ventanas con cuatro ventanas: un editor, un visor, la calculadora y el gestor de archivos](shots/window-list.svg)

- *Aceptar*, o `Enter`, va a la ventana bajo el cursor.
- Un dígito va directamente a la ventana con ese número.
- *Cerrar* cierra la ventana bajo el cursor. La lista sigue abierta, para que pueda cerrar varias.
- *Cancelar* lo deja todo como estaba.

## Paleta de comandos

`Alt+Shift+P`, o *Paleta de comandos* en el menú `≡`, lista todos los comandos que se aplican donde se encuentra:
los elementos de los menús, entre ellos los de la ventana activa, y los comandos que solo ejecuta una tecla. Cada
uno se muestra con su tecla, y el que no se puede ejecutar en ese momento aparece en gris.

![La paleta de comandos con «copy» escrito y los tres comandos que coinciden](shots/command-palette.svg)

Escriba unas pocas letras de un comando, en orden, para acotar la lista. `Enter` ejecuta el comando bajo el
cursor, y `Esc` cierra la lista.
