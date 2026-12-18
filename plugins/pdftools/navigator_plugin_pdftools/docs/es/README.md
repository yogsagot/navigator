# Herramientas PDF

Las herramientas PDF trabajan sobre los archivos PDF seleccionados en el panel: los marcados, o el que está bajo el cursor. Están en `Utilidades > Complementos > Herramientas PDF`; *Girar páginas* y *Extraer páginas* también están en el menú contextual de un PDF (bajo *Complementos*).

Cada archivo nuevo va junto al original, en el mismo directorio, y nunca se sobrescribe un archivo existente: un nombre ya ocupado recibe un número, como en `merged (2).pdf`. La única excepción es *Girar páginas* con *Reemplazar el original*. Un archivo se escribe entero o no se escribe, y una operación larga muestra su progreso y se puede detener.

## Combinar

`Combinar...` pone las páginas de los PDF seleccionados (dos o más) una tras otra en un archivo nuevo. El cuadro los lista en el orden en que seguirán sus páginas: mueva uno con *Subir* y *Bajar*, y dé un nombre al archivo nuevo (`merged.pdf` al principio).

## Dividir en páginas

Cada página de cada PDF seleccionado se convierte en un archivo propio: `report.pdf` da `report-001.pdf`, `report-002.pdf` y así sucesivamente.

## Extraer páginas

Pregunta qué páginas y luego las escribe, en el orden indicado, en un archivo nuevo con su nombre: `report-p1-3,5.pdf`. Las páginas se escriben como en un diálogo de impresión: `1-3, 5, 8-` son las páginas 1 a 3, la página 5 y de la página 8 hasta el final; `3,1` pone la página 3 antes de la página 1.

## Girar páginas

Pregunta qué páginas (todas al principio) y en qué sentido: 90 grados a la derecha, 180 grados o 90 grados a la izquierda. El resultado va a `report-rotated.pdf` o, con *Reemplazar el original*, sobre el propio archivo.

## Cifrar y descifrar

`Cifrar...` pide una contraseña dos veces y escribe `report-encrypted.pdf`, que pide esa contraseña al abrirse. Usa AES-256 cuando está instalado el paquete de Python `cryptography`; sin él se usa el más débil RC4, y se le avisa de ello.

`Descifrar...` pide la contraseña de los PDF cifrados seleccionados y escribe `report-decrypted.pdf` sin ella.

Un PDF que necesita contraseña no se puede combinar, dividir, ni girar, ni se pueden extraer páginas de él: descífrelo primero.
