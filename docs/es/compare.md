# Comparar

## Comparar directorios

*Panel > Comparar directorios* compara los archivos de los dos paneles por su nombre.

![El cuadro Comparar directorios: qué comparar y qué hacer con los archivos que difieren](shots/compare-directories.svg)

- *Comparar tamaño*, *Comparar hora*, *Comparar atributos* y *Comparar contenido* eligen qué hace que dos archivos
  del mismo nombre cuenten como iguales. Solo *Comparar contenido* lee los archivos, y tarda más.
- *Marcar* marca, en cada panel, los archivos que no tienen pareja en el otro. Copiar los archivos marcados al otro
  lado pone al día el otro directorio.
- *Desmarcar* quita en cambio las marcas de esos archivos.
- *Ventana, recursivo* compara los directorios con todo lo que contienen y abre la ventana Sincronizar.

## Sincronizar

La ventana Sincronizar lista todos los archivos que están en un solo lado o que difieren, con el directorio del
panel izquierdo a la izquierda. Cada fila tiene una acción: copiar a la derecha, copiar a la izquierda, eliminar u
omitir. La ventana propone una, y el menú *Sincronizar* la cambia para la fila bajo el cursor o para todas las
filas a la vez.

![La ventana Sincronizar: tres archivos que difieren, cada uno con la dirección en que se copiaría, y los tamaños y fechas de ambos lados](shots/synchronize.svg)

- *Sincronizar*, `F5`, lleva a cabo las acciones, tras preguntar.
- *Comparar archivos*, `Enter` o `F3`, muestra los dos archivos de la fila uno junto al otro.
- *Comparar de nuevo*, `Ctrl+R`, vuelve a leer ambos directorios.
- *Mostrar solo izquierda*, *Mostrar solo derecha*, *Mostrar distintos* y *Mostrar idénticos* eligen qué filas se
  listan.
- *Vista de árbol*, `Ctrl+T`, lista las filas como un árbol de directorios.
- *Opciones* ajusta cómo se comparan los archivos, y una [máscara de archivos](panels.md#máscaras-de-archivos) para los
  archivos que se examinan.

### Opciones

*Opciones* en la ventana Sincronizar ajusta qué se compara y cómo. *Aceptar* vuelve a comparar ambos directorios.

- *Máscara* elige los archivos que se examinan; vacía, se compara todo. Los patrones se separan con `;`. Un `-`
  delante de un patrón excluye sus archivos, y una `/` detrás de uno nombra directorios: `*.py;-.git/`.
- *Las horas coinciden* dice cuánto deben acercarse dos horas: *Exactamente, al segundo*, *Con margen de 2 segundos
  (FAT)* o *Con margen de un minuto (FTP)*.
- *O separadas una hora exacta* toma también como iguales las horas separadas por una hora, que es lo que un cambio
  de horario de verano provoca en un disco FAT.
- *Asimétrico: la derecha copia la izquierda* propone eliminar lo que solo tiene el lado derecho, y copiar a la
  derecha cada archivo que difiere, sea cual sea el más reciente.

## Comparar archivos

*Archivo > Comparar archivos* muestra dos archivos uno junto al otro con sus diferencias señaladas. Toma los dos
archivos marcados del panel activo. Si no hay ninguno marcado, toma el archivo bajo el cursor y el archivo del
mismo nombre en el otro panel, o, cuando no hay ninguno con ese nombre, el archivo bajo el cursor del otro panel.

![Dos versiones de un archivo una junto a la otra, con las líneas cambiadas y añadidas señaladas](shots/compare-files.svg)
