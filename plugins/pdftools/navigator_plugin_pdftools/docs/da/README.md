# PDF-værktøjer

PDF-værktøjerne arbejder på de PDF-filer, der er valgt i panelet: de markerede, eller den under markøren. De ligger under `Værktøjer > Plugins > PDF-værktøjer`; *Rotér sider* og *Udtræk sider* findes også i en PDF-fils højrekliksmenu (under *Plugins*).

Hver ny fil lægges ved siden af originalen, i samme mappe, og en eksisterende fil bliver aldrig overskrevet: et navn, der er optaget, får et nummer, som i `merged (2).pdf`. Den eneste undtagelse er *Rotér sider* med *Erstat originalen*. En fil skrives helt eller slet ikke, og en lang handling viser sit forløb og kan stoppes.

## Flet

`Flet...` lægger siderne fra de valgte PDF-filer (to eller flere) efter hinanden i en ny fil. Boksen viser dem i den rækkefølge, deres sider vil komme i: flyt en med *Flyt op* og *Flyt ned*, og giv den nye fil et navn (`merged.pdf` til at begynde med).

## Opdel i sider

Hver side i hver valgt PDF-fil bliver en fil for sig: `report.pdf` giver `report-001.pdf`, `report-002.pdf` og så videre.

## Udtræk sider

Spørger hvilke sider og skriver dem derefter, i den angivne rækkefølge, i en ny fil opkaldt efter dem: `report-p1-3,5.pdf`. Sider angives som i en udskriftsdialog: `1-3, 5, 8-` er side 1 til 3, side 5 og side 8 til slutningen; `3,1` sætter side 3 før side 1.

## Rotér sider

Spørger hvilke sider (alle til at begynde med) og hvilken vej: 90 grader med uret, 180 grader eller 90 grader mod uret. Resultatet lægges i `report-rotated.pdf` eller, med *Erstat originalen*, oven i selve filen.

## Kryptér og dekryptér

`Kryptér...` beder om en adgangskode to gange og skriver `report-encrypted.pdf`, som beder om den adgangskode, når den åbnes. Den bruger AES-256, når Python-pakken `cryptography` er installeret; uden den bruges den svagere RC4, og det får du at vide.

`Dekryptér...` beder om adgangskoden til de valgte krypterede PDF-filer og skriver `report-decrypted.pdf` uden adgangskode.

En PDF-fil, der kræver en adgangskode, kan ikke flettes, opdeles, få sider udtrukket eller roteres: dekryptér den først.
