# Paquetes

O complemento packages indica de que paquete instalado procede un ficheiro e permite examinar o que instalou cada paquete. Le a propia base de datos de paquetes do sistema: a de dpkg en Debian e Ubuntu, a de pacman en Arch, a de rpm en Fedora e openSUSE.

## A columna Paquete

O cadro *Configurar columnas* (`Alt+K`) ten unha columna *Paquete* para a vista detallada, desactivada ao principio: o paquete que instalou cada ficheiro. Os ficheiros que non instalou ningún paquete, e os directorios que comparten varios paquetes, non mostran nada. `Alt+B` (orde) ten *por paquete*.

A primeira vez que se mostra a columna, a base de datos de paquetes lese en segundo plano, o que leva uns segundos nun sistema con moitos paquetes; a columna énchese cando remata. Só se volve ler despois de instalar ou eliminar paquetes.

## Paquete deste ficheiro

*Paquete deste ficheiro* no menú do botón dereito dun ficheiro (en *Complementos*) indica que paquete o instalou, coa súa versión, e ofrece listar todos os ficheiros dese paquete como unha lista de resultados de busca, para velos ou copialos; `..` volve ao directorio.

Nun sistema onde `/bin` é unha ligazón a `/usr/bin`, un ficheiro atópase sexa cal sexa das dúas rutas a que listou o seu paquete.

## Paquetes instalados

`Utilidades > Ligazón > Paquetes instalados...`, ou o enderezo `pkg:///`, abre un panel con todos os paquetes instalados, co seu tamaño instalado. Dentro dun paquete están os ficheiros que instalou, nos seus directorios, tal como están agora no disco: `F3` visualiza un e `F5` cópiao fóra. Alí non se pode cambiar nada.

Nese panel, *Ir ao ficheiro no disco* no menú do botón dereito (en *Complementos*) leva o panel ao ficheiro, alí onde está realmente.
