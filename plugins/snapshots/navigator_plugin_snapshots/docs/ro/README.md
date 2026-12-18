# Instantanee

Pluginul de instantanee arată versiuni anterioare ale unui director sau ale unui fișier, din instantaneele pe care
sistemul dumneavoastră de fișiere le păstrează deja:

| Tip | De unde provin |
|---|---|
| snapper | Instantanee Btrfs create de snapper (openSUSE, Fedora și altele), cu datele și descrierile lor |
| Timeshift | Instantaneele Timeshift, în modul Btrfs și în modul rsync (și pe alt disc) |
| ZFS | Instantaneele unui set de date (dataset) ZFS |
| `.snapshot` | Instantaneele pe care un NetApp sau alt server de fișiere le oferă prin NFS sau SMB |

Nu se modifică nimic: instantaneele sunt doar citite, iar recuperarea a ceva este o copiere obișnuită.

## Versiuni anterioare

`Disc > Pluginuri > Versiuni anterioare...` listează instantaneele care conțin directorul panoului activ, cele mai noi
întâi, după dată, tip, nume și descriere. Un instantaneu creat înainte ca directorul să existe arată
*(nu exista atunci)*. Alegeți unul: panoul activ merge în directorul așa cum era în acel instantaneu, iar celălalt
panou în directorul așa cum este acum. Pentru a restaura un fișier, copiați-l în partea cealaltă cu `F5`.

Când panoul se află deja într-un instantaneu, lista începe cu *Versiunea curentă*, care îl readuce în directorul așa
cum este acum.

## Comparare cu instantaneu

`Disc > Pluginuri > Comparare cu instantaneu...` cere un instantaneu în același fel, pune panourile unul lângă altul și
deschide fereastra *Sincronizare*: fiecare fișier care diferă între instantaneu și acum, în adâncimea ambilor arbori.
Tasta `F5` de acolo copiază partea aleasă în cealaltă, ca în `Comparare directoare`.

## Versiunile unui fișier

*Versiunile acestui fișier*, în meniul de clic dreapta al unui fișier (sub *Pluginuri*), listează copia acelui fișier
din fiecare instantaneu care are una, cele mai noi întâi. Dimensiunile și datele lor arată care diferă. `F3` vizualizează
una, `F5` o copiază înapoi, iar `..` revine în director.

## Când nu se găsește nimic

- Directorul este pe un sistem de fișiere fără instantanee (ext4, XFS fără instantanee LVM): nu este nimic de arătat.
- Instantaneele aparțin lui root. Pe openSUSE, `/.snapshots` poate fi citit doar de root, iar pluginul spune asta în
  loc să nu găsească nimic. Rulați Navigator ca root sau permiteți utilizatorului dumneavoastră să citească
  instantaneele, pentru a le vedea.
- Instantaneele ZFS sunt listate după nume fără a se privi în ele, așa că un instantaneu creat înainte ca directorul să
  existe este descoperit abia când îl deschideți.
