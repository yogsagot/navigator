# Teclas y colores

## Asignación de teclas

*Opciones > Configuración > Asignación de teclas* cambia qué tecla hace qué. Las teclas se listan por secciones,
una por cada lugar en el que funcionan: en todas partes, el gestor de archivos, el editor, el visor, los cuadros de
diálogo, etc.

![El cuadro Asignación de teclas: las secciones a la izquierda, los comandos de una de ellas con sus teclas, y los botones a la derecha](shots/key-bindings.svg)

Elija un comando y pulse la tecla que quiera para él.

*Guardar* escribe el conjunto completo en un archivo, y *Cargar* lee uno. Navigator incluye cuatro conjuntos: el
suyo predeterminado y otros basados en WordStar, DOS Navigator 1.51 y Emacs.

Las asignaciones se guardan en `keybindings.ini`, en el directorio de configuración. Las teclas que mueven el
cursor en las listas y en el texto son fijas.

## Colores

*Opciones > Colores* cambia los colores del tema en uso.

![El cuadro Colores: el grupo Panel de archivos elegido, sus elementos, los colores de primer plano y de fondo, los atributos y una muestra del texto](shots/colors.svg)

- *Grupo* y *Elem.* eligen qué colorear.
- *Primer plano* y *Fondo* eligen entre los dieciséis colores; las líneas que hay a su lado admiten cualquier
  color, como nombre o como `#rrggbb`.
- Las cinco casillas establecen negrita, atenuado, cursiva, subrayado e inverso. Una casilla que muestra `?` deja
  el atributo tal como lo hereda el elemento.

La pantalla se actualiza a medida que cambia las cosas. *Aceptar* conserva los cambios para este tema; *Cancelar*
lo restaura todo.

*Guardar paleta* guarda los colores como un tema propio, que `--theme` y *Cargar paleta* encuentran después.
*Cargar paleta* toma los colores de otro tema.

Para usar otro tema, inicie Navigator con `--theme NAME`; `--list-themes` los nombra.
