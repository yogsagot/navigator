# Traballar como root

Cando se rexeita un paso no seu disco porque lle falta o permiso, Navigator pode repetilo como root. Pide o
contrasinal mediante `sudo`, ou deixa que o pida `pkexec`. O contrasinal non se garda, pero o acceso root segue
aberto uns minutos despois do seu último paso, e péchase cando Navigator remata.

## A pregunta Como root

Cando se rexeita copiar, mover, eliminar, renomear, crear un directorio ou unha ligazón, cambiar atributos, gardar
no editor ou ler un ficheiro, a mensaxe ofrece *Como root*: xunto a *Omitir* e *Cancelar* cando hai máis ficheiros
cos que continuar, como ao copiar ou eliminar, e xunto a *Cancelar* soamente nos demais casos. Escólla, dea o seu
contrasinal, e o paso repítese como root -- e tamén cada paso posterior da mesma operación, sen volver preguntar.

Entrar nun directorio que non pode ler fai a mesma pregunta. Unha vez respondida, o panel lista o directorio como
root: a súa ruta móstrase como `root:///path`, e copiar, eliminar, ver, editar e o resto funcionan alí coma en
calquera outro sitio. As ordes que se executarían como vostede e non como root, como *No panel* e *Mostrar
ligazóns fortes*, aparecen en gris alí. Subir a un directorio que pode ler devolve o panel ao disco.

## Acceso root

*Utilidades > Elevar a acceso root* pide o contrasinal unha vez e mantén aberto o acceso root: mentres non se
peche, un directorio que non pode ler ábrese como root sen preguntar, e a [consola](console.md) executa un shell
root que segue o panel. Mentres está aberto, *ROOT* móstrase na barra de menú xunto ao reloxo, e na barra de teclas
cando a barra de menú está oculta ou se mostra a consola.

*Utilidades > Pechar o acceso root* -- a mesma entrada, renomeada mentres o acceso root está aberto -- ou un clic en
*ROOT* péchao: os paneis que navegaban como root volven ao disco, e a consola volve ao seu propio shell.

O acceso root péchase tamén por si só cando non se usou durante un tempo, e sempre cando Navigator remata.

## Configuración

Na páxina [Sistema](settings.md#sistema) da configuración:

- *Acceso root* escolle como facerse root: *auto* usa `sudo`, e se non `pkexec`; *sudo* e *pkexec* usan só ese;
  *Nunca ofrecer* desactívao. Con *Nunca ofrecer*, ou sen ningún dos dous programas instalado, nada ofrece *Como
  root*.
- *Manter root aberto* son os minutos que o acceso root segue aberto despois do seu último paso. Con `0` péchase en
  canto remata cada operación.

Se xa executa Navigator como root, non se ofrece nada: cada paso é de root.
