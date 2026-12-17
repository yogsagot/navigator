# Binarios

O complemento binaries mostra que é un executable ou unha biblioteca. `F3` sobre un deles ábreo como unha árbore, do
mesmo xeito que `F3` mostra os datos dun ficheiro JSON: abra unha rama con `Enter` ou `Right`, busque con `F7`, copie
un valor con `Ctrl+Shift+C`. `Shift+F3` pasa aos bytes do ficheiro, e `Alt+F3` mostra os bytes desde o principio.

Un ficheiro recoñécese polos seus primeiros bytes, non polo seu nome, así que tamén se abre un programa sen extensión:

| Tipo | De onde vén |
|---|---|
| ELF | Linux, os BSD e a maioría dos demais sistemas Unix: programas, bibliotecas `.so`, obxectos `.o`, módulos do núcleo |
| PE | Windows e EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS e iOS, incluídos os ficheiros universais que conteñen varias arquitecturas |

## Que contén a árbore

- **Ficheiro**: a ruta, o tamaño e o tipo.
- **Cabeceira**: 32 ou 64 bits, a orde dos bytes, o procesador, o tipo (programa, biblioteca, obxecto), o punto de
  entrada. En ELF, o intérprete do programa (o enlazador dinámico).
- **Cabeceiras de programa**, **Seccións** (ELF, PE), **Ordes de carga** e **Segmentos** (Mach-O): onde está cada
  parte no ficheiro e na memoria.
- **Dinámica** (ELF): as bibliotecas que necesita, o seu propio soname e as súas rutas de execución.
- **Bibliotecas necesarias**: cada biblioteca que carga, e onde se atoparía neste ordenador, ou *non atopada*. En ELF
  isto é o que faría o enlazador dinámico: as rutas de execución, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` e os
  directorios predeterminados, collendo só unha biblioteca do mesmo procesador e do mesmo tamaño. **Todas as
  bibliotecas cargadas** segue tamén as necesidades das propias bibliotecas, como fai `ldd`, sen executar nada. Nun
  ficheiro de Windows só se busca no seu propio directorio.
- **Símbolos**, **Símbolos dinámicos** (ELF, Mach-O), **Importacións** e **Exportacións** (PE): cada nome, o seu tipo
  e o seu enderezo, ou *sen definir* cando o fornece outra biblioteca.
- **Cadeas**: as secuencias de texto lexible do ficheiro, tal como as atopa `strings`, cada unha baixo o seu
  desprazamento.
- **Problemas**: o que non se puido ler, cando o ficheiro está danado ou truncado. O que se puido ler móstrase
  igualmente.

Un ficheiro grande lese baixo unha caixa *Lendo o ficheiro*, que `Esc` cancela. Só se len así os ficheiros do disco;
noutra unidade `F3` mostra os bytes.

O menú do botón dereito dun panel (baixo *Complementos*) ten *Información binaria* sobre un ficheiro executable ou
unha biblioteca, que abre a árbore mesmo cando `F3` está configurado para mostrar os bytes.

## Configuración

`Opcións > Configuración xeral > Binarios`:

| Opción | Que fai |
|---|---|
| *F3 abre a información dun executable* | Desactivada, `F3` mostra os bytes dun binario como os de calquera ficheiro; o menú do botón dereito (baixo *Complementos*) aínda abre a árbore |
| *Cadea máis curta* | O menor número de caracteres seguidos que conta como cadea (6 ao principio) |
| *Máximo de cadeas listadas* | O maior número de cadeas que contén a árbore (50000 ao principio); 0 non lista ningunha e le máis rápido |
