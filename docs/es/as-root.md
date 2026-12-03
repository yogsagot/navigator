# Trabajar como root

Cuando un paso en su disco se rechaza porque le falta permiso, Navigator puede volver a hacerlo como root. Pide su
contraseña a través de `sudo`, o deja que la pida `pkexec`. La contraseña no se guarda, pero el acceso root sigue
abierto unos minutos después de su último paso, y se cierra cuando Navigator termina.

## La pregunta Como root

Cuando se rechaza copiar, mover, borrar, renombrar, crear un directorio o un enlace, cambiar atributos, guardar en
el editor o leer un archivo, el mensaje ofrece *Como root*: junto a *Omitir* y *Cancelar* cuando quedan más
archivos con los que continuar, como al copiar o borrar, y junto a *Cancelar* solo en los demás casos. Elíjalo,
escriba su contraseña y el paso se vuelve a hacer como root, igual que cada paso posterior de la misma operación,
sin volver a preguntar.

Entrar en un directorio que no puede leer hace la misma pregunta. Si la responde, el panel lista el directorio
como root: su ruta se muestra como `root:///path`, y copiar, borrar, ver, editar y lo demás funcionan allí como en
cualquier otro sitio. Las órdenes que se ejecutarían como usted y no como root, como *Al panel* y *Mostrar enlaces
duros*, aparecen en gris allí. Subir a un directorio que sí puede leer devuelve el panel al disco.

## Acceso root

*Utilidades > Obtener acceso root* pide la contraseña una vez y mantiene abierto el acceso root: hasta que se
cierra, un directorio que no puede leer se abre como root sin preguntar, y la [consola](console.md) ejecuta un
shell root que sigue al panel. Mientras está abierto, se muestra *ROOT* en la barra de menús junto al reloj, y en
la barra de teclas cuando la barra de menús está oculta o la consola está a la vista.

*Utilidades > Cerrar acceso root* (el mismo elemento, renombrado mientras el acceso root está abierto) o un clic en
*ROOT* lo cierra: los paneles que navegaban como root vuelven al disco, y la consola vuelve a su propio shell.

El acceso root también se cierra por sí solo tras un tiempo sin usarse, y siempre cuando Navigator termina.

## Ajustes

En la página [Sistema](settings.md#sistema) de los ajustes:

- *Acceso root* elige cómo pasar a ser root: *Auto* usa `sudo`, y si no, `pkexec`; *sudo* y *pkexec* usan ese;
  *No ofrecer nunca* lo desactiva. Con *No ofrecer nunca*, o sin ninguno de los dos programas instalado, nada
  ofrece *Como root*.
- *Mantener root abierto* es cuántos minutos sigue abierto el acceso root tras su último paso. Con `0` se cierra en
  cuanto termina cada operación.

Si ya ejecuta Navigator como root, no se ofrece nada: cada paso es de root.
