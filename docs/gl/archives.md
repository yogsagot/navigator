# Arquivos

Navigator mostra un arquivo como un directorio: `Enter` sobre un ficheiro zip ou tar entra nel, e os ficheiros que
contén poden verse e copiarse cara a fóra coma calquera outros. Esta páxina trata de abrir, crear e desempaquetar
arquivos.

## Abrir un arquivo

![Un ficheiro zip aberto nun panel na vista detallada: os seus directorios e ficheiros co tamaño, o tamaño comprimido, a proporción e a data, e o tamaño comprimido e a proporción do ficheiro baixo o cursor](shots/open-archive.svg)

`Enter` ou `Ctrl+PgDn` sobre un arquivo entra nel; `..` na súa raíz volve saír. `Enter` recoñece un arquivo polo
seu nome: `.zip`, `.tar.gz`, `.7z`, `.deb` e semellantes. *Ficheiro > Arquivo > Abrir arquivo*, ou `Ctrl+PgDn`, abre
o ficheiro baixo o cursor como arquivo sexa cal sexa o seu nome, que é o modo de mirar dentro dunha biblioteca
estática (`.a`), ou dun AppImage, que `Enter` executaría. Co *INTRO abre arquivos* sen marcar na páxina de
[Paneis de ficheiros](settings.md#paneis-de-ficheiros) da configuración, só o fai `Ctrl+PgDn`.

Dentro, `F5` copia ficheiros cara a fóra. Onde o formato se pode cambiar, `F8` elimina ficheiros e tamén se poden
copiar ficheiros cara a dentro. A vista detallada mostra o tamaño comprimido de cada ficheiro e canto se
comprimiu.

| Formato | Que necesita | Pódese cambiar |
|---|---|---|
| ZIP, TAR, e TAR comprimido con gzip, bzip2 ou xz | Nada | Si |
| Un só ficheiro comprimido con gzip, bzip2, xz ou lzma | Nada | Só ese ficheiro |
| TAR ou un só ficheiro comprimido con zstd | O programa `zstd`, antes de Python 3.14 | Si; un só ficheiro, só ese ficheiro |
| 7Z | 7-Zip (`7z`, `7zz` ou `7za`) | Si |
| RAR | `unrar`, ou o `7z` ou `7zz` de 7-Zip | Só con `rar` de RARLAB |
| Paquetes Debian e RPM, CPIO, bibliotecas estáticas (`.a`) | Nada | Non |
| Imaxes SquashFS e AppImages | `unsquashfs`, de squashfs-tools | Non |

Cando falta un programa, `Enter` di cal hai que instalar en vez de executar o ficheiro. Un arquivo con contrasinal
pídeo.

## Probar un arquivo

*Ficheiro > Arquivo > Probar arquivo*, dentro dun arquivo, le de punta a punta os ficheiros seleccionados e
comproba cada un, ou todo o arquivo cando o cursor está en `..` e non hai nada marcado. Un ficheiro que falla a
comprobación nómase. *Só probar* na caixa [Extraer](#extraer-ficheiros) fai o mesmo desde fóra.

## Crear un arquivo

`Shift+F1`, ou *Ficheiro > Arquivo > Crear arquivo*, empaqueta o marcado nun arquivo novo.

![A caixa Crear arquivo: o nome do arquivo, o seu tipo, a compresión e tres opcións](shots/create-archive.svg)

- *Arquivar en* é o nome do arquivo. A liña ábrese co directorio do outro panel; un nome sen directorio crea o
  arquivo no actual. *Árbore* escolle o directorio nunha árbore. Se o arquivo xa existe, pregúntase se engadir a el
  ou substituílo.
- *Tipo de arquivo* escolle o formato. A terminación do nome segue o tipo, e escribir unha terminación escolle o
  tipo. Un tipo que necesita un programa que non ten instalado aparece en gris, e a liña situada sobre os botóns di
  cal.
- *Compresión* troca tempo por tamaño, desde *ningunha* ata *Ultra*. Os niveis que un formato non ten aparecen en
  gris; un TAR simple non ten ningún.
- *Contrasinal* cifra o arquivo. Está dispoñible para ZIP e 7Z cando 7-Zip está instalado, e para RAR. Pídese que o
  escriba unha segunda vez.

Opcións:

- *Gardar rutas* conserva dentro do arquivo os directorios de cada ficheiro, non só o seu nome.
- *Mover ficheiros* elimina os ficheiros unha vez que están no arquivo.
- *Seguir ligazóns* empaqueta aquilo a que apunta unha ligazón, non a ligazón mesma.

## Extraer ficheiros

![A caixa Extraer ficheiros: onde extraer, Extraer con rutas marcada, Só probar e os botóns Aceptar, Cancelar, Árbore e Axuda](shots/extract.svg)

`Shift+F2` sobre un arquivo, ou *Ficheiro > Arquivo > Extraer arquivo*, desempaquétao no directorio que indique.
Dentro dun arquivo, *Extraer en* desempaqueta o marcado.

- *Extraer con rutas* crea os directorios do arquivo. Sen isto, cada ficheiro vai directamente ao directorio de
  destino.
- *Só probar* comproba se o arquivo ten erros e non escribe nada.

*Árbore* escolle o directorio de destino nunha árbore.
