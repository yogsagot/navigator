# Contenidors i Android

El connector Contenidors i Android obre en un plafó els fitxers de dins d'un contenidor Docker o Podman en execució, o
d'un telèfon o una tauleta Android: podeu navegar-hi, visualitzar-los i editar-los, i copiar-hi fitxers cap a dins i
cap a fora amb `F5`. També hi obre un intèrpret. Cada pas executa una ordre: `docker exec`, `podman exec` o
`adb shell`, de manera que l'ordre ha d'estar instal·lada. Una entrada a la qual li falta l'ordre queda en gris, i el
seu indicador de funció diu què cal instal·lar.

## Obrir un contenidor o un dispositiu

`Utilitats > Enllaç > Contenidor Docker...`, *Contenidor Podman...* o *Dispositiu Android (adb)...* (també sota
*Enllaç* a la llista d'`Alt+F1`/`Alt+F2`) obre un gestor d'enllaços com el dels altres protocols. Sota els enllaços
desats, llista el que hi ha ara mateix: els contenidors en execució amb les seves imatges, o els dispositius connectats
amb els seus models. Trieu-ne un i premeu *Connecta*. `Ctrl+R` torna a llegir la llista, i *Nou* conserva el triat com
a enllaç desat.

| Línia | Què és |
|---|---|
| *Contenidor* | El nom o l'ID del contenidor |
| *Usuari* | Amb quin usuari s'executa dins del contenidor (`exec -u`). Buida és l'usuari propi del contenidor |
| *Núm. sèrie* | El número de sèrie del dispositiu, tal com el llista `adb devices`. Un dispositiu a la xarxa també hi porta el port |
| *Directori* | On comença el plafó. Buida és el directori de treball del contenidor, o `/sdcard` en un dispositiu |

Des de la línia d'ordres: `nav docker://web/srv`, `nav podman://box/` o `nav adb://R58M123ABC/sdcard/DCIM`.

Un dispositiu ha de tenir la depuració USB activada i permesa per a aquest ordinador. Un dispositiu que encara no ho
ha permès apareix com a *unauthorized*; permeteu-ho al dispositiu i torneu-ho a provar.

## Què funciona

Visualitzar, editar, copiar cap a dins i cap a fora, crear directoris, canviar el nom, suprimir, els atributs i els
enllaços funcionen tots, com en un servidor. Un contenidor necessita un intèrpret (`sh`) i les eines habituals (`ls`,
`stat`, `cat`) perquè se'n puguin llegir els fitxers; un contenidor construït sense elles no es pot obrir, i Navigator
ho diu. Un contenidor que s'atura mentre es mostra tanca la connexió, i el plafó torna al disc.

## Un intèrpret allà

`Utilitats > Intèrpret remot > Contenidor Docker...`, *Contenidor Podman...* o *Dispositiu Android (adb)...* tria un
lloc al mateix gestor d'enllaços i hi obre un intèrpret en una finestra: `docker exec -it` amb l'intèrpret d'inici de
sessió de l'usuari, o `adb shell`, al directori triat. La finestra es tanca quan acaba l'intèrpret, i es queda oberta
quan l'ordre mateixa ha fallat, perquè pugueu llegir-ne el motiu.
