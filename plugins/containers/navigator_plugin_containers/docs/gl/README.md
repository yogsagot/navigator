# Contedores e Android

O complemento Contedores e Android abre nun panel os ficheiros que hai dentro dun contedor Docker ou Podman en execución, ou nun teléfono ou tableta Android: explóreos, visualíceos e edíteos, e copie ficheiros cara a dentro e cara a fóra con `F5`. Tamén abre alí un shell. Cada paso executa unha orde: `docker exec`, `podman exec` ou `adb shell`, así que a orde ten que estar instalada. Unha entrada cuxa orde falta aparece en gris, e a súa axuda emerxente di que cómpre instalar.

## Abrir un contedor ou un dispositivo

`Utilidades > Ligazón > Contedor Docker...`, *Contedor Podman...* ou *Dispositivo Android (adb)...* (tamén baixo *Ligazón* na lista de `Alt+F1`/`Alt+F2`) abre un xestor de ligazóns coma o dos outros protocolos. Debaixo das súas ligazóns gardadas lista o que hai alí agora: os contedores en execución coas súas imaxes, ou os dispositivos conectados cos seus modelos. Escolla un e prema *Conectar*. `Ctrl+R` le a lista de novo, e *Nova* garda o escollido como ligazón gardada.

| Liña | Que é |
|---|---|
| *Contedor* | O nome ou o ID do contedor |
| *Usuario* | Como quen se executa dentro do contedor (`exec -u`). Baleiro é o propio usuario do contedor |
| *Núm. serie* | O número de serie do dispositivo, tal como o lista `adb devices`. Un dispositivo na rede leva tamén o seu porto |
| *Directorio* | Onde comeza o panel. Baleiro é o directorio de traballo do contedor, ou `/sdcard` nun dispositivo |

Desde a liña de ordes: `nav docker://web/srv`, `nav podman://box/` ou `nav adb://R58M123ABC/sdcard/DCIM`.

Un dispositivo ten que ter a depuración USB activada e permitida para este ordenador. Un dispositivo que aínda non a permitiu aparece na lista como *unauthorized*; permítaa no dispositivo e ténteo de novo.

## Que funciona

Ver, editar, copiar cara a dentro e cara a fóra, crear directorios, renomear, eliminar, os atributos e as ligazóns: todo funciona, como nun servidor. Un contedor necesita un shell (`sh`) e as ferramentas habituais (`ls`, `stat`, `cat`) para que se poidan ler os seus ficheiros; un contedor construído sen elas non se pode abrir, e Navigator dío. Un contedor que se detén mentres se mostra pecha a conexión, e o panel volve ao disco.

## Un shell alí

`Utilidades > Shell remoto > Contedor Docker...`, *Contedor Podman...* ou *Dispositivo Android (adb)...* escolle un lugar no mesmo xestor de ligazóns e abre alí un shell nunha xanela: `docker exec -it` co shell de inicio de sesión do usuario, ou `adb shell`, no directorio escollido. A xanela péchase cando remata o shell, e queda aberta cando fallou a propia orde, para que poida ler por que.
