# Contenedores y Android

El complemento Contenedores y Android abre en un panel los archivos de un contenedor Docker o Podman en ejecución, o de un teléfono o tableta Android: puede explorarlos, verlos y editarlos, y copiar archivos hacia dentro y hacia fuera con `F5`. También abre allí un shell. Cada paso ejecuta una orden: `docker exec`, `podman exec` o `adb shell`, así que la orden debe estar instalada. Una entrada cuya orden falta aparece en gris, y su descripción emergente indica qué instalar.

## Abrir un contenedor o un dispositivo

`Utilidades > Conexión > Contenedor Docker...`, *Contenedor Podman...* o *Dispositivo Android (adb)...* (también bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`) abre un gestor de conexiones como el de los demás protocolos. Debajo de sus conexiones guardadas muestra lo que hay allí ahora: los contenedores en ejecución con sus imágenes, o los dispositivos conectados con sus modelos. Elija uno y pulse *Conectar*. `Ctrl+R` vuelve a leer la lista, y *Nueva* guarda el elegido como conexión guardada.

| Línea | Qué es |
|---|---|
| *Contenedor* | El nombre o el ID del contenedor |
| *Usuario* | Con qué usuario se ejecuta dentro del contenedor (`exec -u`). Vacío es el usuario propio del contenedor |
| *Nº de serie* | El número de serie del dispositivo, tal como lo lista `adb devices`. Un dispositivo en la red lleva también su puerto |
| *Directorio* | Dónde empieza el panel. Vacío es el directorio de trabajo del contenedor, o `/sdcard` en un dispositivo |

Desde la línea de órdenes: `nav docker://web/srv`, `nav podman://box/` o `nav adb://R58M123ABC/sdcard/DCIM`.

El dispositivo debe tener activada la depuración USB y permitida para este ordenador. Un dispositivo que aún no la ha permitido aparece como *unauthorized*; permítala en el dispositivo y vuelva a intentarlo.

## Qué funciona

Ver, editar, copiar hacia dentro y hacia fuera, crear directorios, renombrar, borrar, los atributos y los enlaces funcionan, como en un servidor. Un contenedor necesita un shell (`sh`) y las herramientas habituales (`ls`, `stat`, `cat`) para que se puedan leer sus archivos; un contenedor construido sin ellas no se puede abrir, y Navigator lo indica. Un contenedor que se detiene mientras se muestra cierra la conexión, y el panel vuelve al disco.

## Un shell allí

`Utilidades > Shell remoto > Contenedor Docker...`, *Contenedor Podman...* o *Dispositivo Android (adb)...* elige un lugar en el mismo gestor de conexiones y abre allí un shell en una ventana: `docker exec -it` con el shell de inicio de sesión del usuario, o `adb shell`, en el directorio elegido. La ventana se cierra cuando termina el shell, y permanece abierta cuando la propia orden ha fallado, para que pueda leer por qué.
