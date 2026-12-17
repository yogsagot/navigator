# Cron

El complemento cron muestra en una sola ventana todo lo que se ejecuta según una programación en este equipo: su propio
crontab, los crontabs del sistema (`/etc/crontab` y `/etc/cron.d`) y los temporizadores de systemd, los del sistema y
los suyos.

## La ventana

`Utilidades > Complementos > Tareas cron y temporizadores...` la abre. Cada fila es una tarea o un temporizador, y
primero va el que se ejecutará antes:

| Columna | Qué muestra |
|---|---|
| *Siguiente* | Cuándo se ejecuta la próxima vez, calculado a partir de la programación (para un temporizador, según lo indica systemd); `@reboot` para una tarea que se ejecuta al arrancar |
| *Programación* | La programación de cron (`*/15 * * * *`, `@daily`), o *temporizador* |
| *Usuario* | Como quién se ejecuta |
| *Origen* | `crontab` para las suyas, el nombre del archivo del sistema, o la unidad del temporizador (*(suyo)* para las suyas) |
| *Comando* | Qué se ejecuta, o el servicio que inicia un temporizador |

La información emergente de una fila indica cuándo se ejecutó un temporizador por última vez, y en qué línea de qué
archivo está una tarea. Una tarea que ya no volverá a ejecutarse según su programación aparece atenuada. `Ctrl+R`
vuelve a leerlo todo.

## Teclas

| Tecla | Qué hace |
|---|---|
| `F4`, `Enter` | *Editar*: su crontab, o el archivo del sistema donde está la tarea, en el editor de Navigator |
| `Ins` | *Nuevo*: su crontab en el editor, con una línea que explica cómo se escribe una tarea |
| `F3` | *Registro*: el registro del servicio de un temporizador, seguido en el visor (cron escribe la salida de sus tareas en el registro del sistema, o la envía por correo) |
| `F5` | *Ejecutar ahora*: el servicio de un temporizador se inicia ya; el comando de una tarea cron se pone en la línea de comandos para que usted lo lea y lo ejecute |

## Editar su crontab

`F4` sobre una de sus tareas (o `Ins`) abre su crontab en el editor. Al guardarlo (`F2`), se instala con `crontab`, y
la ventana vuelve a leerlo. Si cron lo rechaza -- un error en una programación --, se muestra lo que dijo cron y no
cambia nada: corrija la línea y guarde de nuevo.

Los crontabs del sistema se abren tal como están; guardarlos requiere root, lo que ofrece el editor (*Como root*). Un
temporizador es una unidad de systemd: edítelo en `Utilidades > Complementos > Servicios` (`F4`).
